"""Generate Information Security Policy PDF for Clietz Inc."""
from fpdf import FPDF

OUTPUT = "/home/cml/code/projects/clietz-net/Clietz_Inc_Information_Security_Policy.pdf"


class PolicyPDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(120, 120, 120)
            self.cell(0, 8, "Clietz Inc. - Information Security Policy", align="L")
            self.cell(0, 8, "Confidential", align="R", new_x="LMARGIN", new_y="NEXT")
            self.line(10, 16, 200, 16)
            self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def title_page(self):
        self.add_page()
        self.ln(60)
        self.set_font("Helvetica", "B", 28)
        self.set_text_color(30, 64, 175)
        self.cell(0, 14, "Clietz Inc.", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(8)
        self.set_font("Helvetica", "B", 20)
        self.set_text_color(40, 40, 40)
        self.cell(0, 12, "Information Security Policy", align="C", new_x="LMARGIN", new_y="NEXT")
        self.cell(0, 12, "and Procedures", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(20)
        self.set_font("Helvetica", "", 11)
        self.set_text_color(80, 80, 80)
        for line in [
            "Document Version: 1.0",
            "Effective Date: March 26, 2026",
            "Last Reviewed: March 26, 2026",
            "Next Review Date: March 26, 2027",
            "",
            "Classification: Confidential",
            "Owner: Chief Executive Officer",
            "",
            "Clietz Inc.",
            "clietz.net",
        ]:
            self.cell(0, 7, line, align="C", new_x="LMARGIN", new_y="NEXT")

    def section_heading(self, num, title):
        self.ln(6)
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(30, 64, 175)
        self.cell(0, 10, f"{num}. {title}", new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def sub_heading(self, num, title):
        self.ln(3)
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(40, 40, 40)
        self.cell(0, 8, f"{num} {title}", new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def body(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 5.5, text)
        self.ln(1)

    def bullet(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(50, 50, 50)
        x = self.get_x()
        self.cell(8, 5.5, "-")
        self.multi_cell(0, 5.5, text)
        self.ln(0.5)


pdf = PolicyPDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=20)

# --- Title Page ---
pdf.title_page()

# --- Table of Contents ---
pdf.add_page()
pdf.set_font("Helvetica", "B", 16)
pdf.set_text_color(30, 64, 175)
pdf.cell(0, 12, "Table of Contents", new_x="LMARGIN", new_y="NEXT")
pdf.ln(4)
toc = [
    "1. Purpose and Scope",
    "2. Governance and Responsibilities",
    "3. Risk Assessment and Management",
    "4. Asset Management",
    "5. Access Control",
    "6. Authentication",
    "7. Data Classification and Protection",
    "8. Encryption",
    "9. Network Security",
    "10. Vulnerability Management",
    "11. Change Management",
    "12. Monitoring, Logging, and Audit Trails",
    "13. Incident Response",
    "14. Business Continuity and Disaster Recovery",
    "15. Vendor and Third-Party Management",
    "16. Personnel Security",
    "17. Security Awareness Training",
    "18. Consumer Privacy and Consent",
    "19. Data Retention and Deletion",
    "20. Acceptable Use",
    "21. Policy Review and Maintenance",
    "Appendix A: Definitions",
    "Appendix B: Revision History",
]
pdf.set_font("Helvetica", "", 11)
pdf.set_text_color(50, 50, 50)
for item in toc:
    pdf.cell(0, 7, item, new_x="LMARGIN", new_y="NEXT")

# --- Sections ---
pdf.add_page()

# 1. Purpose and Scope
pdf.section_heading("1", "Purpose and Scope")
pdf.body(
    "This Information Security Policy establishes the principles, standards, and procedures "
    "that Clietz Inc. follows to identify, mitigate, and monitor information security risks "
    "relevant to its business operations. This policy applies to all employees, contractors, "
    "and third-party service providers who access Clietz Inc. systems, data, or infrastructure."
)
pdf.body(
    "The objectives of this policy are to:"
)
pdf.bullet("Protect the confidentiality, integrity, and availability of information assets, including consumer financial data obtained through third-party integrations (e.g., Plaid).")
pdf.bullet("Establish a risk management framework for identifying, assessing, and mitigating security threats.")
pdf.bullet("Ensure compliance with applicable laws, regulations, and contractual obligations, including data protection requirements of financial data aggregation partners.")
pdf.bullet("Define roles and responsibilities for information security governance.")
pdf.bullet("Provide a foundation for continuous improvement of the organization's security posture.")

# 2. Governance
pdf.section_heading("2", "Governance and Responsibilities")
pdf.body(
    "Information security governance at Clietz Inc. is overseen by the Chief Executive Officer (CEO), "
    "who serves as the designated security officer responsible for the implementation and enforcement "
    "of this policy."
)
pdf.sub_heading("2.1", "Responsibilities")
pdf.bullet("CEO / Security Officer: Owns this policy, ensures adequate resources are allocated to security initiatives, reviews and approves policy changes, and serves as the escalation point for security incidents.")
pdf.bullet("All Personnel: Are responsible for understanding and complying with this policy, reporting suspected security incidents, and completing required security awareness training.")
pdf.bullet("Third-Party Providers: Must comply with applicable sections of this policy as defined in contractual agreements and are subject to periodic security assessments.")

pdf.sub_heading("2.2", "Policy Governance Cycle")
pdf.body(
    "This policy is reviewed at least annually, or more frequently when significant changes occur "
    "to the threat landscape, business operations, or regulatory requirements. All reviews and "
    "updates are documented in the revision history (Appendix B)."
)

# 3. Risk Assessment
pdf.section_heading("3", "Risk Assessment and Management")
pdf.body(
    "Clietz Inc. maintains a risk management process to systematically identify, assess, and "
    "mitigate information security risks."
)
pdf.sub_heading("3.1", "Risk Identification")
pdf.bullet("An inventory of information assets and their associated risks is maintained and reviewed quarterly.")
pdf.bullet("Threat intelligence from vendor advisories, industry alerts, and public vulnerability databases (e.g., CVE/NVD) is monitored on an ongoing basis.")
pdf.bullet("Risks are identified through regular assessments, vulnerability scans, and review of security incidents and near-misses.")

pdf.sub_heading("3.2", "Risk Assessment")
pdf.bullet("Identified risks are evaluated based on likelihood of occurrence and potential business impact.")
pdf.bullet("Risks are categorized as Critical, High, Medium, or Low and documented in a risk register.")

pdf.sub_heading("3.3", "Risk Mitigation")
pdf.bullet("For each identified risk, a treatment plan is developed: mitigate, transfer, accept, or avoid.")
pdf.bullet("Mitigation controls are implemented according to risk priority and tracked to completion.")
pdf.bullet("Residual risk is documented and accepted only with explicit approval from the Security Officer.")

pdf.sub_heading("3.4", "Ongoing Monitoring")
pdf.bullet("The risk register is reviewed quarterly and updated as new risks emerge or existing risks change.")
pdf.bullet("Key risk indicators (KRIs) are tracked and reported to leadership.")

# 4. Asset Management
pdf.section_heading("4", "Asset Management")
pdf.body(
    "Clietz Inc. maintains an inventory of all information assets, including hardware, software, "
    "cloud services, and data stores."
)
pdf.bullet("All endpoints (laptops, workstations, mobile devices) are registered in the asset inventory upon provisioning.")
pdf.bullet("Cloud infrastructure and SaaS subscriptions are tracked and reviewed quarterly for continued business need and security posture.")
pdf.bullet("Decommissioned assets are securely wiped or destroyed before disposal, following NIST SP 800-88 guidelines.")

# 5. Access Control
pdf.section_heading("5", "Access Control")
pdf.body(
    "Access to systems, applications, and data is governed by the principle of least privilege. "
    "Users are granted only the minimum access necessary to perform their job functions."
)
pdf.sub_heading("5.1", "Access Provisioning")
pdf.bullet("Access requests must be documented and approved by the Security Officer prior to provisioning.")
pdf.bullet("Role-based access control (RBAC) is used where supported by the system.")
pdf.bullet("Privileged accounts (administrative access) are strictly limited and require additional authorization.")

pdf.sub_heading("5.2", "Access Review")
pdf.bullet("Access rights are reviewed at least quarterly to ensure appropriateness.")
pdf.bullet("Access is promptly revoked upon role change, termination, or contract end -- within 24 hours of notification.")

pdf.sub_heading("5.3", "Privileged Access Management")
pdf.bullet("Privileged accounts are inventoried and monitored separately from standard user accounts.")
pdf.bullet("Use of privileged accounts is logged and subject to periodic audit review.")
pdf.bullet("Shared or generic privileged accounts are prohibited; all privileged access is attributable to an individual.")

# 6. Authentication
pdf.section_heading("6", "Authentication")
pdf.body(
    "Strong authentication mechanisms are required for all access to Clietz Inc. systems and data."
)
pdf.bullet("Multi-factor authentication (MFA) is required for all access to production systems, cloud services, source code repositories, and administrative consoles.")
pdf.bullet("MFA methods include hardware security keys (FIDO2/WebAuthn), authenticator apps (TOTP), or push-based authentication. SMS-based OTP is not permitted as a sole second factor for production systems.")
pdf.bullet("Passwords must meet minimum complexity requirements: at least 12 characters, and must not be reused across services. A password manager is required.")
pdf.bullet("Service accounts and API keys are managed through secure credential stores and rotated at least every 90 days.")

# 7. Data Classification
pdf.section_heading("7", "Data Classification and Protection")
pdf.body(
    "All data handled by Clietz Inc. is classified according to sensitivity to ensure appropriate "
    "protective controls are applied."
)
pdf.sub_heading("7.1", "Classification Levels")
pdf.bullet("Confidential: Consumer financial data (transactions, account information), API credentials, encryption keys, and personally identifiable information (PII). Requires encryption at rest and in transit, strict access controls, and audit logging.")
pdf.bullet("Internal: Business operations data, internal communications, and non-public documentation. Requires access controls and reasonable protection against unauthorized disclosure.")
pdf.bullet("Public: Marketing materials, website content, and information explicitly approved for public release. No special handling required.")

pdf.sub_heading("7.2", "Data Handling")
pdf.bullet("Confidential data must not be stored in unencrypted form on any device or medium.")
pdf.bullet("Confidential data must not be transmitted via unencrypted channels (e.g., plain email, HTTP).")
pdf.bullet("Data is handled in accordance with the classification level throughout its lifecycle: creation, storage, transmission, and destruction.")

# 8. Encryption
pdf.section_heading("8", "Encryption")
pdf.sub_heading("8.1", "Encryption in Transit")
pdf.bullet("All client-server communications use TLS 1.2 or higher. TLS 1.0 and 1.1 are disabled.")
pdf.bullet("API communications with third-party services (e.g., Plaid, Google Cloud) are conducted exclusively over HTTPS with certificate validation enabled.")

pdf.sub_heading("8.2", "Encryption at Rest")
pdf.bullet("Consumer financial data obtained through the Plaid API is encrypted at rest using AES-256 or equivalent.")
pdf.bullet("Cloud storage services used by Clietz Inc. employ server-side encryption with provider-managed or customer-managed keys.")
pdf.bullet("Full-disk encryption is enabled on all employee workstations and laptops.")
pdf.bullet("Encryption keys are managed securely, stored separately from encrypted data, and rotated annually or upon suspected compromise.")

# 9. Network Security
pdf.section_heading("9", "Network Security")
pdf.bullet("Network environments are segmented based on asset sensitivity and exposure level. Production systems handling consumer data are isolated from development and corporate environments.")
pdf.bullet("Firewall rules follow a default-deny policy; only explicitly authorized traffic is permitted.")
pdf.bullet("Remote access to production systems requires VPN with MFA.")
pdf.bullet("Wireless networks used for business purposes employ WPA3 or WPA2-Enterprise encryption.")
pdf.bullet("Network configurations are reviewed quarterly and after any significant infrastructure change.")

# 10. Vulnerability Management
pdf.section_heading("10", "Vulnerability Management")
pdf.body(
    "Clietz Inc. proactively identifies and remediates vulnerabilities across its infrastructure "
    "and applications."
)
pdf.sub_heading("10.1", "Scanning")
pdf.bullet("Vulnerability scans are conducted on all production systems and employee endpoints at least monthly.")
pdf.bullet("Dependency scanning (SCA) is performed on all application codebases to identify known vulnerable libraries.")

pdf.sub_heading("10.2", "Patch Management SLAs")
pdf.bullet("Critical vulnerabilities (CVSS >= 9.0): Remediated within 48 hours.")
pdf.bullet("High vulnerabilities (CVSS 7.0-8.9): Remediated within 7 days.")
pdf.bullet("Medium vulnerabilities (CVSS 4.0-6.9): Remediated within 30 days.")
pdf.bullet("Low vulnerabilities (CVSS < 4.0): Remediated within 90 days.")

pdf.sub_heading("10.3", "Endpoint Protection")
pdf.bullet("All endpoints are protected by anti-malware software with real-time scanning and automatic updates.")
pdf.bullet("Endpoint detection and response (EDR) capabilities are deployed on all company-managed devices.")

# 11. Change Management
pdf.section_heading("11", "Change Management")
pdf.body(
    "All changes to production systems and applications follow a defined change management process "
    "to minimize risk and ensure stability."
)
pdf.bullet("Changes are documented, including description, risk assessment, rollback plan, and approval.")
pdf.bullet("Code changes require peer review and approval before merging to the production branch.")
pdf.bullet("Automated testing (unit, integration) is executed as part of the CI/CD pipeline prior to deployment.")
pdf.bullet("Changes are tested in a pre-production environment before deployment to production.")
pdf.bullet("Emergency changes are permitted with post-implementation review and documentation within 24 hours.")

# 12. Monitoring, Logging, Audit Trails
pdf.section_heading("12", "Monitoring, Logging, and Audit Trails")
pdf.sub_heading("12.1", "Logging")
pdf.bullet("Audit logs are maintained for all access to production systems, authentication events, and administrative actions.")
pdf.bullet("Logs capture: timestamp, user/service identity, action performed, source IP, and outcome (success/failure).")
pdf.bullet("Logs are stored in a centralized, tamper-resistant logging system and retained for a minimum of 12 months.")

pdf.sub_heading("12.2", "Monitoring and Alerting")
pdf.bullet("Real-time monitoring is in place for critical systems, with automated alerts for anomalous activity, failed authentication attempts, and system errors.")
pdf.bullet("Alerts are triaged and investigated according to severity, with critical alerts responded to within 1 hour.")

pdf.sub_heading("12.3", "Audit")
pdf.bullet("Log reviews are conducted at least monthly to identify trends, anomalies, or indicators of compromise.")
pdf.bullet("Audit trail integrity is protected through access controls and immutable storage.")

# 13. Incident Response
pdf.section_heading("13", "Incident Response")
pdf.body(
    "Clietz Inc. maintains an incident response plan to ensure timely detection, containment, "
    "and resolution of security incidents."
)
pdf.sub_heading("13.1", "Incident Classification")
pdf.bullet("Security events are classified by severity (Critical, High, Medium, Low) based on data impact, system impact, and scope.")

pdf.sub_heading("13.2", "Response Process")
pdf.bullet("Detection: Incidents are detected through monitoring, alerts, user reports, or third-party notifications.")
pdf.bullet("Triage: Incidents are assessed for severity and scope within 1 hour of detection.")
pdf.bullet("Containment: Immediate actions are taken to limit the impact of the incident.")
pdf.bullet("Eradication: The root cause is identified and eliminated.")
pdf.bullet("Recovery: Affected systems are restored to normal operation with validation.")
pdf.bullet("Post-Incident Review: A lessons-learned analysis is completed within 5 business days, with findings documented and remediation actions tracked.")

pdf.sub_heading("13.3", "Notification")
pdf.bullet("Affected third-party partners (e.g., Plaid) are notified of incidents involving their data within 72 hours, or sooner if required by contract or regulation.")
pdf.bullet("Affected consumers are notified in accordance with applicable breach notification laws.")

# 14. Business Continuity
pdf.section_heading("14", "Business Continuity and Disaster Recovery")
pdf.bullet("Critical data is backed up at least daily, with backups stored in a geographically separate location.")
pdf.bullet("Backup restoration is tested at least semi-annually to verify data integrity and recoverability.")
pdf.bullet("Recovery time objective (RTO) and recovery point objective (RPO) are defined for all critical systems.")
pdf.bullet("The business continuity plan is reviewed and updated annually.")

# 15. Vendor Management
pdf.section_heading("15", "Vendor and Third-Party Management")
pdf.body(
    "Third-party vendors and service providers with access to Clietz Inc. systems or data are "
    "subject to security due diligence."
)
pdf.bullet("New vendors undergo a security assessment before onboarding, evaluating their security posture, certifications (e.g., SOC 2), and data handling practices.")
pdf.bullet("Vendor contracts include data protection requirements, incident notification obligations, and audit rights.")
pdf.bullet("Active vendor security posture is reviewed at least annually.")
pdf.bullet("Vendor access is provisioned on a least-privilege basis and revoked upon contract termination.")

# 16. Personnel Security
pdf.section_heading("16", "Personnel Security")
pdf.bullet("Background checks are conducted for all employees and contractors prior to granting access to systems or data.")
pdf.bullet("Non-disclosure agreements (NDAs) are signed by all personnel with access to confidential information.")
pdf.bullet("Offboarding procedures ensure access revocation within 24 hours of separation, return of company assets, and data wipe of personal devices used for work (if applicable).")

# 17. Security Awareness Training
pdf.section_heading("17", "Security Awareness Training")
pdf.bullet("All personnel receive security awareness training upon onboarding, covering this policy, phishing awareness, data handling, and incident reporting.")
pdf.bullet("Refresher training is conducted at least annually, with additional training when significant threats emerge.")
pdf.bullet("Training completion is tracked and documented. Non-compliance is escalated to the Security Officer.")

# 18. Consumer Privacy and Consent
pdf.section_heading("18", "Consumer Privacy and Consent")
pdf.bullet("Consumer data accessed through financial data aggregation services (e.g., Plaid) is collected only with the explicit, informed consent of the consumer.")
pdf.bullet("Consumers are informed of what data is collected, how it is used, and how long it is retained, prior to granting consent.")
pdf.bullet("Clietz Inc. does not sell consumer data obtained through the Plaid API or any other financial data aggregation service.")
pdf.bullet("Consumer data is used solely for the purposes disclosed at the time of consent.")
pdf.bullet("Consumers may revoke consent and request deletion of their data at any time. Deletion requests are fulfilled within 30 days.")

# 19. Data Retention and Deletion
pdf.section_heading("19", "Data Retention and Deletion")
pdf.bullet("Consumer financial data is retained only as long as necessary for the stated business purpose, and no longer than 12 months unless a longer retention is required by law.")
pdf.bullet("Upon expiration of the retention period, data is securely deleted using methods that prevent recovery (e.g., cryptographic erasure, secure overwrite).")
pdf.bullet("Data retention schedules are reviewed annually and updated as business or regulatory requirements change.")
pdf.bullet("Compliance with applicable privacy laws (e.g., CCPA, state data protection laws) is maintained.")

# 20. Acceptable Use
pdf.section_heading("20", "Acceptable Use")
pdf.bullet("Company systems and resources are to be used for authorized business purposes.")
pdf.bullet("Personal use of company devices is permitted in moderation, provided it does not introduce security risks or violate this policy.")
pdf.bullet("Use of unauthorized software, cloud services, or storage of company data on unapproved personal accounts is prohibited.")
pdf.bullet("Use of personal devices for business purposes (BYOD) requires enrollment in the company's device management program, or is otherwise prohibited for accessing confidential data.")

# 21. Policy Review
pdf.section_heading("21", "Policy Review and Maintenance")
pdf.body(
    "This policy is a living document maintained by the Security Officer."
)
pdf.bullet("Full policy review is conducted at least annually.")
pdf.bullet("Ad hoc reviews are triggered by significant security incidents, changes to the regulatory environment, material changes to business operations, or findings from audits.")
pdf.bullet("All personnel are notified of material policy changes and required to acknowledge the updated policy.")
pdf.bullet("Previous versions of this policy are retained for a minimum of 3 years for audit purposes.")

# Appendix A
pdf.add_page()
pdf.section_heading("A", "Appendix A: Definitions")
defs = [
    ("Consumer Data", "Financial transaction data, account information, and personally identifiable information obtained from consumers through financial data aggregation services."),
    ("Confidential Data", "Data classified at the highest sensitivity level requiring encryption, strict access controls, and audit logging."),
    ("MFA", "Multi-Factor Authentication -- requiring two or more independent factors (knowledge, possession, inherence) to verify identity."),
    ("RBAC", "Role-Based Access Control -- assigning permissions based on organizational roles rather than individual users."),
    ("PII", "Personally Identifiable Information -- any data that can directly or indirectly identify an individual."),
    ("SCA", "Software Composition Analysis -- automated identification of known vulnerabilities in third-party libraries and dependencies."),
    ("EDR", "Endpoint Detection and Response -- security tooling providing continuous monitoring and response for endpoint threats."),
    ("RTO", "Recovery Time Objective -- the maximum acceptable duration of downtime after a disruption."),
    ("RPO", "Recovery Point Objective -- the maximum acceptable amount of data loss measured in time."),
]
for term, defn in defs:
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(0, 6, term, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(0, 5.5, f"  {defn}")
    pdf.ln(2)

# Appendix B
pdf.section_heading("B", "Appendix B: Revision History")
pdf.set_font("Helvetica", "B", 10)
pdf.set_text_color(50, 50, 50)
col_w = [30, 25, 50, 85]
headers = ["Version", "Date", "Author", "Description"]
for i, h in enumerate(headers):
    pdf.cell(col_w[i], 7, h, border=1)
pdf.ln()
pdf.set_font("Helvetica", "", 10)
row = ["1.0", "2026-03-26", "CEO", "Initial policy creation"]
for i, val in enumerate(row):
    pdf.cell(col_w[i], 7, val, border=1)
pdf.ln()

# Generate
pdf.output(OUTPUT)

import os
size = os.path.getsize(OUTPUT)
print(f"Generated: {OUTPUT}")
print(f"Size: {size:,} bytes ({size / 1024:.0f} KB)")
print(f"Pages: {pdf.page_no()}")
