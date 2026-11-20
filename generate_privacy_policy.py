"""Generate Privacy Policy PDF for Clietz Inc."""
from fpdf import FPDF

OUTPUT = "/home/cml/code/projects/clietz-net/Clietz_Inc_Privacy_Policy.pdf"


class PolicyPDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(120, 120, 120)
            self.cell(0, 8, "Clietz Inc. - Privacy Policy", align="L")
            self.cell(0, 8, "clietz.net", align="R", new_x="LMARGIN", new_y="NEXT")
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
        self.set_font("Helvetica", "B", 22)
        self.set_text_color(40, 40, 40)
        self.cell(0, 12, "Privacy Policy", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(20)
        self.set_font("Helvetica", "", 11)
        self.set_text_color(80, 80, 80)
        for line in [
            "Effective Date: March 26, 2026",
            "Last Updated: March 26, 2026",
            "",
            "Clietz Inc.",
            "https://clietz.net",
            "info@clietz.net",
        ]:
            self.cell(0, 7, line, align="C", new_x="LMARGIN", new_y="NEXT")

    def section_heading(self, num, title):
        self.ln(6)
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(30, 64, 175)
        self.cell(0, 10, f"{num}. {title}", new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def sub_heading(self, title):
        self.ln(3)
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(40, 40, 40)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def body(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 5.5, text)
        self.ln(1)

    def bullet(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(50, 50, 50)
        self.cell(8, 5.5, "-")
        self.multi_cell(0, 5.5, text)
        self.ln(0.5)


pdf = PolicyPDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=20)

# Title Page
pdf.title_page()

# Table of Contents
pdf.add_page()
pdf.set_font("Helvetica", "B", 16)
pdf.set_text_color(30, 64, 175)
pdf.cell(0, 12, "Table of Contents", new_x="LMARGIN", new_y="NEXT")
pdf.ln(4)
toc = [
    "1. Introduction",
    "2. Information We Collect",
    "3. How We Collect Information",
    "4. How We Use Your Information",
    "5. Financial Data and Third-Party Services",
    "6. Information Sharing and Disclosure",
    "7. Data Retention",
    "8. Data Security",
    "9. Your Rights and Choices",
    "10. California Privacy Rights (CCPA/CPRA)",
    "11. Children's Privacy",
    "12. Third-Party Links",
    "13. International Data Transfers",
    "14. Changes to This Privacy Policy",
    "15. Contact Us",
]
pdf.set_font("Helvetica", "", 11)
pdf.set_text_color(50, 50, 50)
for item in toc:
    pdf.cell(0, 7, item, new_x="LMARGIN", new_y="NEXT")

# --- Sections ---
pdf.add_page()

# 1. Introduction
pdf.section_heading("1", "Introduction")
pdf.body(
    'Clietz Inc. ("Clietz," "we," "us," or "our") is committed to protecting the privacy '
    "of our clients, website visitors, and end users. This Privacy Policy describes how we "
    "collect, use, disclose, and safeguard your information when you visit our website "
    "(https://clietz.net), use our services, or interact with us in any capacity."
)
pdf.body(
    "Clietz Inc. provides home automation consulting services. In certain service offerings, "
    "we may access financial data on your behalf through third-party financial data aggregation "
    "services, including Plaid Inc. This Privacy Policy explains our practices regarding such "
    "data in detail."
)
pdf.body(
    "By using our website or engaging our services, you consent to the collection and use of "
    "your information as described in this Privacy Policy. If you do not agree with the terms "
    "of this Privacy Policy, please do not access our website or use our services."
)

# 2. Information We Collect
pdf.section_heading("2", "Information We Collect")

pdf.sub_heading("2.1 Personal Information You Provide")
pdf.body("We may collect the following categories of personal information that you voluntarily provide to us:")
pdf.bullet("Contact information: name, email address, phone number, and mailing address.")
pdf.bullet("Business information: company name, job title, and project requirements.")
pdf.bullet("Communication records: contents of emails, messages, and other correspondence with us.")
pdf.bullet("Account credentials: if you create an account with us, your username and password (stored in hashed form).")

pdf.sub_heading("2.2 Financial Information")
pdf.body(
    "With your explicit consent, we may collect financial information through authorized "
    "third-party services to provide our consulting services. This may include:"
)
pdf.bullet("Bank account and routing numbers (tokenized -- we do not store raw account numbers).")
pdf.bullet("Transaction history: dates, amounts, merchant names, and transaction categories.")
pdf.bullet("Account balances and account type information.")
pdf.bullet("Account holder name as provided by your financial institution.")

pdf.sub_heading("2.3 Information Collected Automatically")
pdf.body("When you visit our website, we may automatically collect:")
pdf.bullet("Device and browser information: IP address, browser type and version, operating system, and device identifiers.")
pdf.bullet("Usage data: pages visited, time spent on pages, referring URL, and navigation paths.")
pdf.bullet("Cookies and similar technologies: as described in Section 2.4 below.")

pdf.sub_heading("2.4 Cookies and Tracking Technologies")
pdf.body(
    "Our website may use cookies and similar tracking technologies to enhance your experience. "
    "We use only essential cookies required for website functionality. We do not use advertising "
    "or behavioral tracking cookies. You may disable cookies through your browser settings, though "
    "this may affect certain website functionality."
)

# 3. How We Collect Information
pdf.section_heading("3", "How We Collect Information")
pdf.body("We collect information through the following methods:")
pdf.bullet("Directly from you: when you contact us, request a consultation, engage our services, or submit information through our website.")
pdf.bullet("From third-party services: with your explicit authorization, we may receive financial data from services such as Plaid Inc., which connects to your financial institutions on your behalf.")
pdf.bullet("Automatically: through cookies, server logs, and similar technologies when you interact with our website.")
pdf.bullet("From your financial institutions: indirectly, through authorized third-party data aggregation services that retrieve your financial data with your consent.")

# 4. How We Use Your Information
pdf.section_heading("4", "How We Use Your Information")
pdf.body("We use the information we collect for the following purposes:")
pdf.bullet("Service delivery: to provide, maintain, and improve our home automation consulting services.")
pdf.bullet("Financial analysis: to analyze your financial data as part of our consulting engagement, solely as authorized by you.")
pdf.bullet("Communication: to respond to inquiries, provide customer support, and send service-related communications.")
pdf.bullet("Security: to protect our systems, detect fraud, and ensure the safety of your data.")
pdf.bullet("Legal compliance: to comply with applicable laws, regulations, and legal processes.")
pdf.bullet("Business operations: to manage our internal operations, including billing, record-keeping, and quality assurance.")
pdf.body(
    "We do not use your information for purposes beyond those described above without obtaining "
    "your additional consent."
)

# 5. Financial Data and Third-Party Services
pdf.section_heading("5", "Financial Data and Third-Party Services")

pdf.sub_heading("5.1 Plaid Integration")
pdf.body(
    "We use Plaid Inc. (https://plaid.com) to securely connect to your financial accounts and "
    "retrieve transaction and account data on your behalf. When you connect a financial account "
    "through Plaid:"
)
pdf.bullet("You provide your credentials directly to Plaid, not to Clietz Inc. We never see or store your banking login credentials.")
pdf.bullet("Plaid retrieves your financial data from your institution and transmits it to us over encrypted channels (TLS 1.2+).")
pdf.bullet("Your use of Plaid is subject to Plaid's own privacy policy, available at https://plaid.com/legal.")

pdf.sub_heading("5.2 Our Commitments Regarding Financial Data")
pdf.bullet("Consent: We will only access your financial data after receiving your explicit, informed consent.")
pdf.bullet("Purpose limitation: Financial data is used solely for the consulting services you have engaged us to provide.")
pdf.bullet("No sale of data: We do not sell, rent, or trade your financial data to any third party, under any circumstances.")
pdf.bullet("No unauthorized sharing: We do not share your financial data with third parties except as described in Section 6 of this policy.")
pdf.bullet("Data minimization: We collect only the financial data necessary for the specific services you have requested.")
pdf.bullet("Revocation: You may revoke your consent and disconnect your financial accounts at any time by contacting us.")

# 6. Information Sharing and Disclosure
pdf.section_heading("6", "Information Sharing and Disclosure")
pdf.body("We do not sell your personal information. We may share your information only in the following limited circumstances:")

pdf.sub_heading("6.1 Service Providers")
pdf.body(
    "We may share your information with trusted third-party service providers who assist us in "
    "operating our business, such as cloud hosting providers, payment processors, and analytics "
    "services. These providers are contractually obligated to protect your data and may only use "
    "it to provide services to us."
)

pdf.sub_heading("6.2 Legal Requirements")
pdf.body("We may disclose your information if required to do so by law, or in good faith belief that such action is necessary to:")
pdf.bullet("Comply with a legal obligation, subpoena, court order, or governmental request.")
pdf.bullet("Protect and defend the rights or property of Clietz Inc.")
pdf.bullet("Prevent or investigate possible wrongdoing in connection with our services.")
pdf.bullet("Protect the personal safety of our users or the public.")

pdf.sub_heading("6.3 Business Transfers")
pdf.body(
    "In the event of a merger, acquisition, or sale of all or a portion of our assets, your "
    "information may be transferred as part of that transaction. We will notify you via email "
    "or prominent notice on our website before your information is transferred and becomes "
    "subject to a different privacy policy."
)

pdf.sub_heading("6.4 With Your Consent")
pdf.body("We may share your information with third parties when you have given us explicit consent to do so.")

# 7. Data Retention
pdf.section_heading("7", "Data Retention")
pdf.body("We retain your information only for as long as necessary to fulfill the purposes described in this policy:")
pdf.bullet("Contact and business information: retained for the duration of our business relationship and up to 3 years thereafter for record-keeping purposes.")
pdf.bullet("Financial data: retained for no longer than 12 months after the purpose for collection has been fulfilled, unless a longer retention period is required by law.")
pdf.bullet("Website usage data: retained for up to 12 months.")
pdf.bullet("Communication records: retained for the duration of our business relationship and up to 2 years thereafter.")
pdf.body(
    "When data is no longer needed, it is securely deleted or anonymized using industry-standard "
    "methods that prevent recovery."
)

# 8. Data Security
pdf.section_heading("8", "Data Security")
pdf.body(
    "We implement appropriate technical and organizational measures to protect your information "
    "against unauthorized access, alteration, disclosure, or destruction. These measures include:"
)
pdf.bullet("Encryption: All data is encrypted in transit using TLS 1.2 or higher. Sensitive data is encrypted at rest using AES-256 or equivalent.")
pdf.bullet("Access controls: Access to personal and financial data is restricted to authorized personnel on a need-to-know basis, with multi-factor authentication required.")
pdf.bullet("Monitoring: We maintain audit logs and monitoring systems to detect and respond to security incidents.")
pdf.bullet("Vendor security: Third-party service providers are assessed for security practices and contractually bound to protect your data.")
pdf.body(
    "While we strive to protect your information, no method of transmission over the internet "
    "or electronic storage is 100% secure. We cannot guarantee absolute security, but we are "
    "committed to maintaining industry-standard protections."
)

# 9. Your Rights and Choices
pdf.section_heading("9", "Your Rights and Choices")
pdf.body("Depending on your jurisdiction, you may have the following rights regarding your personal information:")
pdf.bullet("Access: You may request a copy of the personal information we hold about you.")
pdf.bullet("Correction: You may request that we correct any inaccurate or incomplete personal information.")
pdf.bullet("Deletion: You may request that we delete your personal information, subject to certain legal exceptions.")
pdf.bullet("Portability: You may request a copy of your data in a structured, commonly used, machine-readable format.")
pdf.bullet("Restriction: You may request that we restrict the processing of your personal information in certain circumstances.")
pdf.bullet("Objection: You may object to our processing of your personal information for certain purposes.")
pdf.bullet("Withdrawal of consent: Where processing is based on consent, you may withdraw your consent at any time.")
pdf.body(
    "To exercise any of these rights, please contact us at info@clietz.net. We will respond to "
    "your request within 30 days, or within the timeframe required by applicable law."
)

# 10. CCPA/CPRA
pdf.section_heading("10", "California Privacy Rights (CCPA/CPRA)")
pdf.body(
    "If you are a California resident, you have additional rights under the California Consumer "
    "Privacy Act (CCPA) and the California Privacy Rights Act (CPRA):"
)
pdf.bullet("Right to know: You may request that we disclose the categories and specific pieces of personal information we have collected about you, the categories of sources, the business purposes for collection, and the categories of third parties with whom we share your information.")
pdf.bullet("Right to delete: You may request deletion of your personal information, subject to certain exceptions.")
pdf.bullet("Right to opt out of sale: We do not sell your personal information. If this changes, we will provide a clear opt-out mechanism.")
pdf.bullet("Right to non-discrimination: We will not discriminate against you for exercising your privacy rights.")
pdf.bullet("Right to correct: You may request correction of inaccurate personal information.")
pdf.bullet("Right to limit use of sensitive personal information: You may direct us to limit the use of your sensitive personal information to purposes necessary to provide the services you have requested.")
pdf.body(
    "To submit a CCPA/CPRA request, contact us at info@clietz.net or by mail at the address "
    "listed in Section 15. We will verify your identity before processing your request."
)

# 11. Children's Privacy
pdf.section_heading("11", "Children's Privacy")
pdf.body(
    "Our services are not directed to individuals under the age of 18. We do not knowingly "
    "collect personal information from children. If we become aware that we have collected "
    "personal information from a child under 18, we will take steps to delete that information "
    "promptly. If you believe we have collected information from a child, please contact us "
    "at info@clietz.net."
)

# 12. Third-Party Links
pdf.section_heading("12", "Third-Party Links")
pdf.body(
    "Our website may contain links to third-party websites or services that are not owned or "
    "controlled by Clietz Inc. We are not responsible for the privacy practices of these third "
    "parties. We encourage you to review the privacy policies of any third-party sites you visit."
)

# 13. International Data Transfers
pdf.section_heading("13", "International Data Transfers")
pdf.body(
    "Clietz Inc. is based in the United States. If you access our services from outside the "
    "United States, please be aware that your information may be transferred to, stored, and "
    "processed in the United States, where data protection laws may differ from those in your "
    "jurisdiction. By using our services, you consent to this transfer."
)

# 14. Changes
pdf.section_heading("14", "Changes to This Privacy Policy")
pdf.body(
    "We may update this Privacy Policy from time to time to reflect changes in our practices, "
    "technologies, legal requirements, or other factors. When we make material changes, we will:"
)
pdf.bullet('Update the "Last Updated" date at the top of this policy.')
pdf.bullet("Post a prominent notice on our website.")
pdf.bullet("Notify you by email if the changes materially affect how we handle your personal information.")
pdf.body(
    "We encourage you to review this Privacy Policy periodically. Your continued use of our "
    "services after changes are posted constitutes your acceptance of the updated policy."
)

# 15. Contact Us
pdf.section_heading("15", "Contact Us")
pdf.body("If you have questions, concerns, or requests regarding this Privacy Policy or our data practices, please contact us:")
pdf.ln(2)
pdf.set_font("Helvetica", "B", 10)
pdf.set_text_color(50, 50, 50)
for line in [
    "Clietz Inc.",
    "Email: info@clietz.net",
    "Website: https://clietz.net",
]:
    pdf.cell(0, 7, line, new_x="LMARGIN", new_y="NEXT")

pdf.ln(6)
pdf.body(
    "We will acknowledge your inquiry within 5 business days and provide a substantive response "
    "within 30 days, or within the timeframe required by applicable law."
)

# Generate
pdf.output(OUTPUT)

import os
size = os.path.getsize(OUTPUT)
print(f"Generated: {OUTPUT}")
print(f"Size: {size:,} bytes ({size / 1024:.0f} KB)")
print(f"Pages: {pdf.page_no()}")
