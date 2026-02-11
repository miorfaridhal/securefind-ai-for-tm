import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Check if running in demo mode or production mode
USE_REAL_AI = os.getenv("ANTHROPIC_API_KEY") is not None and os.getenv("ANTHROPIC_API_KEY") != "your_api_key_here"

if USE_REAL_AI:
    try:
        from anthropic import Anthropic
        anthropic_client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    except ImportError:
        st.error("⚠️ Anthropic library not installed. Run: pip install anthropic")
        USE_REAL_AI = False

# Page configuration
st.set_page_config(
    page_title="SecureFind AI - TM Internal Demo",
    page_icon="🔒",
    layout="wide"
)

# Sample security findings data
SAMPLE_HIGH_RISK = """
CRITICAL VULNERABILITY SCAN RESULTS - Production Environment
Scan Date: 2026-02-10
Scanner: Nessus Professional 10.5

========================================
CRITICAL FINDINGS (5)
========================================

1. CVE-2024-1234: SQL Injection in Customer Portal (CVSS 9.8)
   - Affected System: customer-portal.tm.com.my (10.50.100.25)
   - Description: Unauthenticated SQL injection in login form allows remote code execution
   - Proof of Concept: Successfully extracted database credentials
   - Status: EXPLOITABLE

2. CVE-2024-5678: Unpatched Apache Log4j RCE (CVSS 10.0)
   - Affected System: billing-api.internal.tm.net (172.16.50.10)
   - Description: Remote Code Execution via JNDI lookup
   - Public Exploit: Available on GitHub
   - Status: ACTIVELY EXPLOITED IN THE WILD

3. Exposed AWS Credentials in Public Repository
   - Repository: github.com/tm-internal/legacy-scripts
   - Credentials Found: AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY
   - Permissions: Full S3 and EC2 access to production account
   - Exposure Duration: 47 days

4. Default Admin Credentials on Network Devices (12 devices)
   - Affected: Cisco switches, routers in KL Data Center
   - Credentials: admin/admin, admin/cisco
   - Remote Access: Enabled via Telnet (port 23)
   - Internet Facing: 3 devices accessible from public internet

5. Unencrypted Customer Database Backup
   - Location: \\\\fileserver\\backups\\customer_data_2026.sql
   - Size: 2.3 TB containing 4.5M customer records
   - Encryption: None
   - Access Control: Domain Users (Full Read Access)

========================================
HIGH FINDINGS (12)
========================================
- Outdated SSL/TLS certificates (8 systems)
- Missing security patches on Windows Servers (45 servers)
- Open SMB ports to internet (6 servers)
- Weak password policy on AD domain
"""

SAMPLE_MEDIUM_RISK = """
SECURITY AUDIT FINDINGS - Q1 2026
Auditor: TM InfoSec Team
Audit Period: Jan 15 - Feb 8, 2026

========================================
MEDIUM RISK FINDINGS
========================================

1. Insufficient Logging and Monitoring
   - Affected Systems: Web applications, API gateways
   - Issue: Authentication failures and security events not logged
   - Impact: Cannot detect ongoing attacks or investigate incidents
   - Compliance: Non-compliant with ISO 27001 requirement A.12.4.1

2. Lack of Multi-Factor Authentication (MFA)
   - Scope: 78% of privileged accounts do not use MFA
   - Affected: VPN access, admin portals, database access
   - Risk: Password compromise leads to full system access
   - Users Affected: 234 employees with admin privileges

3. Outdated Third-Party Libraries in Web Applications
   - Applications: Customer Portal, Employee Self-Service
   - Libraries: jQuery 1.9.1 (EOL), Bootstrap 3.3.7 (unsupported)
   - Known Vulnerabilities: 23 medium severity CVEs
   - Remediation: Update to supported versions

4. Incomplete Asset Inventory
   - Missing Documentation: 40% of network devices not in CMDB
   - Shadow IT: 15 unknown cloud services discovered
   - Impact: Cannot assess security posture accurately
   - Recommendation: Implement automated asset discovery

5. Inadequate Backup Testing
   - Last Restore Test: 8 months ago
   - Backup Coverage: 65% of critical systems
   - RTO/RPO: Not defined for 12 critical applications
   - Recommendation: Quarterly restore testing and disaster recovery drills

6. Open WiFi Network for Guests
   - SSID: TM-Guest-WiFi
   - Security: No authentication required
   - Network Segmentation: Same VLAN as corporate network
   - Risk: Lateral movement to internal systems
"""

SAMPLE_LOW_RISK = """
VULNERABILITY ASSESSMENT - Minor Findings
Assessment Date: February 2026
Team: Security Operations

========================================
LOW RISK / INFORMATIONAL FINDINGS
========================================

1. Verbose Error Messages
   - Location: https://portal.tm.com.my/api/
   - Issue: Stack traces exposed in error responses
   - Impact: Reveals technology stack and file paths
   - Severity: Low (information disclosure)

2. Missing Security Headers
   - Affected Sites: 5 internal web applications
   - Headers Missing: X-Frame-Options, X-Content-Type-Options
   - Risk: Clickjacking and MIME-sniffing attacks
   - Fix: Add security headers to web server config

3. Self-Signed SSL Certificates (Internal Use)
   - Systems: 8 internal development servers
   - Impact: Certificate warnings for users
   - Risk: Trains users to ignore security warnings
   - Recommendation: Use internal CA for dev environments

4. Outdated Software (Non-Critical)
   - Applications: Adobe Reader, 7-Zip on workstations
   - Versions: 1-2 releases behind current
   - Vulnerabilities: No known active exploits
   - Action: Schedule updates during next maintenance window

5. Inactive User Accounts
   - Count: 67 accounts not used in 90+ days
   - Type: Former employees, contractors
   - Access Level: Standard user (no elevated privileges)
   - Recommendation: Automated account deactivation policy
"""


def call_ai_api(findings_text):
    """
    Call the Anthropic API to analyze security findings.
    Falls back to demo mode if API key is not configured.
    """
    
    # AI prompt for SecureFind AI
    prompt = f"""You are SecureFind AI, an expert security analyst assistant for Telekom Malaysia.

Analyze the following security findings and provide a structured response with these exact sections:

1. EXECUTIVE SUMMARY
   - Provide a 2-3 sentence overview of the overall security posture
   - Highlight the most critical risk level found

2. WHAT THIS MEANS
   - Explain in non-technical language what these findings mean for TM
   - Focus on business impact, not technical details
   - Keep it concise (3-4 sentences)

3. KEY FINDINGS (SIMPLIFIED)
   - List the top 3-5 most important findings
   - Use simple language that executives can understand
   - Include the risk level for each

4. WHAT SHOULD BE FIXED FIRST
   - Prioritize the top 3 items that need immediate attention
   - Explain why each is urgent
   - Use a numbered list

5. RECOMMENDED NEXT ACTIONS
   - Provide 3-5 concrete action items for the security team
   - Include both immediate and longer-term actions
   - Be specific and actionable

Here are the security findings to analyze:

{findings_text}

Format your response with clear section headers matching the 5 sections above."""

    if USE_REAL_AI:
        try:
            # Call real Anthropic API
            message = anthropic_client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=4000,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return message.content[0].text
        except Exception as e:
            st.error(f"⚠️ AI API Error: {str(e)}")
            return generate_demo_response(findings_text)
    else:
        # Demo mode with simulated responses
        return generate_demo_response(findings_text)


def generate_demo_response(findings_text):
    """Generate simulated response for demo purposes"""
    if "CRITICAL" in findings_text.upper() or "CVE" in findings_text:
        return generate_high_risk_response(findings_text)
    elif "MEDIUM" in findings_text.upper():
        return generate_medium_risk_response(findings_text)
    else:
        return generate_low_risk_response(findings_text)


def generate_high_risk_response(findings):
    """Generate response for high-risk findings"""
    return """
**EXECUTIVE SUMMARY**

Critical security vulnerabilities have been identified across TM's production infrastructure, with 5 critical-severity issues requiring immediate attention. The most severe risks include actively exploited vulnerabilities, exposed credentials, and unencrypted customer data. These findings represent an immediate and significant threat to TM's operations, customer data, and regulatory compliance.

**WHAT THIS MEANS**

TM's network is currently vulnerable to active cyberattacks. The combination of unpatched critical vulnerabilities (like Log4j), exposed AWS credentials, and default passwords means attackers could gain full access to customer data, billing systems, and cloud infrastructure. The unencrypted database backup containing 4.5 million customer records creates serious data breach and regulatory compliance risks. Immediate action is required to prevent potential data theft, service disruption, and significant financial/reputational damage.

**KEY FINDINGS (SIMPLIFIED)**

1. **Actively Exploited Log4j Vulnerability (Critical)** - The billing system has a known vulnerability that hackers are currently using worldwide. Attackers could take complete control of this system.

2. **Exposed Cloud Credentials (Critical)** - TM's AWS access keys have been publicly visible on GitHub for 47 days, giving potential attackers full access to cloud servers and customer data storage.

3. **SQL Injection in Customer Portal (Critical)** - The customer login page can be exploited to steal the entire database, including customer credentials and personal information.

4. **Unencrypted Customer Database (Critical)** - 4.5 million customer records are stored without encryption and accessible to all employees, violating data protection regulations.

5. **Default Admin Passwords on Network Equipment (Critical)** - 12 network devices use factory default passwords (admin/admin), with 3 accessible from the internet.

**WHAT SHOULD BE FIXED FIRST**

1. **Patch Log4j Vulnerability Immediately** - This is being actively exploited globally. The billing-api.internal.tm.net server must be patched or taken offline within 24 hours to prevent compromise.

2. **Rotate All AWS Credentials and Audit Access** - The exposed AWS keys must be deactivated immediately. Conduct a full audit of all AWS resources to identify any unauthorized access or changes made in the past 47 days. Remove the GitHub repository or make it private.

3. **Fix SQL Injection and Isolate Customer Portal** - Take the customer portal offline temporarily, patch the SQL injection vulnerability, and conduct penetration testing before bringing it back online. This prevents immediate data theft.

**RECOMMENDED NEXT ACTIONS**

1. **Declare Security Incident** - Activate TM's incident response team and escalate to executive leadership. Consider this an active security emergency requiring 24/7 response until critical issues are resolved.

2. **Emergency Patching Sprint** - Form a dedicated team to patch all critical vulnerabilities within 72 hours. Prioritize internet-facing systems and those with public exploits available.

3. **Change All Default Credentials** - Implement strong, unique passwords on all network devices. Disable Telnet access and enforce SSH with key-based authentication. Remove internet access to management interfaces.

4. **Encrypt Customer Database Immediately** - Implement transparent data encryption (TDE) on the customer database and restrict backup file access to only authorized backup administrators.

5. **Implement Continuous Security Monitoring** - Deploy intrusion detection systems (IDS) and security information and event management (SIEM) to detect ongoing attacks or compromises that may have already occurred.
"""


def generate_medium_risk_response(findings):
    """Generate response for medium-risk findings"""
    return """
**EXECUTIVE SUMMARY**

The security audit has identified several medium-risk gaps in TM's security controls and operational practices. While not immediately exploitable like critical vulnerabilities, these issues create significant security weaknesses that could be exploited by determined attackers. Key concerns include lack of multi-factor authentication for privileged accounts, insufficient logging, and incomplete asset management.

**WHAT THIS MEANS**

TM has solid security foundations but several important protective layers are missing. Without multi-factor authentication, a single compromised password could give attackers full admin access. The lack of comprehensive logging means we might not detect ongoing attacks until significant damage occurs. The incomplete asset inventory creates blind spots where unauthorized systems or security issues could go unnoticed. These issues should be addressed systematically over the next 1-3 months to strengthen TM's security posture.

**KEY FINDINGS (SIMPLIFIED)**

1. **No Multi-Factor Authentication for Admins (Medium)** - 234 privileged accounts rely only on passwords. If these passwords are stolen or guessed, attackers gain full system control with no additional verification.

2. **Insufficient Security Logging (Medium)** - Failed login attempts and security events aren't being recorded, making it impossible to detect attackers trying to break in or investigate past incidents.

3. **Outdated Software Libraries (Medium)** - Customer-facing web applications use old, unsupported software components with 23 known security vulnerabilities that could be exploited.

4. **Weak Backup and Recovery Process (Medium)** - Backups haven't been tested in 8 months, and recovery procedures aren't documented for critical systems. In a ransomware attack, TM may not be able to restore operations.

5. **Guest WiFi on Corporate Network (Medium)** - Visitors using guest WiFi are on the same network as TM employees, allowing potential access to internal systems.

**WHAT SHOULD BE FIXED FIRST**

1. **Implement MFA for All Privileged Accounts** - Roll out multi-factor authentication for VPN, admin portals, and database access within 30 days. This prevents most password-based attacks and dramatically improves security with minimal disruption.

2. **Deploy Centralized Security Logging** - Implement a SIEM solution to collect and monitor security events across all critical systems. This enables threat detection and is required for ISO 27001 compliance.

3. **Segment Guest WiFi Network** - Create a separate isolated network for guest WiFi with no access to internal TM systems. This is a relatively quick infrastructure change with immediate security benefit.

**RECOMMENDED NEXT ACTIONS**

1. **MFA Rollout Project** - Select an MFA solution (Microsoft Authenticator, Duo, or similar), pilot with IT team, then roll out to all privileged users over 4-6 weeks. Make MFA mandatory for admin access.

2. **Update Asset Management System** - Conduct a comprehensive network discovery scan to identify all devices and services. Implement automated asset inventory tools and integrate with CMDB. This creates visibility needed for effective security management.

3. **Library and Patch Management Program** - Establish a process to track third-party components in applications. Update jQuery, Bootstrap, and other libraries to current supported versions. Create a quarterly review cycle.

4. **Backup Testing Schedule** - Document RTO/RPO requirements for all critical applications. Schedule quarterly backup restore tests and annual disaster recovery drills. Expand backup coverage to 100% of critical systems.

5. **Security Awareness Training** - Use these findings to educate employees about security importance. Focus training on password security, MFA adoption, and recognizing phishing attempts.
"""


def generate_low_risk_response(findings):
    """Generate response for low-risk findings"""
    return """
**EXECUTIVE SUMMARY**

The vulnerability assessment identified several low-severity security issues and opportunities for improvement across TM's environment. These findings do not pose immediate risk but represent security hygiene issues that should be addressed as part of regular maintenance. None of the identified issues are actively exploitable or pose significant threat to operations or data security.

**WHAT THIS MEANS**

TM's security posture is relatively solid with no critical threats identified. The findings are primarily about best practices and hardening the environment against less sophisticated attacks. Addressing these issues will improve overall security hygiene, reduce the attack surface, and demonstrate security maturity. These can be scheduled during regular maintenance windows without urgency, though they should not be ignored indefinitely.

**KEY FINDINGS (SIMPLIFIED)**

1. **Verbose Error Messages (Low)** - API error responses reveal technical details about TM's systems, giving attackers information they could use to plan more sophisticated attacks.

2. **Missing Security Headers (Low)** - Five web applications don't have modern browser security protections enabled, making them slightly more vulnerable to certain types of web attacks.

3. **Self-Signed Certificates in Development (Low)** - Development servers use untrusted certificates causing security warnings, which could train employees to ignore legitimate security alerts.

4. **Slightly Outdated Desktop Software (Low)** - Some workstations are running software versions that are 1-2 releases behind current, with no known active exploits.

5. **Inactive User Accounts (Low)** - 67 accounts from former employees haven't been disabled, creating unnecessary potential access points though they have no elevated privileges.

**WHAT SHOULD BE FIXED FIRST**

1. **Implement Automated Account Deactivation** - Create a policy and automated process to disable accounts when employees leave TM. This is easy to implement and eliminates unnecessary account risk going forward.

2. **Add Security Headers to Web Applications** - Configure web servers to include X-Frame-Options, X-Content-Type-Options, and Content-Security-Policy headers. This is a simple configuration change with immediate benefit.

3. **Configure Custom Error Pages** - Replace detailed technical error messages with generic user-friendly error pages that don't reveal system information to potential attackers.

**RECOMMENDED NEXT ACTIONS**

1. **Schedule Low-Priority Updates** - Include the outdated desktop software (Adobe Reader, 7-Zip) in the next monthly patch cycle. No urgent action required but maintain regular update schedule.

2. **Implement Internal PKI for Development** - Set up an internal Certificate Authority to issue proper certificates for development and staging environments. This eliminates security warnings and improves security culture.

3. **Quarterly Account Review Process** - Establish a quarterly review where HR and IT jointly verify all active accounts against current employee list. Disable any orphaned accounts discovered.

4. **Web Application Security Hardening** - Create a checklist for new web applications including security headers, custom error pages, and secure configuration. Apply this checklist to existing applications during next update cycle.

5. **Document Security Baseline** - Use these findings to establish a security baseline for TM. Create standards for web application security, certificate management, and account lifecycle to prevent these issues in future projects.
"""


def parse_ai_response(response_text):
    """
    Parse the AI response into structured sections.
    """
    sections = {
        "executive_summary": "",
        "what_this_means": "",
        "key_findings": "",
        "fix_first": "",
        "next_actions": ""
    }
    
    # Split by section headers
    lines = response_text.strip().split('\n')
    current_section = None
    section_content = []
    
    for line in lines:
        line_upper = line.strip().upper()
        
        # Detect section headers
        if "EXECUTIVE SUMMARY" in line_upper:
            if current_section and section_content:
                sections[current_section] = '\n'.join(section_content).strip()
            current_section = "executive_summary"
            section_content = []
        elif "WHAT THIS MEANS" in line_upper:
            if current_section and section_content:
                sections[current_section] = '\n'.join(section_content).strip()
            current_section = "what_this_means"
            section_content = []
        elif "KEY FINDINGS" in line_upper:
            if current_section and section_content:
                sections[current_section] = '\n'.join(section_content).strip()
            current_section = "key_findings"
            section_content = []
        elif "WHAT SHOULD BE FIXED FIRST" in line_upper or "FIX FIRST" in line_upper:
            if current_section and section_content:
                sections[current_section] = '\n'.join(section_content).strip()
            current_section = "fix_first"
            section_content = []
        elif "RECOMMENDED NEXT ACTIONS" in line_upper or "NEXT ACTIONS" in line_upper:
            if current_section and section_content:
                sections[current_section] = '\n'.join(section_content).strip()
            current_section = "next_actions"
            section_content = []
        else:
            # Add content to current section
            if current_section and line.strip():
                section_content.append(line)
    
    # Don't forget the last section
    if current_section and section_content:
        sections[current_section] = '\n'.join(section_content).strip()
    
    return sections


# Main app layout
def main():
    # Show mode indicator
    if USE_REAL_AI:
        st.success("🤖 Production Mode: Using Real AI Analysis")
    else:
        st.info("🎭 Demo Mode: Using Simulated AI Responses (Add ANTHROPIC_API_KEY to .env for real AI)")
    
    # Header
    st.title("🔒 SecureFind AI")
    st.subheader("AI Security Findings Explainer for TM (Internal Demo)")
    st.write(
        "Paste security scan results, vulnerability reports, or audit findings below. "
        "SecureFind AI will summarize the risk, explain what it means, and suggest what to fix first."
    )
    
    st.markdown("---")
    
    # Initialize session state
    if 'findings_text' not in st.session_state:
        st.session_state.findings_text = ""
    if 'analysis_complete' not in st.session_state:
        st.session_state.analysis_complete = False
    if 'ai_response' not in st.session_state:
        st.session_state.ai_response = None
    
    # INPUT SECTION
    st.markdown("### 📄 Security Findings Input")
    
    # Text area for findings
    findings_input = st.text_area(
        "Paste your security scan output, vulnerability report, or audit findings here...",
        value=st.session_state.findings_text,
        height=300,
        placeholder="Paste your security scan output, vulnerability report, or audit findings here...",
        key="findings_textarea"
    )
    
    # Sample buttons
    col1, col2, col3, col4 = st.columns([1, 1, 1, 2])
    
    with col1:
        if st.button("📊 Load Sample – High Risk", use_container_width=True):
            st.session_state.findings_text = SAMPLE_HIGH_RISK
            st.session_state.analysis_complete = False
            st.rerun()
    
    with col2:
        if st.button("⚠️ Load Sample – Medium Risk", use_container_width=True):
            st.session_state.findings_text = SAMPLE_MEDIUM_RISK
            st.session_state.analysis_complete = False
            st.rerun()
    
    with col3:
        if st.button("ℹ️ Load Sample – Low Risk", use_container_width=True):
            st.session_state.findings_text = SAMPLE_LOW_RISK
            st.session_state.analysis_complete = False
            st.rerun()
    
    # Main action button
    st.markdown("")  # Spacing
    
    if st.button("🔍 Explain Security Findings", type="primary", use_container_width=True):
        if findings_input.strip():
            # Show loading spinner
            with st.spinner("🤖 Analyzing security findings..."):
                # Call AI API
                ai_response = call_ai_api(findings_input)
                st.session_state.ai_response = ai_response
                st.session_state.analysis_complete = True
        else:
            st.warning("⚠️ Please enter or load security findings first.")
    
    # OUTPUT SECTION
    if st.session_state.analysis_complete and st.session_state.ai_response:
        st.markdown("---")
        st.markdown("## 📊 AI Explanation Results")
        
        # Parse the AI response
        sections = parse_ai_response(st.session_state.ai_response)
        
        # Display each section
        st.markdown("### 🎯 Executive Summary")
        st.markdown(sections["executive_summary"])
        
        st.markdown("")
        st.markdown("### 💡 What This Means")
        st.markdown(sections["what_this_means"])
        
        st.markdown("")
        st.markdown("### 🔍 Key Findings (Simplified)")
        st.markdown(sections["key_findings"])
        
        st.markdown("")
        st.markdown("### ⚡ What Should Be Fixed First")
        st.markdown(sections["fix_first"])
        
        st.markdown("")
        st.markdown("### ✅ Recommended Next Actions")
        st.markdown(sections["next_actions"])
    
    # Footer
    st.markdown("---")
    st.caption("⚠️ Internal Prototype – For Demonstration Only")


if __name__ == "__main__":
    main()
