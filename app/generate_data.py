"""
Synthetic Enterprise Dataset Generator
Creates realistic enterprise data across all supported formats.
Run this script once before starting the RAG system.
"""
import os
import json
import csv
import random
from datetime import datetime, timedelta

BASE_DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

os.makedirs(os.path.join(BASE_DATA_DIR, "pdfs"), exist_ok=True)
os.makedirs(os.path.join(BASE_DATA_DIR, "csv"), exist_ok=True)
os.makedirs(os.path.join(BASE_DATA_DIR, "json_logs"), exist_ok=True)
os.makedirs(os.path.join(BASE_DATA_DIR, "compliance"), exist_ok=True)
os.makedirs(os.path.join(BASE_DATA_DIR, "reports"), exist_ok=True)


def generate_hr_policy():
    content = """ENTERPRISE HR POLICY DOCUMENT
Version: 3.2 | Last Updated: January 2026 | Classification: Internal

1. LEAVE POLICY
   - Annual Leave: All permanent employees are entitled to 18 days of paid annual leave per calendar year.
   - Sick Leave: Employees may claim up to 12 days of paid sick leave per year with medical certificate.
   - Maternity Leave: Female employees are entitled to 26 weeks of paid maternity leave.
   - Paternity Leave: Male employees are entitled to 15 days of paid paternity leave.
   - Emergency Leave: Up to 3 days per year for immediate family emergencies.

2. WORK FROM HOME POLICY
   - Employees may work from home up to 2 days per week with manager approval.
   - Home office setup allowance: INR 15,000 one-time for permanent employees.
   - VPN usage is mandatory for all remote work sessions.

3. PERFORMANCE REVIEW POLICY
   - Reviews conducted bi-annually: January and July.
   - KPI targets must be set within 30 days of joining or new role assignment.
   - Performance ratings: Outstanding (5), Exceeds Expectations (4), Meets Expectations (3), Needs Improvement (2), Unsatisfactory (1).

4. COMPENSATION & BENEFITS
   - Salary increments: Based on performance rating. Range: 5%-20% for rating 3 and above.
   - Health Insurance: INR 5 Lakhs family floater policy covered by company.
   - Provident Fund: 12% of basic salary contributed by both employer and employee.
   - Gratuity: As per Payment of Gratuity Act, 1972.

5. CODE OF CONDUCT
   - Employees must maintain confidentiality of client and company data.
   - Zero tolerance for workplace harassment, discrimination, or bullying.
   - Conflicts of interest must be disclosed to HR immediately.
   - Violation of code of conduct may result in immediate termination.

6. GRIEVANCE POLICY
   - Grievances must be submitted in writing to HR within 30 days of incident.
   - Resolution timeline: 15 working days for standard grievances.
   - Escalation path: HR Manager → CHRO → Ethics Committee.
"""
    with open(os.path.join(BASE_DATA_DIR, "pdfs", "hr_policy.txt"), "w") as f:
        f.write(content)
    print("Generated: hr_policy.txt")


def generate_it_security_policy():
    content = """IT SECURITY POLICY
Document ID: ITSEC-2026-001 | Classification: Confidential | Owner: CISO

1. PASSWORD POLICY
   - Minimum length: 12 characters
   - Must include: uppercase, lowercase, numbers, special characters
   - Password expiry: Every 90 days
   - No reuse of last 10 passwords
   - Multi-Factor Authentication (MFA) mandatory for all corporate accounts

2. DATA CLASSIFICATION
   - Level 1 - Public: Marketing materials, public reports
   - Level 2 - Internal: Internal communications, non-sensitive project docs
   - Level 3 - Confidential: Client data, financial records, employee PII
   - Level 4 - Restricted: Trade secrets, M&A data, security configurations

3. INCIDENT RESPONSE PROCEDURE
   - Detection: Automated SIEM alerts + manual reporting via security@enterprise.com
   - Containment: Security team isolates affected systems within 1 hour
   - Eradication: Root cause analysis and patch deployment
   - Recovery: Staged system restoration with monitoring
   - Lessons Learned: Post-incident report within 5 business days

4. ACCESS CONTROL
   - Principle of Least Privilege enforced for all systems
   - Access reviews conducted quarterly
   - Privileged Access Management (PAM) for admin accounts
   - All access requests require manager and IT approval

5. ACCEPTABLE USE
   - Corporate devices must not be used for personal business activities
   - Downloading unauthorized software is prohibited
   - All internet traffic is monitored and logged
   - USB and external storage devices require IT approval

6. VENDOR AND THIRD-PARTY SECURITY
   - All vendors must complete security assessment before onboarding
   - Vendors accessing internal systems require NDA and security training
   - Annual vendor security review mandatory
"""
    with open(os.path.join(BASE_DATA_DIR, "pdfs", "it_security_policy.txt"), "w") as f:
        f.write(content)
    print("Generated: it_security_policy.txt")


def generate_employee_csv():
    employees = [
        ["EMP001", "Alice Johnson", "Engineering", "Senior Developer", "alice@enterprise.com", "admin", 1850000, "2021-03-15", "Active"],
        ["EMP002", "Bob Smith", "Finance", "Finance Manager", "bob@enterprise.com", "finance", 1650000, "2020-07-01", "Active"],
        ["EMP003", "Carol Davis", "HR", "HR Business Partner", "carol@enterprise.com", "hr", 1200000, "2022-01-10", "Active"],
        ["EMP004", "Dave Wilson", "Engineering", "Backend Developer", "dave@enterprise.com", "developer", 1100000, "2023-05-20", "Active"],
        ["EMP005", "Eve Martinez", "Compliance", "Senior Auditor", "eve@enterprise.com", "auditor", 1400000, "2019-11-30", "Active"],
        ["EMP006", "Frank Lee", "Engineering", "Intern", "frank@enterprise.com", "intern", 350000, "2025-06-01", "Active"],
        ["EMP007", "Grace Chen", "Finance", "Financial Analyst", "grace@enterprise.com", "analyst", 950000, "2023-08-15", "Active"],
        ["EMP008", "Henry Brown", "Sales", "Sales Manager", "henry@enterprise.com", "finance", 1300000, "2021-09-01", "Active"],
        ["EMP009", "Iris Taylor", "Engineering", "DevOps Engineer", "iris@enterprise.com", "developer", 1250000, "2022-04-12", "Active"],
        ["EMP010", "James Anderson", "HR", "Recruiter", "james@enterprise.com", "hr", 750000, "2024-02-28", "Active"],
    ]
    filepath = os.path.join(BASE_DATA_DIR, "csv", "employees.csv")
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["employee_id", "name", "department", "designation", "email", "role", "annual_salary_inr", "joining_date", "status"])
        writer.writerows(employees)
    print("Generated: employees.csv")


def generate_financial_csv():
    records = []
    departments = ["Engineering", "Finance", "HR", "Sales", "Marketing", "Operations"]
    quarters = ["Q1-2025", "Q2-2025", "Q3-2025", "Q4-2025", "Q1-2026"]
    for dept in departments:
        for quarter in quarters:
            budget = random.randint(2000000, 8000000)
            actual = random.randint(int(budget * 0.8), int(budget * 1.15))
            variance = actual - budget
            records.append([dept, quarter, budget, actual, variance, "INR", "Approved" if variance < 0 else "Over Budget"])

    filepath = os.path.join(BASE_DATA_DIR, "csv", "financial_records.csv")
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["department", "quarter", "budget_inr", "actual_spend_inr", "variance_inr", "currency", "status"])
        writer.writerows(records)
    print("Generated: financial_records.csv")


def generate_audit_logs():
    actions = ["LOGIN", "LOGOUT", "DATA_ACCESS", "FILE_DOWNLOAD", "PERMISSION_CHANGE", "FAILED_LOGIN", "RECORD_UPDATE", "RECORD_DELETE"]
    users = ["alice@enterprise.com", "bob@enterprise.com", "carol@enterprise.com", "dave@enterprise.com", "frank@enterprise.com"]
    systems = ["ERP", "HRMS", "Finance Portal", "Document Management", "CRM", "Analytics Dashboard"]

    logs = []
    base_time = datetime.now() - timedelta(days=30)
    for i in range(50):
        event_time = base_time + timedelta(hours=random.randint(0, 720))
        action = random.choice(actions)
        user = random.choice(users)
        system = random.choice(systems)
        status = "FAILED" if action == "FAILED_LOGIN" or random.random() < 0.05 else "SUCCESS"
        logs.append({
            "log_id": f"LOG-{str(i+1).zfill(4)}",
            "timestamp": event_time.isoformat(),
            "user": user,
            "action": action,
            "system": system,
            "ip_address": f"192.168.{random.randint(1,10)}.{random.randint(1,255)}",
            "status": status,
            "details": f"User {user} performed {action} on {system}",
            "risk_level": "HIGH" if status == "FAILED" or action in ["PERMISSION_CHANGE", "RECORD_DELETE"] else "LOW"
        })

    filepath = os.path.join(BASE_DATA_DIR, "json_logs", "audit_trail.json")
    with open(filepath, "w") as f:
        json.dump(logs, f, indent=2)
    print("Generated: audit_trail.json")


def generate_security_alerts():
    alerts = [
        {"alert_id": "ALT-001", "timestamp": "2026-06-01T02:34:00", "type": "BRUTE_FORCE", "severity": "HIGH", "user": "unknown", "source_ip": "185.220.101.45", "target": "VPN Gateway", "status": "Blocked", "description": "50 failed login attempts in 5 minutes from external IP"},
        {"alert_id": "ALT-002", "timestamp": "2026-06-03T14:22:00", "type": "DATA_EXFILTRATION", "severity": "CRITICAL", "user": "frank@enterprise.com", "source_ip": "192.168.5.88", "target": "Finance Portal", "status": "Investigating", "description": "Unusual large data download from Finance Portal by intern account"},
        {"alert_id": "ALT-003", "timestamp": "2026-06-05T09:11:00", "type": "PRIVILEGE_ESCALATION", "severity": "HIGH", "user": "temp_contractor_01", "source_ip": "192.168.3.22", "target": "ERP System", "status": "Resolved", "description": "Contractor account attempted to access admin module"},
        {"alert_id": "ALT-004", "timestamp": "2026-06-08T16:45:00", "type": "MALWARE_DETECTED", "severity": "CRITICAL", "user": "dave@enterprise.com", "source_ip": "192.168.4.15", "target": "Developer Workstation", "status": "Quarantined", "description": "Trojan detected in downloaded dependency package"},
        {"alert_id": "ALT-005", "timestamp": "2026-06-10T11:30:00", "type": "POLICY_VIOLATION", "severity": "MEDIUM", "user": "henry@enterprise.com", "source_ip": "192.168.7.33", "target": "Email System", "status": "Warning Issued", "description": "Employee sent client data to personal email address"},
    ]
    filepath = os.path.join(BASE_DATA_DIR, "json_logs", "security_alerts.json")
    with open(filepath, "w") as f:
        json.dump(alerts, f, indent=2)
    print("Generated: security_alerts.json")


def generate_compliance_record():
    content = """GDPR COMPLIANCE ASSESSMENT REPORT
Document ID: COMP-2026-GDPR-001
Assessment Date: March 15, 2026
Assessor: External Audit Firm - SecureAudit LLP
Classification: RESTRICTED

EXECUTIVE SUMMARY
The enterprise has achieved 87% compliance with GDPR requirements as of Q1 2026.
Three critical findings and five minor observations were identified.

CRITICAL FINDINGS:

CF-001: Data Retention Policy Not Enforced
- Description: Customer data in legacy CRM system retained beyond 36-month policy limit.
- Risk Level: HIGH
- Affected Systems: Legacy CRM (v2.1)
- Data Subjects Impacted: Approximately 12,000 EU customers
- Remediation Deadline: June 30, 2026
- Status: IN PROGRESS

CF-002: Right to Erasure Process Gap
- Description: Manual erasure process takes 45+ days, exceeding GDPR 30-day requirement.
- Risk Level: HIGH
- Remediation: Automate erasure workflow via new DMS integration
- Deadline: July 15, 2026
- Status: PLANNED

CF-003: Third-Party Data Processor Agreements
- Description: 3 of 18 vendors lack updated Data Processing Agreements (DPAs).
- Risk Level: MEDIUM-HIGH
- Vendors: CloudStore Inc, DataSync Ltd, AnalyticsPro
- Deadline: May 30, 2026
- Status: COMPLETED

DATA SUBJECT RIGHTS PERFORMANCE (Jan-Mar 2026):
- Access Requests Received: 234
- Access Requests Fulfilled on Time: 219 (93.6%)
- Erasure Requests Received: 87
- Erasure Requests Fulfilled on Time: 71 (81.6%) - BELOW TARGET
- Portability Requests: 12 - All fulfilled on time

RECOMMENDED ACTIONS:
1. Automate data lifecycle management across all systems
2. Implement Privacy by Design in new product development
3. Conduct annual GDPR refresher training for all staff
4. Establish dedicated Data Protection team with DPO reporting to Board
"""
    with open(os.path.join(BASE_DATA_DIR, "compliance", "gdpr_compliance_report.txt"), "w") as f:
        f.write(content)
    print("Generated: gdpr_compliance_report.txt")


def generate_technical_report():
    content = """SYSTEM PERFORMANCE REPORT - Q1 2026
Report Type: Technical Operations
Prepared by: Infrastructure Team
Date: April 5, 2026

EXECUTIVE SUMMARY
Overall system availability maintained at 99.72% SLA compliance across all production services.
Three major incidents recorded. API response times improved by 23% following infrastructure upgrade.

INFRASTRUCTURE OVERVIEW
- Total Servers: 47 (32 physical, 15 cloud VM)
- Cloud Provider: AWS (primary), Azure (DR)
- Primary Region: ap-south-1 (Mumbai)
- DR Region: ap-southeast-1 (Singapore)
- Total Monthly Cloud Spend: $42,800

SERVICE AVAILABILITY (Jan-Mar 2026):
- ERP System: 99.81% (Target: 99.9%) - Minor miss
- Finance Portal: 99.95% - Exceeds target
- HRMS: 99.63% - Below target (incident on Feb 14)
- CRM: 99.88% - Meets target
- Analytics Dashboard: 99.71% - Meets target

MAJOR INCIDENTS:
INC-001 (Jan 18): Database failover failure during maintenance window
- Duration: 4 hours 22 minutes
- Root Cause: Replication lag not detected before failover
- Impact: ERP system unavailable for 280 users
- Resolution: Updated failover scripts with pre-check validation

INC-002 (Feb 14): HRMS outage due to memory leak
- Duration: 6 hours 10 minutes
- Root Cause: Memory leak in leave management module v3.4.1
- Impact: HR team unable to process payroll for 2 hours
- Resolution: Emergency patch deployed, module rolled back to v3.3.8

INC-003 (Mar 29): DDoS attack on public API gateway
- Duration: 45 minutes
- Root Cause: External DDoS targeting public endpoints
- Impact: External customer API degraded
- Resolution: AWS Shield Advanced activation + WAF rule updates

PERFORMANCE METRICS:
- Average API Response Time: 187ms (previous quarter: 243ms) - 23% improvement
- Database Query P95 Latency: 45ms
- Peak Concurrent Users: 1,247 (Feb 28, payroll processing day)
- Total Incidents: 3 major, 12 minor
- Mean Time to Resolution (MTTR): 3.2 hours

UPCOMING INITIATIVES Q2 2026:
1. Kubernetes migration for microservices (Target: June 2026)
2. PostgreSQL upgrade from v13 to v16
3. Implementation of centralized logging with ELK Stack
4. Zero-trust network architecture rollout
"""
    with open(os.path.join(BASE_DATA_DIR, "reports", "system_performance_q1_2026.txt"), "w") as f:
        f.write(content)
    print("Generated: system_performance_q1_2026.txt")


if __name__ == "__main__":
    print("Generating synthetic enterprise datasets...\n")
    generate_hr_policy()
    generate_it_security_policy()
    generate_employee_csv()
    generate_financial_csv()
    generate_audit_logs()
    generate_security_alerts()
    generate_compliance_record()
    generate_technical_report()
    print("\nAll synthetic data generated successfully!")
    print(f"Data directory: {BASE_DATA_DIR}")