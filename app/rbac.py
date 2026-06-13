"""
Role-Based Access Control (RBAC) Manager
Defines which data sources each role can access.
"""

ROLE_PERMISSIONS = {
    "admin": {
        "allowed_sources": ["pdfs", "csv", "json_logs", "compliance", "reports", "all"],
        "description": "Full access to all enterprise data sources"
    },
    "finance": {
        "allowed_sources": ["csv", "reports", "compliance"],
        "description": "Access to financial records, reports, and compliance documents"
    },
    "hr": {
        "allowed_sources": ["pdfs", "csv"],
        "description": "Access to HR documents and employee records"
    },
    "developer": {
        "allowed_sources": ["json_logs", "reports", "pdfs"],
        "description": "Access to system logs, technical reports, and documentation"
    },
    "analyst": {
        "allowed_sources": ["csv", "reports", "pdfs"],
        "description": "Access to datasets, reports, and documents for analysis"
    },
    "auditor": {
        "allowed_sources": ["json_logs", "compliance", "reports", "csv"],
        "description": "Access to audit trails, compliance records, and reports"
    },
    "intern": {
        "allowed_sources": ["pdfs"],
        "description": "Limited access to public-facing documents only"
    }
}

ALL_SOURCES = ["pdfs", "csv", "json_logs", "compliance", "reports"]


class RBACManager:

    def get_allowed_sources(self, role: str) -> list:
        """Returns list of data sources a role can access."""
        role = role.lower()
        if role not in ROLE_PERMISSIONS:
            return []
        sources = ROLE_PERMISSIONS[role]["allowed_sources"]
        if "all" in sources:
            return ALL_SOURCES
        return sources

    def can_access(self, role: str, source: str) -> bool:
        """Check if a role can access a specific data source."""
        allowed = self.get_allowed_sources(role)
        return source in allowed

    def get_denied_sources(self, role: str) -> list:
        """Returns sources this role cannot access."""
        allowed = self.get_allowed_sources(role)
        return [s for s in ALL_SOURCES if s not in allowed]

    def get_all_roles(self) -> dict:
        """Returns all roles and their permissions."""
        return ROLE_PERMISSIONS