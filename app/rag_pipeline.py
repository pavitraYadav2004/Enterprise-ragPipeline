"""
Enterprise RAG Pipeline
Handles multi-source document loading, embedding, retrieval, and generation.
"""
import os
import json
from typing import List, Dict, Any
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import pandas as pd


DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
CHROMA_DB_DIR = os.path.join(os.path.dirname(__file__), "..", "chroma_db")

ENTERPRISE_RAG_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""You are a secure enterprise AI assistant. Answer questions ONLY based on the provided context.
If the context does not contain enough information, say "I don't have sufficient information in the available documents."
Never make up information. Always cite your sources.

Context from enterprise documents:
{context}

Question: {question}

Instructions:
- Answer based strictly on the context above
- If multiple sources agree, mention that
- If sources conflict, flag the discrepancy
- Keep the answer concise and professional
- Indicate your confidence level at the end

Answer:"""
)


class EnterpriseRAGPipeline:

    def __init__(self):
        self.embeddings = None
        self.vectorstore = None
        self.documents_by_source = {}
        self.initialized = False

    def initialize(self):
        """Load all data, create embeddings, and build vector store."""
        print("Loading embeddings model...")
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        print("Loading enterprise documents...")
        all_documents = []

        # Load each data source
        loaders = [
            ("pdfs", self._load_pdfs),
            ("csv", self._load_csv),
            ("json_logs", self._load_json_logs),
            ("compliance", self._load_compliance),
            ("reports", self._load_reports),
        ]

        for source_name, loader_fn in loaders:
            docs = loader_fn()
            self.documents_by_source[source_name] = docs
            all_documents.extend(docs)
            print(f"  Loaded {len(docs)} chunks from '{source_name}'")

        # Split into chunks
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )
        split_docs = splitter.split_documents(all_documents)

        # Build ChromaDB vector store
        print("Building vector store...")
        self.vectorstore = Chroma.from_documents(
            documents=split_docs,
            embedding=self.embeddings,
            persist_directory=CHROMA_DB_DIR
        )
        self.initialized = True
        print(f"Vector store built with {len(split_docs)} chunks.")

    def _load_pdfs(self) -> List[Document]:
        """Load PDF/text documents."""
        docs = []
        pdf_dir = os.path.join(DATA_DIR, "pdfs")
        if not os.path.exists(pdf_dir):
            return docs
        for filename in os.listdir(pdf_dir):
            filepath = os.path.join(pdf_dir, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                docs.append(Document(
                    page_content=content,
                    metadata={"source": "pdfs", "filename": filename, "type": "document"}
                ))
            except Exception as e:
                print(f"  Warning: Could not load {filename}: {e}")
        return docs

    def _load_csv(self) -> List[Document]:
        """Load CSV/structured data as text documents."""
        docs = []
        csv_dir = os.path.join(DATA_DIR, "csv")
        if not os.path.exists(csv_dir):
            return docs
        for filename in os.listdir(csv_dir):
            if not filename.endswith(".csv"):
                continue
            filepath = os.path.join(csv_dir, filename)
            try:
                df = pd.read_csv(filepath)
                # Convert each row to a readable text document
                for _, row in df.iterrows():
                    row_text = " | ".join([f"{col}: {val}" for col, val in row.items()])
                    docs.append(Document(
                        page_content=row_text,
                        metadata={"source": "csv", "filename": filename, "type": "structured_data"}
                    ))
            except Exception as e:
                print(f"  Warning: Could not load {filename}: {e}")
        return docs

    def _load_json_logs(self) -> List[Document]:
        """Load JSON logs and audit trails."""
        docs = []
        log_dir = os.path.join(DATA_DIR, "json_logs")
        if not os.path.exists(log_dir):
            return docs
        for filename in os.listdir(log_dir):
            if not filename.endswith(".json"):
                continue
            filepath = os.path.join(log_dir, filename)
            try:
                with open(filepath, "r") as f:
                    logs = json.load(f)
                if isinstance(logs, list):
                    for log_entry in logs:
                        docs.append(Document(
                            page_content=json.dumps(log_entry, indent=2),
                            metadata={"source": "json_logs", "filename": filename, "type": "audit_log"}
                        ))
                else:
                    docs.append(Document(
                        page_content=json.dumps(logs, indent=2),
                        metadata={"source": "json_logs", "filename": filename, "type": "audit_log"}
                    ))
            except Exception as e:
                print(f"  Warning: Could not load {filename}: {e}")
        return docs

    def _load_compliance(self) -> List[Document]:
        """Load compliance records."""
        docs = []
        comp_dir = os.path.join(DATA_DIR, "compliance")
        if not os.path.exists(comp_dir):
            return docs
        for filename in os.listdir(comp_dir):
            filepath = os.path.join(comp_dir, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                docs.append(Document(
                    page_content=content,
                    metadata={"source": "compliance", "filename": filename, "type": "compliance_record"}
                ))
            except Exception as e:
                print(f"  Warning: Could not load {filename}: {e}")
        return docs

    def _load_reports(self) -> List[Document]:
        """Load technical and operational reports."""
        docs = []
        rep_dir = os.path.join(DATA_DIR, "reports") if os.path.exists(os.path.join(DATA_DIR, "reports")) else None
        if not rep_dir:
            return docs
        for filename in os.listdir(rep_dir):
            filepath = os.path.join(rep_dir, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                docs.append(Document(
                    page_content=content,
                    metadata={"source": "reports", "filename": filename, "type": "report"}
                ))
            except Exception as e:
                print(f"  Warning: Could not load {filename}: {e}")
        return docs

    def query(self, query: str, user_id: str, role: str, allowed_sources: List[str]) -> Dict[str, Any]:
        """
        Execute RAG query with RBAC filtering.
        Only retrieves from sources the user's role can access.
        """
        if not self.initialized:
            return {
                "answer": "System not initialized.",
                "sources": [],
                "confidence": 0.0,
                "citations": [],
                "access_denied_sources": []
            }

        # Build filter for allowed sources only
        all_sources = ["pdfs", "csv", "json_logs", "compliance", "reports"]
        denied_sources = [s for s in all_sources if s not in allowed_sources]

        # Retrieve with source filtering
        retriever = self.vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={
                "k": 6,
                "filter": {"source": {"$in": allowed_sources}} if len(allowed_sources) < len(all_sources) else None
            }
        )

        retrieved_docs = retriever.get_relevant_documents(query)

        # Double-check RBAC at retrieval level (defense in depth)
        filtered_docs = [
            doc for doc in retrieved_docs
            if doc.metadata.get("source") in allowed_sources
        ]

        if not filtered_docs:
            return {
                "answer": "No relevant information found in your accessible data sources.",
                "sources": [],
                "confidence": 0.0,
                "citations": [],
                "access_denied_sources": denied_sources
            }

        # Build context from retrieved docs
        context = "\n\n---\n\n".join([
            f"[Source: {doc.metadata.get('filename', 'unknown')} | Type: {doc.metadata.get('type', 'unknown')}]\n{doc.page_content}"
            for doc in filtered_docs
        ])

        # Generate answer using prompt
        prompt_text = ENTERPRISE_RAG_PROMPT.format(context=context, question=query)

        # Use simple context-based response (works without Ollama)
        answer = self._generate_answer(query, filtered_docs, context)

        # Build citations
        citations = []
        sources_used = []
        seen = set()
        for doc in filtered_docs:
            fname = doc.metadata.get("filename", "unknown")
            source = doc.metadata.get("source", "unknown")
            key = f"{source}/{fname}"
            if key not in seen:
                seen.add(key)
                citations.append({
                    "filename": fname,
                    "source_type": source,
                    "document_type": doc.metadata.get("type", "unknown"),
                    "excerpt": doc.page_content[:150] + "..."
                })
                sources_used.append(source)

        confidence = min(0.95, 0.6 + (len(filtered_docs) * 0.07))

        return {
            "answer": answer,
            "sources": list(set(sources_used)),
            "confidence": round(confidence, 2),
            "citations": citations,
            "access_denied_sources": denied_sources
        }

    def _generate_answer(self, query: str, docs: List[Document], context: str) -> str:
        """
        Generate grounded answer from retrieved context.
        In production, replace with actual LLM call (OpenAI/Ollama/Anthropic).
        """
        # Attempt to use Ollama if available
        try:
            llm = Ollama(model="llama2", timeout=30)
            prompt = ENTERPRISE_RAG_PROMPT.format(context=context, question=query)
            return llm(prompt)
        except Exception:
            pass

        # Fallback: Return structured summary from retrieved context
        answer_parts = [f"Based on {len(docs)} retrieved enterprise document(s):\n"]
        for i, doc in enumerate(docs[:3], 1):
            fname = doc.metadata.get("filename", "unknown")
            excerpt = doc.page_content[:200].strip()
            answer_parts.append(f"{i}. From [{fname}]: {excerpt}...")

        answer_parts.append(
            "\n[Note: Connect an LLM (Ollama/OpenAI) for fully generated natural language answers.]"
        )
        return "\n".join(answer_parts)