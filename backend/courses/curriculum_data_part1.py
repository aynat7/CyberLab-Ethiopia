"""
CyberLab Ethiopia — Complete Cybersecurity Curriculum Data (Part 1)
Courses:
1. Cybersecurity Fundamentals (Beginner)
2. Networking Fundamentals (Beginner)
"""

COURSE_1_DATA = {
    'slug': 'cybersecurity-fundamentals',
    'title': 'Cybersecurity Fundamentals',
    'category_slug': 'security-foundations',
    'difficulty': 'beginner',
    'duration_hours': 8.0,
    'short_desc': 'Essential principles of information security, threat modeling, security governance, and the CIA Triad for aspiring cyber defenders.',
    'description': (
        'Cybersecurity Fundamentals provides students with an authoritative grounding in digital defense. '
        'Learners examine core principles of the CIA triad, threat actor motivations, common attack vectors, '
        'authentication systems, cryptography essentials, and risk management frameworks that safeguard modern information systems.'
    ),
    'modules': [
        {
            'title': 'Module 1: Information Security Core Principles',
            'description': 'Foundational concepts, cyberspace definitions, the CIA Triad, and the AAA security model.',
            'sort_order': 1,
            'lessons': [
                {
                    'title': 'Introduction to Information Security & Cyberspace',
                    'short_desc': 'Understand the modern threat landscape, digital attack surfaces, and cyber defense doctrines.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Define cyberspace, information security, and modern digital attack surfaces.\n"
                        "Understand the critical distinction between vulnerability, threat, and risk.\n"
                        "Examine the core security responsibilities in national and institutional defense."
                    ),
                    'section_intro': (
                        "<p>In an interconnected digital economy, information security is no longer an isolated technical consideration—it is the bedrock of national sovereignty, institutional trust, and economic stability. As Ethiopian universities, financial institutions, and telecommunication networks expand their digital footprint, the necessity for robust cybersecurity engineering becomes critical.</p>"
                        "<p>This lesson introduces the foundational lexicon of cybersecurity, defines cyberspace as an operational domain, and dissects the lifecycle of digital threats confronting modern systems.</p>"
                    ),
                    'section_explanation': (
                        "<h4>The Cyber Security Tripartite: Threat, Vulnerability, and Risk</h4>"
                        "<p>To reason effectively about defense, engineers must distinguish three interconnected concepts:</p>"
                        "<ul>"
                        "  <li><strong>Vulnerability:</strong> A flaw, weakness, or design misconfiguration in software, hardware, or operational procedures (e.g., unpatched software, missing authorization checks).</li>"
                        "  <li><strong>Threat:</strong> Any potential circumstance or adversary capability that could exploit a vulnerability to cause harm (e.g., ransomware gangs, advanced persistent threats, malicious insiders).</li>"
                        "  <li><strong>Risk:</strong> The likelihood of a threat exploiting a vulnerability multiplied by the resulting operational, financial, or human impact: <code>Risk = Likelihood &times; Impact</code>.</li>"
                        "</ul>"
                        "<h4>Attack Surface Analysis</h4>"
                        "<p>An attack surface comprises the sum total of all accessible points where an unauthorized entity can input data, extract sensitive records, or execute arbitrary commands. These include exposed network ports, public APIs, web applications, remote access services (SSH, RDP), and the human workforce itself via social engineering vectors.</p>"
                        "<table class='table-cyber my-3'>"
                        "  <thead><tr><th>Attack Surface Type</th><th>Examples</th><th>Primary Defense Control</th></tr></thead>"
                        "  <tbody>"
                        "    <tr><td>Network Surface</td><td>Open TCP/UDP ports, unencrypted protocols</td><td>Perimeter firewalls, Zero Trust Network Access</td></tr>"
                        "    <tr><td>Software Surface</td><td>Unvalidated inputs, buffer overflows</td><td>Secure coding standards, input validation, SAST</td></tr>"
                        "    <tr><td>Human Surface</td><td>Spear-phishing, credential stuffing</td><td>Security awareness training, Multi-Factor Authentication</td></tr>"
                        "  </tbody>"
                        "</table>"
                    ),
                    'section_examples': (
                        "<h4>Risk Calculation Model in Python</h4>"
                        "<pre><code class='language-python'># Risk Assessment Matrix: Likelihood (1-5) x Impact (1-5)\ndef calculate_cvss_base_risk(likelihood: int, impact: int) -> str:\n    score = likelihood * impact\n    if score >= 16:\n        return f'CRITICAL ({score}/25) - Immediate Patch Required'\n    elif score >= 10:\n        return f'HIGH ({score}/25) - Remediate within 48h'\n    elif score >= 5:\n        return f'MEDIUM ({score}/25) - Schedule for next release'\n    return f'LOW ({score}/25) - Monitor'\n\n# Example: Unauthenticated Remote Code Execution in Public Portal\nprint(calculate_cvss_base_risk(likelihood=4, impact=5)) # CRITICAL (20/25)</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Assessing Exposed System Ports with Netstat & SS</h4>"
                        "<p>On any Linux server, an administrator must identify what listening daemons form the host attack surface:</p>"
                        "<pre><code class='language-bash'># Display all listening TCP and UDP sockets with process names\n$ ss -tulnp\n\n# Output:\n# Netid State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process\n# tcp   LISTEN 0      128    0.0.0.0:22          0.0.0.0:*         users:((\"sshd\",pid=842,fd=3))\n# tcp   LISTEN 0      511    127.0.0.1:3306      0.0.0.0:*         users:((\"mysqld\",pid=980,fd=21))</code></pre>"
                        "<p>Notice that MySQL is bound strictly to loopback (<code>127.0.0.1</code>), shielding it from the public network, whereas SSH (<code>0.0.0.0:22</code>) is accessible across all interfaces.</p>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Security through Obscurity:</strong> Believing that running a service on an unusual port (e.g., SSH on port 2222) stops attackers. Port scanners probe all 65,535 ports in seconds.</li>"
                        "  <li><strong>Confusing Compliance with Security:</strong> Meeting a checklist requirement does not guarantee resilience against active zero-day attacks.</li>"
                        "  <li><strong>Ignoring Legacy Assets:</strong> Forgetting old test servers, forgotten subdomains, or unmaintained API versions that remain exposed online.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Maintain a real-time, automated asset inventory across hardware, virtual servers, and software dependencies.</li>"
                        "  <li>Adopt the Principle of Least Privilege (PoLP) across all operational roles and service accounts.</li>"
                        "  <li>Enforce Defense-in-Depth: layered defensive mechanisms ensuring the failure of one boundary does not lead to total compromise.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>Cybersecurity is an ongoing engineering discipline aimed at mitigating risk to an acceptable threshold. The core relationship—where threats exploit vulnerabilities to generate risk—governs all defense architectures. Reducing the attack surface through minimal service exposure and rigorous privilege control is the first line of defense.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>NIST Special Publication 800-30: Guide for Conducting Risk Assessments</li>"
                        "  <li>ISO/IEC 27001: Information Security Management Systems Standard</li>"
                        "  <li>CISA Known Exploited Vulnerabilities (KEV) Catalog</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'password-lab',
                },
                {
                    'title': 'The CIA Triad: Confidentiality, Integrity, and Availability',
                    'short_desc': 'Deep-dive into the foundational triad that governs all defensive security architectures and controls.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Differentiate the three fundamental security objectives: Confidentiality, Integrity, and Availability.\n"
                        "Identify security controls that reinforce each pillar.\n"
                        "Analyze real-world security incidents and attribute which CIA pillar was compromised."
                    ),
                    'section_intro': (
                        "<p>The CIA Triad is the timeless conceptual framework upon which all information security policies, cryptographic primitives, and access control architectures are constructed. Every security incident, from an unauthorized database leak to a ransomware outage, represents a catastrophic failure of one or more CIA objectives.</p>"
                    ),
                    'section_explanation': (
                        "<h4>1. Confidentiality</h4>"
                        "<p>Confidentiality guarantees that information is inaccessible to unauthorized individuals, entities, or automated processes. Controls include end-to-end encryption (AES-256, RSA), Role-Based Access Control (RBAC), and multi-factor authentication.</p>"
                        "<h4>2. Integrity</h4>"
                        "<p>Integrity guarantees the accuracy, completeness, and authentic origin of data, ensuring it has not been modified, deleted, or forged in transit or storage. Cryptographic hash functions (SHA-256, SHA-3) and digital signatures provide mathematical non-repudiation and tamper detection.</p>"
                        "<h4>3. Availability</h4>"
                        "<p>Availability ensures authorized users have timely and dependable access to information systems and critical assets whenever required. Redundancy, load balancing, automated failover, and DDoS mitigation protect availability.</p>"
                        "<table class='table-cyber my-3'>"
                        "  <thead><tr><th>Pillar</th><th>Threat Examples</th><th>Primary Countermeasures</th></tr></thead>"
                        "  <tbody>"
                        "    <tr><td>Confidentiality</td><td>Data breach, eavesdropping, shoulder surfing</td><td>AES Encryption, TLS, Least Privilege access</td></tr>"
                        "    <tr><td>Integrity</td><td>SQL Injection update, man-in-the-middle tampering</td><td>Cryptographic HMAC, Digital Signatures, Write-once logs</td></tr>"
                        "    <tr><td>Availability</td><td>DDoS floods, ransomware encryption, hardware failure</td><td>Clustering, geo-redundant backups, rate limiting</td></tr>"
                        "  </tbody>"
                        "</table>"
                    ),
                    'section_examples': (
                        "<h4>Verifying Data Integrity with SHA-256 in Python</h4>"
                        "<pre><code class='language-python'>import hashlib\n\ndef verify_file_integrity(original_data: bytes, expected_hash: str) -> bool:\n    calculated_hash = hashlib.sha256(original_data).hexdigest()\n    return calculated_hash.lower() == expected_hash.lower()\n\n# Example: Financial transaction verification\ntransaction = b'TRANSFER:5000:ETB:ACC_100293->ACC_499201'\ntransaction_hash = hashlib.sha256(transaction).hexdigest()\n\n# Verification test:\nprint(f'Valid Transaction: {verify_file_integrity(transaction, transaction_hash)}')\n# Output: Valid Transaction: True</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Command-Line Integrity Check with sha256sum</h4>"
                        "<pre><code class='language-bash'># Generate SHA-256 checksum of system binary\n$ sha256sum /bin/bash\n# 70624a66a1a7f05b0024f2b3437c35be26e10398d57d425dd94fb776cf159676  /bin/bash\n\n# Verify against expected vendor hash\n$ echo \"70624a66a1a7f05b0024f2b3437c35be26e10398d57d425dd94fb776cf159676  /bin/bash\" | sha256sum --check\n# /bin/bash: OK</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Using Weak Hashes:</strong> Continuing to rely on MD5 or SHA-1 for integrity verification. Both suffer from practical cryptographic collision attacks.</li>"
                        "  <li><strong>Overlooking Availability:</strong> Focusing exclusively on encryption and firewalls while neglecting automated disaster recovery backups.</li>"
                        "  <li><strong>Confusing Encoding with Encryption:</strong> Base64 is an encoding format for binary-to-text transport, not an encryption cipher. It offers zero confidentiality.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Adopt SHA-256 or SHA-512 with HMAC for all message authenticity and data integrity checks.</li>"
                        "  <li>Enforce encryption at rest (using AES-GCM) and encryption in transit (TLS 1.3).</li>"
                        "  <li>Implement the 3-2-1 backup rule for Availability: 3 copies, 2 different media types, 1 stored off-site.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>The CIA triad serves as the reference benchmark for evaluating security controls. Any defensive strategy must balance confidentiality, integrity, and availability without creating operational bottlenecks that prevent legitimate users from performing their duties.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>FIPS PUB 199: Standards for Security Categorization of Federal Information Systems</li>"
                        "  <li>RFC 4949: Internet Security Glossary, Version 2</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'password-lab',
                },
                {
                    'title': 'Authentication, Authorization, and Accounting (AAA)',
                    'short_desc': 'Explore user identity verification, permission boundaries, and audit logging frameworks.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Distinguish the distinct stages of Identification, Authentication, Authorization, and Accounting.\n"
                        "Explain the three fundamental factors of authentication.\n"
                        "Implement audit logging strategies that meet compliance requirements."
                    ),
                    'section_intro': (
                        "<p>Controlling who can access an information system and restricting what actions they can perform once inside is the primary objective of Access Control. The AAA security architecture provides the operational model for establishing identity, enforcing permissions, and monitoring user behavior.</p>"
                    ),
                    'section_explanation': (
                        "<h4>Deconstructing the AAA Framework</h4>"
                        "<ul>"
                        "  <li><strong>Authentication:</strong> Verifying the claimed identity using one or more proof factors.</li>"
                        "  <li><strong>Authorization:</strong> Granting or denying access to specific resources (files, APIs, databases) based on user roles and permissions.</li>"
                        "  <li><strong>Accounting (Auditing):</strong> Tracking and recording who accessed what, when, from which IP address, and what changes occurred.</li>"
                        "</ul>"
                        "<h4>The Three Factors of Authentication</h4>"
                        "<ol>"
                        "  <li><strong>Something You Know:</strong> Passwords, PINs, secret passphrases (vulnerable to credential stuffing and phishing).</li>"
                        "  <li><strong>Something You Have:</strong> Hardware tokens (YubiKey), smartphone authenticator apps (TOTP), smart cards.</li>"
                        "  <li><strong>Something You Are:</strong> Biometrics (fingerprints, facial geometry, retina scans).</li>"
                        "</ol>"
                    ),
                    'section_examples': (
                        "<h4>Role-Based Authorization Decorator in Django</h4>"
                        "<pre><code class='language-python'>from functools import wraps\nfrom django.core.exceptions import PermissionDenied\n\ndef require_role(allowed_roles):\n    def decorator(view_func):\n        @wraps(view_func)\n        def _wrapped_view(request, *args, **kwargs):\n            if not request.user.is_authenticated:\n                raise PermissionDenied('Authentication required.')\n            if request.user.role not in allowed_roles:\n                raise PermissionDenied('Insufficient administrative privileges.')\n            return view_func(request, *args, **kwargs)\n        return _wrapped_view\n    return decorator\n\n# Protecting a sensitive SOC configuration view\n@require_role(['admin', 'soc_lead'])\ndef manage_security_firewall(request):\n    return render(request, 'soc/firewall.html')</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Inspecting Linux Authentication Audit Logs</h4>"
                        "<pre><code class='language-bash'># Monitor live SSH authentication events on Debian/Ubuntu\n$ sudo tail -f /var/log/auth.log | grep -E \"Failed|Accepted\"\n\n# Example output revealing brute-force attempts:\n# May 12 14:02:11 soc-srv sshd[1092]: Failed password for invalid user admin from 196.188.12.4 port 54102 ssh2\n# May 12 14:02:15 soc-srv sshd[1094]: Failed password for root from 196.188.12.4 port 54106 ssh2\n# May 12 14:05:01 soc-srv sshd[1120]: Accepted publickey for abebe from 10.0.4.12 port 48210 ssh2</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Single-Factor Reliance:</strong> Protecting administrative portals with username and password alone.</li>"
                        "  <li><strong>Missing Authorization Checks:</strong> Verifying login status (Authentication) but failing to verify whether user A is allowed to view user B's records (Authorization/IDOR).</li>"
                        "  <li><strong>Tamperable Logs:</strong> Storing audit records locally on the monitored machine where an attacker who gains root privileges can delete the evidence.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Enforce Multi-Factor Authentication (MFA) across all employee accounts and student portals.</li>"
                        "  <li>Ship logs immediately to an isolated, append-only centralized SIEM (Security Information and Event Management) server.</li>"
                        "  <li>Apply Role-Based Access Control (RBAC) or Attribute-Based Access Control (ABAC) principles.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>Access control requires identity verification (Authentication), boundary enforcement (Authorization), and non-repudiable audit recording (Accounting). All three must operate continuously to maintain defensible security.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>NIST SP 800-63B: Digital Identity Guidelines — Authentication and Lifecycle Management</li>"
                        "  <li>OWASP Authentication Cheat Sheet</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'auth-security-lab',
                }
            ]
        },
        {
            'title': 'Module 2: Threat Actors, Motives & Malware Analysis',
            'description': 'Taxonomy of modern cyber adversaries, social engineering attacks, and malware mechanics.',
            'sort_order': 2,
            'lessons': [
                {
                    'title': 'Taxonomy of Cyber Adversaries',
                    'short_desc': 'Analyze motivations and capabilities of Script Kiddies, Cybercriminals, Hacktivists, and APTs.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Classify adversaries by funding, sophistication, motivation, and persistence.\n"
                        "Understand the tactics of Advanced Persistent Threats (APTs).\n"
                        "Map threat intelligence data to the MITRE ATT&CK framework."
                    ),
                    'section_intro': (
                        "<p>Defending an enterprise requires understanding who the adversary is, what resources they command, and what objective drives their campaign. A defense built only for automated scrapers will instantly collapse against a patient, state-sponsored cyber espionage team.</p>"
                    ),
                    'section_explanation': (
                        "<h4>Adversary Classification Hierarchy</h4>"
                        "<table class='table-cyber my-3'>"
                        "  <thead><tr><th>Adversary Tier</th><th>Motivation</th><th>Capabilities & Tools</th><th>Operational Duration</th></tr></thead>"
                        "  <tbody>"
                        "    <tr><td>Script Kiddies</td><td>Notoriety, bragging rights</td><td>Public exploit scripts, automated port scanners</td><td>Minutes to hours</td></tr>"
                        "    <tr><td>Hacktivists</td><td>Political or ideological causes</td><td>Defacements, DDoS floods, document leaks</td><td>Days to weeks</td></tr>"
                        "    <tr><td>Cybercriminals</td><td>Direct financial profit</td><td>Ransomware-as-a-Service, Banking Trojans, Business Email Compromise</td><td>Weeks to months</td></tr>"
                        "    <tr><td>Advanced Persistent Threats (APTs)</td><td>National intelligence, geopolitical sabotage, intellectual property</td><td>Zero-day exploits, custom kernel rootkits, living-off-the-land techniques</td><td>Months to years</td></tr>"
                        "  </tbody>"
                        "</table>"
                        "<h4>The MITRE ATT&CK Framework</h4>"
                        "<p>MITRE ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge) organizes adversary behaviors into standardized tactical stages: Initial Access &rarr; Execution &rarr; Persistence &rarr; Privilege Escalation &rarr; Defense Evasion &rarr; Credential Access &rarr; Discovery &rarr; Lateral Movement &rarr; Collection &rarr; Command and Control &rarr; Exfiltration &rarr; Impact.</p>"
                    ),
                    'section_examples': (
                        "<h4>Parsing Threat Intelligence Feeds in Python</h4>"
                        "<pre><code class='language-python'>import json\n\n# Mock Threat Intelligence IOC (Indicator of Compromise) entry\nioc_entry = '''{\n  \"adversary\": \"APT29 / Cozy Bear\",\n  \"target_sectors\": [\"Government\", \"Higher Education\", \"Energy\"],\n  \"techniques\": [\"T1566.001 - Spearphishing Attachment\", \"T1059.001 - PowerShell Execution\"],\n  \"malicious_ips\": [\"198.51.100.45\", \"203.0.113.88\"]\n}'''\n\ndata = json.loads(ioc_entry)\nprint(f\"Alert: Block IPs associated with {data['adversary']}:\")\nfor ip in data['malicious_ips']:\n    print(f\"sudo iptables -A INPUT -s {ip} -j DROP\")</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Blocking Adversary IP Subnets with IPTables</h4>"
                        "<pre><code class='language-bash'># Block a malicious C2 (Command & Control) IP address instantly\n$ sudo iptables -I INPUT 1 -s 198.51.100.45 -j DROP\n\n# Verify rule is at top of chain\n$ sudo iptables -L INPUT -v -n --line-numbers\n# num   pkts bytes target prot opt in  out source         destination\n# 1        0     0 DROP   all  --  *   *   198.51.100.45  0.0.0.0/0</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Treating all attacks identically:</strong> Applying commodity antivirus solutions while assuming it protects against customized living-off-the-land APT techniques.</li>"
                        "  <li><strong>Ignoring Insider Threats:</strong> Overlooking disgruntled employees or contractors who already possess legitimate network access credentials.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Map defensive monitoring and logging rules directly to MITRE ATT&CK techniques.</li>"
                        "  <li>Participate in Threat Intelligence sharing platforms (e.g., MISP).</li>"
                        "  <li>Implement Endpoint Detection and Response (EDR) agents to detect behavioral anomalies rather than relying solely on file signature hashes.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>Threat modeling requires understanding the adversary's capability tier. Defenses must evolve from static signature matching to behavioral threat hunting across the MITRE ATT&CK lifecycle.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>MITRE ATT&CK Framework: attack.mitre.org</li>"
                        "  <li>CISA Alert AA22-110A: Joint Cybersecurity Advisory on Russian State-Sponsored Cyber Threats</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'password-lab',
                },
                {
                    'title': 'Social Engineering & Psychological Manipulation',
                    'short_desc': 'Examine phishing, spear-phishing, pretexting, watering hole attacks, and defensive human firewalls.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Identify the psychological triggers exploited by social engineers.\n"
                        "Differentiate spear-phishing, whaling, smishing, and vishing.\n"
                        "Formulate institutional awareness and anti-phishing technical controls."
                    ),
                    'section_intro': (
                        "<p>The human element remains the most commonly targeted entry point in enterprise cybersecurity. Attackers exploit psychological vulnerabilities—authority, urgency, fear, scarcity, and familiarity—to bypass multimillion-dollar hardware firewalls and encryption systems.</p>"
                    ),
                    'section_explanation': (
                        "<h4>Social Engineering Vectors</h4>"
                        "<ul>"
                        "  <li><strong>Phishing:</strong> Mass untargeted deceptive emails impersonating reputable institutions (e.g. banking portals, webmail services) to harvest credentials.</li>"
                        "  <li><strong>Spear-Phishing:</strong> Highly customized, well-researched attacks targeting specific individuals using personalized details gleaned from social media and academic directories.</li>"
                        "  <li><strong>Whaling:</strong> Spear-phishing specifically targeting high-profile C-level executives, university deans, or financial directors.</li>"
                        "  <li><strong>Pretexting:</strong> Inventing an elaborate fabricated scenario (e.g. pretending to be IT support conducting urgent maintenance) to manipulate targets into surrendering passwords.</li>"
                        "</ul>"
                        "<h4>Email Authentication Controls</h4>"
                        "<p>Technical defenses authenticate the legitimate sender domain of email messages:</p>"
                        "<ul>"
                        "  <li><strong>SPF (Sender Policy Framework):</strong> DNS TXT record specifying authorized outbound email servers.</li>"
                        "  <li><strong>DKIM (DomainKeys Identified Mail):</strong> Cryptographic digital signature attached to email headers.</li>"
                        "  <li><strong>DMARC (Domain-based Message Authentication):</strong> Policy specifying how receiving servers handle messages that fail SPF or DKIM.</li>"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<h4>Simulating Phishing Header Inspection in Python</h4>"
                        "<pre><code class='language-python'>import email\nfrom email import policy\n\ndef inspect_email_headers(raw_eml: str):\n    msg = email.message_from_string(raw_eml, policy=policy.default)\n    sender = msg['From']\n    return_path = msg['Return-Path']\n    reply_to = msg['Reply-To']\n    \n    print(f'From Header:        {sender}')\n    print(f'Return-Path Header: {return_path}')\n    print(f'Reply-To Header:    {reply_to}')\n    \n    if return_path and sender and return_path.split('@')[-1] not in sender:\n        print('WARNING: Mismatched sender domain! High probability of spoofing.')\n\nraw_sample = \"\"\"From: University Admin <admin@aau.edu.et>\nReturn-Path: <attacker@mail-spoofer-bot.ru>\nSubject: Urgent: Verify Password Immediately\n\"\"\"\ninspect_email_headers(raw_sample)</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Verifying DMARC & SPF Records with Dig</h4>"
                        "<pre><code class='language-bash'># Check SPF record for a domain\n$ dig TXT aau.edu.et +short\n# \"v=spf1 include:_spf.google.com ~all\"\n\n# Query DMARC enforcement policy\n$ dig TXT _dmarc.aau.edu.et +short\n# \"v=DMARC1; p=reject; rua=mailto:dmarc-reports@aau.edu.et\"</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Blaming Victims:</strong> Punishing employees who fall for phishing exercises rather than using incidents for constructive education.</li>"
                        "  <li><strong>Relying on Visual Inspection:</strong> Expecting users to notice microscopic look-alike domain typos (e.g., <code>exampIe.com</code> with capital 'i' instead of 'l').</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Implement FIDO2 / WebAuthn hardware security keys which are mathematically immune to real-time phishing proxy attacks (like Evilginx).</li>"
                        "  <li>Enforce strict DMARC rejection policies (<code>p=reject</code>) to prevent domain spoofing.</li>"
                        "  <li>Conduct periodic, benign phishing simulations across university departments.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>Technical controls like DMARC, SPF, and hardware MFA combined with ongoing human awareness training form the most effective layered defense against social engineering.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>NIST Special Publication 800-177: Trustworthy Email</li>"
                        "  <li>CISA Phishing Guidance & Anti-Spoofing Protocols</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'password-lab',
                },
                {
                    'title': 'Malware Analysis: Viruses, Worms, Trojans & Ransomware',
                    'short_desc': 'Understand malicious code behavior, propagation vectors, obfuscation, and sandboxed analysis.',
                    'duration_mins': 30,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Classify major categories of malware and their propagation mechanisms.\n"
                        "Analyze ransomware encryption workflows and command-and-control operations.\n"
                        "Understand static and dynamic malware analysis methodologies within isolated sandboxes."
                    ),
                    'section_intro': (
                        "<p>Malware (malicious software) represents executable code or script tailored by adversaries to compromise confidentiality, corrupt system integrity, or eliminate service availability. From automated self-replicating worms to modular extortion ransomware, malware remains a premier operational cyber hazard.</p>"
                    ),
                    'section_explanation': (
                        "<h4>Malware Archetypes</h4>"
                        "<ul>"
                        "  <li><strong>Virus:</strong> Code that attaches to a legitimate host executable and executes when the infected host program runs.</li>"
                        "  <li><strong>Worm:</strong> Autonomous malware that exploits network service vulnerabilities to self-replicate across hosts without human intervention (e.g. WannaCry, Conficker).</li>"
                        "  <li><strong>Trojan:</strong> Disguised software masquerading as useful utility software while maintaining hidden malicious functionality (e.g. RATs - Remote Access Trojans).</li>"
                        "  <li><strong>Ransomware:</strong> Malware that covertly encrypts critical database files and system drives using strong asymmetric/symmetric algorithms, demanding cryptocurrency for decryption keys.</li>"
                        "  <li><strong>Rootkit:</strong> Stealth malware operating at kernel or hypervisor privilege levels, actively subverting OS API calls to hide processes, files, and network sockets from antivirus inspection.</li>"
                        "</ul>"
                        "<h4>Static vs. Dynamic Analysis</h4>"
                        "<p>Security analysts investigate suspected malware binaries via two complementary techniques:</p>"
                        "<ul>"
                        "  <li><strong>Static Analysis:</strong> Examining the file without executing it (extracting ASCII strings, inspecting PE headers, calculating cryptographic hashes, disassembling machine instructions).</li>"
                        "  <li><strong>Dynamic Analysis:</strong> Executing the binary inside a strictly isolated sandbox (e.g. Cuckoo Sandbox) and recording API calls, registry modifications, process spawning, and network beacons.</li>"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<h4>Extracting Strings from Suspicious Binaries in Python</h4>"
                        "<pre><code class='language-python'>import re\n\ndef extract_suspicious_strings(file_bytes: bytes, min_len: int = 5):\n    # Extract ASCII sequences\n    ascii_strings = re.findall(b'[\\x20-\\x7E]{' + str(min_len).encode() + b',}', file_bytes)\n    suspicious_keywords = [b'http', b'cmd.exe', b'powershell', b'download', b'eval']\n    \n    findings = []\n    for s in ascii_strings:\n        for kw in suspicious_keywords:\n            if kw in s.lower():\n                findings.append(s.decode('latin-1'))\n    return list(set(findings))\n\n# Mock suspicious payload\nmock_binary = b'MZ\\x90\\x00\\x03powershell.exe -enc aWV4IChOZXctT2JqZWN0...http://c2.badsite.ru'\nprint(extract_suspicious_strings(mock_binary))</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Static File Inspection with strings and file commands</h4>"
                        "<pre><code class='language-bash'># Determine binary type\n$ file sample.bin\n# sample.bin: PE32+ executable (GUI) x86-64, for MS Windows\n\n# Extract human-readable IP addresses and URLs\n$ strings sample.bin | grep -E \"(http|https)://|[0-9]{1,3}\\.[0-9]{1,3}\\.[0-9]{1,3}\\.[0-9]{1,3}\"\n# http://198.51.100.12/update.ps1\n# 203.0.113.89</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Executing Malware on Production Hosts:</strong> Opening a suspicious attachment on an internal workstation to 'see what happens'. Always analyze inside non-networked air-gapped VMs.</li>"
                        "  <li><strong>Relying on File Extensions:</strong> Trusting a file ending in <code>.pdf</code> when the operating system hides double extensions like <code>invoice.pdf.exe</code>.</li>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Enforce software execution restrictions (AppLocker or Windows Defender Application Control) to block unauthorized binaries from executing in user directories (<code>%APPDATA%</code>, <code>/tmp</code>).</li>"
                        "  <li>Deploy air-gapped, immutable write-once backups to render ransomware extortion toothless.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>Malware operates through distinct stages: delivery, installation, C2 communication, and malicious objective execution. Understanding static and dynamic triage allows SOC analysts to respond before widespread infection takes hold.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>SANS Institute: Introduction to Malware Analysis</li>"
                        "  <li>CISA StopRansomware Resource Center</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'linux-security-lab',
                }
            ]
        },
        {
            'title': 'Module 3: Security Governance & Defensive Fundamentals',
            'description': 'Security governance, compliance frameworks, cryptography essentials, and password security.',
            'sort_order': 3,
            'lessons': [
                {
                    'title': 'Security Governance, Risk Management & Compliance',
                    'short_desc': 'Understand NIST CSF, ISO 27001, security policies, and incident response planning.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Explain the core components of the NIST Cybersecurity Framework (CSF).\n"
                        "Differentiate security policies, standards, guidelines, and procedures.\n"
                        "Formulate a structured Computer Security Incident Response Plan (CSIRP)."
                    ),
                    'section_intro': (
                        "<p>Enterprise security succeeds or fails on governance. Without executive leadership, clear operational policies, and incident response preparedness, technical tools operate without strategic direction.</p>"
                    ),
                    'section_explanation': (
                        "<h4>The NIST Cybersecurity Framework (CSF 2.0)</h4>"
                        "<p>NIST CSF structures enterprise cybersecurity around six primary functions:</p>"
                        "<ol>"
                        "  <li><strong>Govern:</strong> Establish and monitor the organization's cybersecurity risk management strategy and expectations.</li>"
                        "  <li><strong>Identify:</strong> Catalog physical and digital assets, supply chains, and regulatory compliance obligations.</li>"
                        "  <li><strong>Protect:</strong> Implement safeguards like IAM, encryption, awareness training, and perimeter access controls.</li>"
                        "  <li><strong>Detect:</strong> Monitor continuous anomalous activity via SIEM, EDR, and log auditing.</li>"
                        "  <li><strong>Respond:</strong> Take immediate action to contain, eradicate, and mitigate detected incidents.</li>"
                        "  <li><strong>Recover:</strong> Restore impaired assets, communicate with stakeholders, and implement lessons learned.</li>"
                        "</ol>"
                    ),
                    'section_examples': (
                        "<h4>Incident Triage Priority Matrix</h4>"
                        "<pre><code class='language-python'>def triage_incident(affected_users: int, contains_pii: bool, system_critical: bool) -> str:\n    if system_critical and contains_pii:\n        return 'SEV-1 (CRITICAL): Activate Executive Incident Command & CISO within 15 mins'\n    elif system_critical or (contains_pii and affected_users > 100):\n        return 'SEV-2 (HIGH): Convene CSIRT & isolate affected subnet within 1 hour'\n    return 'SEV-3 (MODERATE): Standard SOC ticket remediation within 24 hours'\n\nprint(triage_incident(affected_users=500, contains_pii=True, system_critical=True))</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Documenting Incident Containment Steps</h4>"
                        "<p>A standard CSIRP containment checklist for an infected host:</p>"
                        "<ol>"
                        "  <li>Isolate host from the network (physically unplug cable or quarantine via VLAN/EDR).</li>"
                        "  <li>Preserve volatile RAM image before rebooting (<code>dd</code> or FTK Imager).</li>"
                        "  <li>Revoke all active user sessions and Kerberos/JWT tokens.</li>"
                        "  <li>Identify compromised lateral credentials.</li>"
                        "</ol>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Shelfware Policies:</strong> Creating security policies for compliance audits that are never communicated or enforced among developers and staff.</li>"
                        "  <li><strong>Untested Backups:</strong> Discovering that disaster recovery backups are corrupt only after a catastrophic ransomware attack.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Conduct biannual tabletop incident response simulation exercises with technical and executive stakeholders.</li>"
                        "  <li>Align enterprise controls with recognized standards (NIST CSF, CIS Controls, ISO 27001).</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>Security governance aligns technical protections with business risk. The NIST CSF (Govern, Identify, Protect, Detect, Respond, Recover) provides a comprehensive framework for organizational cyber resilience.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>NIST Cybersecurity Framework 2.0 (CSF 2.0)</li>"
                        "  <li>CIS Critical Security Controls Version 8</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'password-lab',
                },
                {
                    'title': 'Cryptography Fundamentals: Symmetric, Asymmetric & Hashing',
                    'short_desc': 'Mathematical foundations of modern ciphers, key exchange, public key infrastructure (PKI), and digital certificates.',
                    'duration_mins': 30,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Compare symmetric vs. asymmetric encryption algorithms and performance trade-offs.\n"
                        "Understand Diffie-Hellman key exchange and Public Key Infrastructure (PKI).\n"
                        "Implement AES-GCM and SHA-256 cryptographic routines in software."
                    ),
                    'section_intro': (
                        "<p>Cryptography is the mathematical engine of digital privacy and integrity. It enables secure banking across untrusted networks, shields confidential communications from eavesdropping, and establishes non-repudiable identity verification online.</p>"
                    ),
                    'section_explanation': (
                        "<h4>1. Symmetric Encryption</h4>"
                        "<p>The sender and recipient share a single secret key used for both encryption and decryption. Very fast and computationally efficient for bulk data. Common standard: <strong>AES-256</strong> (Advanced Encryption Standard).</p>"
                        "<h4>2. Asymmetric Encryption (Public Key Cryptography)</h4>"
                        "<p>Uses mathematically bound key pairs: a <strong>Public Key</strong> (freely distributed, used to encrypt data or verify signatures) and a <strong>Private Key</strong> (kept secret, used to decrypt data or generate signatures). Standard algorithms: <strong>RSA-3072/4096</strong> and <strong>ECC (Elliptic Curve Cryptography / Ed25519)</strong>.</p>"
                        "<h4>3. Hybrid Cryptography (TLS Standard)</h4>"
                        "<p>Modern HTTPS uses asymmetric encryption (ECDHE) during the handshake to securely negotiate a shared session key, then switches to fast symmetric encryption (AES-GCM or ChaCha20) for the actual data transfer.</p>"
                    ),
                    'section_examples': (
                        "<h4>Symmetric Encryption with AES-GCM in Python</h4>"
                        "<pre><code class='language-python'>from cryptography.hazmat.primitives.ciphers.aead import AESGCM\nimport os\n\n# Generate a secure 256-bit symmetric key\nkey = AESGCM.generate_key(bit_length=256)\naesgcm = AESGCM(key)\n\n# 96-bit nonce (never reuse a nonce with the same key!)\nnonce = os.urandom(12)\nplaintext = b'Confidential Student Record: Grade=A+, GPA=3.95'\n\n# Authenticated Encryption\nciphertext = aesgcm.encrypt(nonce, plaintext, associated_data=None)\nprint(f'Encrypted ({len(ciphertext)} bytes): {ciphertext.hex()[:32]}...')\n\n# Decryption\ndecrypted = aesgcm.decrypt(nonce, ciphertext, associated_data=None)\nprint(f'Decrypted: {decrypted.decode()}')</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Generating RSA-4096 Keypair with OpenSSL</h4>"
                        "<pre><code class='language-bash'># Generate private key\n$ openssl genrsa -out private_key.pem 4096\n\n# Extract public key\n$ openssl rsa -in private_key.pem -pubout -out public_key.pem\n\n# Inspect key parameters\n$ openssl rsa -in private_key.pem -text -noout | head -n 5</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Rolling Your Own Cryptography:</strong> Writing custom encryption algorithms instead of using battle-tested, peer-reviewed libraries.</li>"
                        "  <li><strong>Nonce/IV Reuse in AES-GCM:</strong> Reusing a nonce with the same key completely destroys the authenticity guarantee and allows plaintext recovery.</li>"
                        "  <li><strong>Using Electronic Codebook (ECB) Mode:</strong> ECB mode encrypts identical plaintext blocks into identical ciphertext blocks, preserving visual patterns.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Always use authenticated encryption modes like AES-256-GCM or ChaCha20-Poly1305.</li>"
                        "  <li>Migrate to modern Elliptic Curve Cryptography (Ed25519, X25519) for faster performance and smaller key sizes.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>Symmetric ciphers provide high-speed bulk data encryption. Asymmetric ciphers solve the key distribution challenge. Hybrid encryption in TLS combines the strengths of both.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>NIST SP 800-175B: Guideline for Using Cryptographic Standards in the Federal Government</li>"
                        "  <li>RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'password-lab',
                },
                {
                    'title': 'Password Security & Multi-Factor Authentication',
                    'short_desc': 'Salted password hashing, PBKDF2/bcrypt/Argon2 algorithms, dictionary attacks, and MFA implementation.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Understand why passwords must never be stored in plain text or with raw hashes.\n"
                        "Explain cryptographic salting and key derivation functions (bcrypt, Argon2).\n"
                        "Implement Time-based One-Time Password (TOTP) multi-factor authentication."
                    ),
                    'section_intro': (
                        "<p>Credential theft via database breaches is the leading cause of unauthorized enterprise access. Storing user passwords securely requires specialized, computationally expensive key derivation algorithms deliberately designed to resist massive GPU cracking clusters.</p>"
                    ),
                    'section_explanation': (
                        "<h4>The Evolution of Password Storage</h4>"
                        "<ol>"
                        "  <li><strong>Plaintext:</strong> Catastrophic security failure. Anyone with read access to the database compromise every account.</li>"
                        "  <li><strong>Simple Hashes (MD5, SHA-1, SHA-256):</strong> Vulnerable to precomputed Rainbow Table lookup attacks where billions of hashes are reversed in milliseconds.</li>"
                        "  <li><strong>Salted Hashes:</strong> Appending a unique, random cryptographic string (salt) to every password before hashing. Defeats rainbow tables by ensuring identical passwords yield completely different hashes.</li>"
                        "  <li><strong>Adaptive Key Derivation (Bcrypt, PBKDF2, Argon2):</strong> Intentionally slow algorithms incorporating a tunable work factor (iteration count or memory cost) that dramatically decelerates offline GPU brute-force attacks.</li>"
                        "</ol>"
                    ),
                    'section_examples': (
                        "<h4>Safe Password Hashing in Python using Argon2 / Bcrypt</h4>"
                        "<pre><code class='language-python'>import bcrypt\n\n# Hash a user password during registration\npassword = b'MySuperSecur3P@ssw0rd!2026'\nsalt = bcrypt.gensalt(rounds=12) # 2^12 = 4096 iterations\nhashed = bcrypt.hashpw(password, salt)\nprint(f'Stored in Database: {hashed.decode()}')\n\n# Authenticate during login\nlogin_attempt = b'MySuperSecur3P@ssw0rd!2026'\nif bcrypt.checkpw(login_attempt, hashed):\n    print('Authentication Successful!')\nelse:\n    print('Invalid Credentials.')</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Analyzing Password Hash Formats</h4>"
                        "<p>A typical modular crypt format (Bcrypt):</p>"
                        "<pre><code class='language-text'>$2b$12$e8rP4m6vGqO1tB7x9X8Wq.Z1L7D0m4K8Y2W6X0T4E8R2Q6P0M4K8Y\n |   |  |--------------------|------------------------------|\nAlg Cost        Salt (22 chars)          Hash (31 chars)</code></pre>"
                        "<p>The algorithm (<code>$2b$</code>), computational cost (<code>12</code>), and salt are embedded directly in the stored hash string, allowing seamless verification without separate salt columns.</p>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Using Fast Hashes:</strong> Hashing passwords with SHA-256 or MD5. Modern GPUs can calculate over 100 billion SHA-256 hashes per second.</li>"
                        "  <li><strong>Static or Shared Salts:</strong> Using a single 'pepper' across the entire database instead of generating a unique cryptographic salt for every user record.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Use Argon2id (winner of the Password Hashing Competition) or Bcrypt with a work factor tuned to require ~250ms of CPU time per hash.</li>"
                        "  <li>Enforce minimum 12-character passphrases and screen against known compromised passwords (e.g. HaveIBeenPwned API).</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>Passwords must be salted with unique cryptographically random values and hashed using slow, memory-hard algorithms (Argon2id, Bcrypt). Adding multi-factor authentication ensures security even if a password is breached.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>OWASP Password Storage Cheat Sheet</li>"
                        "  <li>NIST SP 800-63B: Appendix A — Password Processing</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'password-lab',
                }
            ]
        }
    ]
}


COURSE_2_DATA = {
    'slug': 'networking-fundamentals',
    'title': 'Networking Fundamentals',
    'category_slug': 'network-security',
    'difficulty': 'beginner',
    'duration_hours': 10.0,
    'short_desc': 'Master network protocols, packet structure, IP addressing, TCP/UDP sockets, and network architecture from a defensive security perspective.',
    'description': (
        'Networking Fundamentals equips students with a comprehensive understanding of packet transmission across digital networks. '
        'Students explore the OSI and TCP/IP protocol stacks, IPv4 subnetting, transport layer connection handshakes, '
        'DNS and DHCP resolution flows, and command-line traffic diagnostics essential for security operations.'
    ),
    'modules': [
        {
            'title': 'Module 1: Network Architectures & Communication Models',
            'description': 'The OSI 7-layer model, TCP/IP stack, Ethernet framing, and IPv4 subnetting.',
            'sort_order': 1,
            'lessons': [
                {
                    'title': 'The OSI Model & TCP/IP Protocol Suite',
                    'short_desc': 'Explore encapsulation, protocol layering, and packet abstraction across the 7 OSI layers.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Compare the 7 layers of the OSI model with the 4-layer TCP/IP suite.\n"
                        "Understand protocol encapsulation and de-encapsulation.\n"
                        "Map standard network protocols (HTTP, TCP, IP, Ethernet) to their respective layers."
                    ),
                    'section_intro': (
                        "<p>All computer communications rely on standardized layered models. Understanding protocol encapsulation allows cybersecurity engineers to pinpoint exactly where an attack is taking place—whether at the physical cable layer, transport socket layer, or application layer.</p>"
                    ),
                    'section_explanation': (
                        "<h4>The 7 Layers of the OSI Model</h4>"
                        "<ol>"
                        "  <li><strong>Layer 7 - Application:</strong> End-user interfaces and network services (HTTP, HTTPS, SSH, DNS, SMTP).</li>"
                        "  <li><strong>Layer 6 - Presentation:</strong> Data representation, syntax negotiation, and encryption/compression (TLS, ASCII, JPEG).</li>"
                        "  <li><strong>Layer 5 - Session:</strong> Establishing, managing, and terminating persistent dialogue sessions (NetBIOS, RPC).</li>"
                        "  <li><strong>Layer 4 - Transport:</strong> End-to-end communication, segmentation, flow control, and port multiplexing (TCP, UDP).</li>"
                        "  <li><strong>Layer 3 - Network:</strong> Logical addressing, path determination, and routing across internetworks (IPv4, IPv6, ICMP).</li>"
                        "  <li><strong>Layer 2 - Data Link:</strong> Physical addressing (MAC), framing, and local hop-to-hop delivery (Ethernet 802.3, Wi-Fi 802.11).</li>"
                        "  <li><strong>Layer 1 - Physical:</strong> Transmission of raw bits over physical media (copper Cat6, fiber optics, radio waves).</li>"
                        "</ol>"
                        "<h4>Protocol Encapsulation Pipeline</h4>"
                        "<p>When data is transmitted, each layer prepends its own header to the Payload:</p>"
                        "<p><code>Application Data &rarr; [TCP Header | Data] (Segment) &rarr; [IP Header | TCP Header | Data] (Packet) &rarr; [Ethernet Header | IP Header | TCP Header | Data | FCS] (Frame) &rarr; Electrical/Optical Bits</code></p>"
                    ),
                    'section_examples': (
                        "<h4>Simulating Packet Encapsulation with Scapy in Python</h4>"
                        "<pre><code class='language-python'>from scapy.all import IP, TCP, Raw\n\n# Constructing a layered packet manually\nip_layer = IP(src=\"192.168.1.10\", dst=\"196.188.1.1\")\ntcp_layer = TCP(sport=54321, dport=80, flags=\"S\") # SYN packet\npayload = Raw(load=\"GET / HTTP/1.1\\r\\nHost: example.com\\r\\n\\r\\n\")\n\nfull_packet = ip_layer / tcp_layer / payload\nprint(full_packet.summary())\n# Output: IP / TCP 192.168.1.10:54321 > 196.188.1.1:http S / Raw</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Inspecting Protocol Layers with tcpdump</h4>"
                        "<pre><code class='language-bash'># Capture raw packet headers on interface eth0\n$ sudo tcpdump -i eth0 -n -c 2 port 80\n\n# Output showing IP layer and TCP flags:\n# 14:22:01.102941 IP 10.0.0.15.58912 > 93.184.216.34.80: Flags [S], seq 382910291, win 64240, options [mss 1460], length 0\n# 14:22:01.125192 IP 93.184.216.34.80 > 10.0.0.15.58912: Flags [S.], seq 109283710, ack 382910292, win 65535, length 0</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Confusing IP and MAC Addresses:</strong> MAC addresses are non-routable physical identifiers for the local subnet; IP addresses are routable logical addresses across networks.</li>"
                        "  <li><strong>Assuming Higher Layers Are Safe:</strong> Encrypting at Layer 7 (HTTPS) does not hide Layer 3/4 source and destination IP/port metadata.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Apply security controls at every relevant layer: 802.1X at Layer 2, IPsec/Firewalls at Layer 3/4, and WAF/TLS at Layer 7.</li>"
                        "  <li>Monitor Layer 2 ARP cache tables for unexpected MAC changes indicating ARP spoofing.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>The OSI and TCP/IP models provide the hierarchical structure for packet encapsulation. Security analysts must inspect traffic across multiple layers to correlate threat activity.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>RFC 1122: Requirements for Internet Hosts — Communication Layers</li>"
                        "  <li>Wireshark User Guide: Packet Anatomy</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'network-security-lab',
                },
                {
                    'title': 'IP Addressing: IPv4 Subnetting & CIDR',
                    'short_desc': 'Calculate subnet masks, network IDs, broadcast addresses, and CIDR prefix notation.',
                    'duration_mins': 30,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Understand IPv4 32-bit dotted-decimal structure and binary representations.\n"
                        "Calculate network IDs, usable host ranges, and broadcast addresses.\n"
                        "Apply Classless Inter-Domain Routing (CIDR) to architect secure subnets."
                    ),
                    'section_intro': (
                        "<p>Subnetting is the foundation of network segmentation. Segmenting networks into isolated subnets prevents a compromised machine in a student computer lab from directly connecting to administrative databases or campus servers.</p>"
                    ),
                    'section_explanation': (
                        "<h4>IPv4 Anatomy</h4>"
                        "<p>An IPv4 address consists of 32 binary bits divided into four 8-bit octets: <code>192.168.1.1 = 11000000.10101000.00000001.00000001</code>.</p>"
                        "<h4>Subnet Mask & CIDR Prefix</h4>"
                        "<p>The subnet mask divides the address into a <strong>Network Portion</strong> and a <strong>Host Portion</strong>. CIDR prefix notation (e.g. <code>/24</code>) denotes the count of contiguous 1-bits in the mask.</p>"
                        "<table class='table-cyber my-3'>"
                        "  <thead><tr><th>CIDR Prefix</th><th>Subnet Mask</th><th>Total IPs</th><th>Usable Hosts</th></tr></thead>"
                        "  <tbody>"
                        "    <tr><td>/24</td><td>255.255.255.0</td><td>256</td><td>254 (256 - 2)</td></tr>"
                        "    <tr><td>/26</td><td>255.255.255.192</td><td>64</td><td>62</td></tr>"
                        "    <tr><td>/28</td><td>255.255.255.240</td><td>16</td><td>14</td></tr>"
                        "    <tr><td>/30</td><td>255.255.255.252</td><td>4</td><td>2 (Point-to-Point link)</td></tr>"
                        "  </tbody>"
                        "</table>"
                        "<p><em>Note:</em> The first IP in any subnet is the <strong>Network ID</strong>, and the last IP is the <strong>Broadcast Address</strong>. Neither can be assigned to host devices.</p>"
                    ),
                    'section_examples': (
                        "<h4>Subnet Calculator in Python using ipaddress Module</h4>"
                        "<pre><code class='language-python'>import ipaddress\n\ndef analyze_subnet(cidr: str):\n    net = ipaddress.ip_network(cidr, strict=False)\n    print(f'Network ID:         {net.network_address}')\n    print(f'Netmask:            {net.netmask}')\n    print(f'Broadcast Address:  {net.broadcast_address}')\n    print(f'Usable Host Count:  {net.num_addresses - 2}')\n    print(f'Host Range:         {net.network_address + 1} - {net.broadcast_address - 1}')\n\nanalyze_subnet('10.20.0.0/26')</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Querying Host IP Configuration on Linux</h4>"
                        "<pre><code class='language-bash'># Display all IP addresses and CIDR subnets\n$ ip -brief address show\n# lo               UNKNOWN        127.0.0.1/8 ::1/128\n# eth0             UP             192.168.10.45/24 fe80::a00:27ff:fe4e:66a1/64\n\n# Calculate routing path for an external destination\n$ ip route get 8.8.8.8\n# 8.8.8.8 via 192.168.10.1 dev eth0 src 192.168.10.45 uid 1000</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Flat Network Design:</strong> Placing databases, servers, and guest Wi-Fi on one giant <code>/16</code> subnet with no internal boundaries.</li>"
                        "  <li><strong>Assigning Network or Broadcast IPs:</strong> Attempting to assign <code>.0</code> or <code>.255</code> on a <code>/24</code> subnet as a static server IP.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Segment networks into distinct security zones: Management, Production, DMZ, and Internal Clients.</li>"
                        "  <li>Use private RFC 1918 address spaces (<code>10.0.0.0/8</code>, <code>172.16.0.0/12</code>, <code>192.168.0.0/16</code>) internally behind NAT.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>IPv4 subnetting enables network segmentation, preventing lateral movement of malware and ensuring clean firewall filtering boundaries.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>RFC 1918: Address Allocation for Private Internets</li>"
                        "  <li>RFC 4632: Classless Inter-domain Routing (CIDR)</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'network-security-lab',
                }
            ]
        },
        {
            'title': 'Module 2: Transport & Core Internet Routing Protocols',
            'description': 'TCP connection state tracking, sockets, DNS resolution security, and DHCP/ARP mechanics.',
            'sort_order': 2,
            'lessons': [
                {
                    'title': 'TCP vs. UDP: Sockets, Handshakes & State Tracking',
                    'short_desc': 'Understand the three-way handshake, TCP control flags, sequence numbers, and stateful tracking.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Explain the mechanics of the TCP Three-Way Handshake (SYN, SYN-ACK, ACK).\n"
                        "Compare reliable stream-oriented TCP with connectionless UDP datagrams.\n"
                        "Analyze TCP state flags (SYN, ACK, FIN, RST, PSH, URG)."
                    ),
                    'section_intro': (
                        "<p>The Transport Layer governs communication between application processes across ports. TCP provides reliable, ordered data delivery, while UDP prioritizes speed and low latency. Security devices like stateful firewalls operate primarily by tracking TCP connection states.</p>"
                    ),
                    'section_explanation': (
                        "<h4>The TCP Three-Way Handshake</h4>"
                        "<ol>"
                        "  <li><strong>Step 1 (SYN):</strong> Client sends a segment with the SYN flag set and an Initial Sequence Number (ISN_client).</li>"
                        "  <li><strong>Step 2 (SYN-ACK):</strong> Server responds with SYN and ACK flags set, acknowledging the client's sequence number and offering its own ISN_server.</li>"
                        "  <li><strong>Step 3 (ACK):</strong> Client acknowledges the server's sequence number. The connection state becomes <code>ESTABLISHED</code>.</li>"
                        "</ol>"
                        "<h4>TCP Control Flags</h4>"
                        "<ul>"
                        "  <li><strong>SYN (Synchronize):</strong> Initiates a new connection.</li>"
                        "  <li><strong>ACK (Acknowledge):</strong> Confirms receipt of previously transmitted bytes.</li>"
                        "  <li><strong>FIN (Finish):</strong> Gracefully requests connection closure.</li>"
                        "  <li><strong>RST (Reset):</strong> Abruptly aborts a connection (common in port scanning and firewall rejects).</li>"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<h4>Basic TCP Socket Server in Python</h4>"
                        "<pre><code class='language-python'>import socket\n\n# Create a stream-oriented TCP socket (IPv4)\nserver_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)\nserver_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)\nserver_socket.bind(('127.0.0.1', 9999))\nserver_socket.listen(5)\nprint('Listening on 127.0.0.1:9999 for incoming TCP handshakes...')\n\n# Accept connection\nclient_sock, client_addr = server_socket.accept()\nprint(f'Connection established from {client_addr}')\nclient_sock.sendall(b'CyberLab Ethiopia: Secure Socket Connected\\n')\nclient_sock.close()\nserver_socket.close()</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Observing TCP Handshakes with Tshark</h4>"
                        "<pre><code class='language-bash'># Monitor TCP handshakes in real time\n$ sudo tshark -i eth0 -f \"tcp[tcpflags] & (tcp-syn) != 0\"\n# 1 0.000000 10.0.0.12 -> 93.184.216.34 TCP 74 54210 > 80 [SYN] Seq=0 Win=64240\n# 2 0.024102 93.184.216.34 -> 10.0.0.12 TCP 74 80 > 54210 [SYN, ACK] Seq=0 Ack=1 Win=65535</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Predictable TCP ISNs:</strong> Older operating systems generated predictable sequence numbers, allowing blind TCP spoofing and session hijacking attacks.</li>"
                        "  <li><strong>SYN Flood Vulnerabilities:</strong> Servers allocating resources for incomplete handshakes without enabling SYN cookies.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Enable TCP SYN Cookies on Linux servers: <code>sysctl -w net.ipv4.tcp_syncookies=1</code>.</li>"
                        "  <li>Use stateful firewalls that track connection state tables rather than simple stateless port packet filters.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>TCP guarantees reliable, ordered transport through its three-way handshake and sequence numbers. Understanding TCP connection state is essential for firewall engineering and network intrusion detection.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>RFC 9293: Transmission Control Protocol (TCP) Specification</li>"
                        "  <li>RFC 768: User Datagram Protocol (UDP)</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'network-security-lab',
                },
                {
                    'title': 'Domain Name System (DNS) Mechanics & Security',
                    'short_desc': 'DNS hierarchy, record types (A, AAAA, MX, TXT), cache poisoning attacks, and DNSSEC defenses.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Understand root servers, TLDs, and authoritative DNS hierarchies.\n"
                        "Identify essential DNS resource record types (A, AAAA, CNAME, MX, TXT, NS).\n"
                        "Analyze DNS cache poisoning (Kaminsky attack) and DNSSEC validation."
                    ),
                    'section_intro': (
                        "<p>DNS is the address book of the internet, resolving human-readable domain names (like <code>cyberlab.et</code>) into machine-routable IP addresses. Because original DNS specifications lacked cryptographic authentication, attackers can poison DNS caches to redirect users to credential-harvesting phishing servers.</p>"
                    ),
                    'section_explanation': (
                        "<h4>DNS Resolution Hierarchy</h4>"
                        "<ol>"
                        "  <li><strong>Stub Resolver:</strong> Local operating system client requesting resolution.</li>"
                        "  <li><strong>Recursive Resolver:</strong> ISP or public resolver (e.g. <code>8.8.8.8</code>, <code>1.1.1.1</code>) that performs the full query journey.</li>"
                        "  <li><strong>Root Name Server:</strong> Directs query to the appropriate Top-Level Domain (TLD) server (<code>.et</code>, <code>.com</code>).</li>"
                        "  <li><strong>TLD Name Server:</strong> Points to the Authoritative Name Server for the domain.</li>"
                        "  <li><strong>Authoritative Name Server:</strong> Holds the definitive DNS zone files and answers with the target IP.</li>"
                        "</ol>"
                        "<h4>DNSSEC (DNS Security Extensions)</h4>"
                        "<p>DNSSEC adds digital signatures to DNS records using public key cryptography (RRSIG, DNSKEY, DS records). Resolvers verify signatures against a cryptographic chain of trust rooted at ICANN's root zone, proving the response is authentic and untampered.</p>"
                    ),
                    'section_examples': (
                        "<h4>DNS Query Inspection with Python dnspython</h4>"
                        "<pre><code class='language-python'>import dns.resolver\n\ndef query_domain_records(domain: str):\n    resolver = dns.resolver.Resolver()\n    for rtype in ['A', 'MX', 'TXT']:\n        try:\n            answers = resolver.resolve(domain, rtype)\n            print(f'-- {rtype} Records for {domain} --')\n            for rdata in answers:\n                print(f'  {rdata.to_text()}')\n        except Exception as e:\n            print(f'  No {rtype} record: {e}')\n\nquery_domain_records('ethionet.et')</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Performing DNS Lookups with Dig</h4>"
                        "<pre><code class='language-bash'># Trace complete hierarchical resolution from root servers\n$ dig +trace cyberlab.local\n\n# Check DNSSEC cryptographic validation\n$ dig www.ietf.org +dnssec +multiline | grep -E \"RRSIG|flags:\"\n# ;; flags: qr rd ra ad; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1\n# (Notice the 'ad' Authenticated Data flag indicating valid DNSSEC verification)</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Open Recursive Resolvers:</strong> Leaving internal DNS servers accessible to the public internet, making them tools for massive DNS amplification DDoS attacks.</li>"
                        "  <li><strong>Unencrypted DNS Lookups:</strong> Transmitting plaintext DNS queries over port 53, exposing every visited website to network eavesdroppers.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Adopt DNS over HTTPS (DoH) or DNS over TLS (DoT) to prevent local network eavesdropping.</li>"
                        "  <li>Sign institutional domain zones with DNSSEC to prevent DNS cache poisoning.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>DNS translates human names into IP addresses. Deploying DNSSEC and DNS-over-HTTPS closes critical protocol vulnerabilities that adversaries exploit for phishing and surveillance.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>RFC 4033: DNS Security Introduction and Requirements</li>"
                        "  <li>RFC 8484: DNS Queries over HTTPS (DoH)</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'network-security-lab',
                }
            ]
        },
        {
            'title': 'Module 3: Application Protocols & Network Diagnostics',
            'description': 'HTTP/HTTPS encryption mechanics, Wireshark, Nmap, and core diagnostic tools.',
            'sort_order': 3,
            'lessons': [
                {
                    'title': 'HTTP, HTTPS & TLS Cryptographic Handshakes',
                    'short_desc': 'Dissect HTTP methods, status codes, headers, and the TLS 1.3 cryptographic session setup.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Analyze HTTP request/response structure and HTTP methods (GET, POST, PUT, DELETE).\n"
                        "Understand TLS 1.3 cryptographic handshake negotiation.\n"
                        "Inspect SSL/TLS X.509 digital certificates and validation chains."
                    ),
                    'section_intro': (
                        "<p>HTTP powers the World Wide Web. However, plaintext HTTP transmits all passwords, cookies, and sensitive payloads in the clear. HTTPS wraps HTTP inside a TLS (Transport Layer Security) cryptographic tunnel, providing confidentiality, authentication, and integrity.</p>"
                    ),
                    'section_explanation': (
                        "<h4>HTTP Request & Response Anatomy</h4>"
                        "<pre><code class='language-http'>GET /student/dashboard/ HTTP/1.1\nHost: cyberlab.et\nUser-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)\nCookie: sessionid=k4m2n8q9w1e2r3t4\nAccept: text/html\n\nHTTP/1.1 200 OK\nDate: Mon, 23 Nov 2026 14:00:00 GMT\nContent-Type: text/html; charset=UTF-8\nSet-Cookie: sessionid=k4m2n8q9w1e2r3t4; Secure; HttpOnly; SameSite=Lax\nStrict-Transport-Security: max-age=31536000; includeSubDomains</code></pre>"
                        "<h4>The TLS 1.3 Handshake (1-RTT)</h4>"
                        "<ol>"
                        "  <li><strong>Client Hello:</strong> Supported cipher suites, supported TLS versions, and Diffie-Hellman key share.</li>"
                        "  <li><strong>Server Hello:</strong> Selected cipher suite, server key share, X.509 digital certificate, and cryptographic signature.</li>"
                        "  <li>Both endpoints independently compute the identical shared symmetric session key. Immediate encrypted application data exchange begins.</li>"
                        "</ol>"
                    ),
                    'section_examples': (
                        "<h4>Inspect TLS Certificate Details in Python</h4>"
                        "<pre><code class='language-python'>import ssl\nimport socket\n\ndef get_ssl_cert_expiry(hostname: str, port: int = 443):\n    context = ssl.create_default_context()\n    with socket.create_connection((hostname, port)) as sock:\n        with context.wrap_socket(sock, server_hostname=hostname) as ssock:\n            cert = ssock.getpeercert()\n            print(f\"Subject:    {dict(x[0] for x in cert['subject'])['commonName']}\")\n            print(f\"Issuer:     {dict(x[0] for x in cert['issuer'])['commonName']}\")\n            print(f\"Expires:    {cert['notAfter']}\")\n\nget_ssl_cert_expiry('google.com')</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Testing TLS Configuration with OpenSSL S_Client</h4>"
                        "<pre><code class='language-bash'># Connect to secure web server and dump certificate chain\n$ openssl s_client -connect google.com:443 -tls1_3\n\n# Output confirms negotiated protocol and cipher:\n# New, TLSv1.3, Cipher is TLS_AES_256_GCM_SHA384\n# Server public key is 256 bit\n# Verify return code: 0 (ok)</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Disabling Certificate Verification:</strong> Writing Python code with <code>verify=False</code> in requests, completely neutralizing man-in-the-middle protections.</li>"
                        "  <li><strong>Missing Strict-Transport-Security (HSTS):</strong> Permitting initial HTTP redirects that can be intercepted via SSL-stripping attacks.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Enforce TLS 1.3 and disable deprecated protocols (TLS 1.0, TLS 1.1, SSLv3).</li>"
                        "  <li>Always set <code>HttpOnly</code>, <code>Secure</code>, and <code>SameSite</code> flags on sensitive session cookies.</li>"
                    ),
                    'section_summary': (
                        "<p>HTTPS leverages TLS to encrypt web communications. Proper certificate management and HTTP security headers guarantee that data cannot be altered or sniffed in transit.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3</li>"
                        "  <li>Mozilla SSL Configuration Generator</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'http-headers-lab',
                },
                {
                    'title': 'Network Troubleshooting & CLI Diagnostic Tools',
                    'short_desc': 'Hands-on network analysis with ping, traceroute, netstat, ss, and port scanning with Nmap.',
                    'duration_mins': 25,
                    'difficulty': 'beginner',
                    'type': 'text',
                    'learning_objectives': (
                        "Diagnose network connectivity using ICMP utilities (ping, traceroute/traceroute).\n"
                        "Inspect active host listening sockets and established TCP connections (ss, netstat).\n"
                        "Execute safe diagnostic port scans with Nmap."
                    ),
                    'section_intro': (
                        "<p>Every security engineer must command the terminal utilities that verify network connectivity, isolate routing bottlenecks, identify open listening sockets, and enumerate active hosts across an enterprise.</p>"
                    ),
                    'section_explanation': (
                        "<h4>Core Network Diagnostic Toolkit</h4>"
                        "<ul>"
                        "  <li><strong>ping:</strong> Uses ICMP Echo Request/Reply to test reachability and measure round-trip latency.</li>"
                        "  <li><strong>traceroute / tracepath:</strong> Incrementally increases IP packet TTL (Time to Live) to discover every intermediate router hop along a path.</li>"
                        "  <li><strong>ss (Socket Statistics):</strong> High-performance modern utility replacing netstat for inspecting active network sockets.</li>"
                        "  <li><strong>nmap:</strong> Network mapper used for host discovery, port state inspection, and service version enumeration.</li>"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<h4>Automating Connectivity Checks in Python</h4>"
                        "<pre><code class='language-python'>import subprocess\n\ndef check_host_alive(target_ip: str) -> bool:\n    # Send 2 ICMP echo requests with 1-second timeout\n    cmd = ['ping', '-c', '2', '-W', '1', target_ip]\n    result = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\n    return result.returncode == 0\n\nfor host in ['127.0.0.1', '192.168.1.1', '10.255.255.1']:\n    print(f'{host}: {\"UP\" if check_host_alive(host) else \"DOWN\"}')</code></pre>"
                    ),
                    'section_demonstration': (
                        "<h4>Auditing Network Sockets and Running Services</h4>"
                        "<pre><code class='language-bash'># Check all active listening TCP ports\n$ ss -tln\n# State    Recv-Q   Send-Q   Local Address:Port   Peer Address:Port\n# LISTEN   0        128            0.0.0.0:22           0.0.0.0:*\n# LISTEN   0        511          127.0.0.1:8000         0.0.0.0:*\n\n# Quick Nmap scan against local server to check exposed attack surface\n$ nmap -sS -p 22,80,443,8000 127.0.0.1\n# PORT     STATE SERVICE\n# 22/tcp   open  ssh\n# 80/tcp   closed http\n# 8000/tcp open  http-alt</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>"
                        "  <li><strong>Assuming ICMP Blocks Mean Down:</strong> Many corporate firewalls drop ICMP Echo requests by default; target servers may be fully operational on port 443 even if ping fails.</li>"
                        "  <li><strong>Scanning Unauthorized Networks:</strong> Running port scans against external IP addresses without explicit written authorization is illegal.</li>"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>"
                        "  <li>Regularly run internal port scans against your own IP blocks to detect rogue services or accidental firewall misconfigurations.</li>"
                        "  <li>Monitor <code>ss -tulnp</code> on production servers to ensure non-public services (like MySQL, Redis) remain strictly bound to <code>127.0.0.1</code>.</li>"
                        "</ul>"
                    ),
                    'section_summary': (
                        "<p>CLI utilities like ss, ping, traceroute, and nmap provide instant visibility into network paths, socket states, and exposed attack surfaces.</p>"
                    ),
                    'section_further_reading': (
                        "<ul>"
                        "  <li>Nmap Network Scanning: The Official Nmap Project Guide</li>"
                        "  <li>Linux man pages: ss(8), ping(8), traceroute(8)</li>"
                        "</ul>"
                    ),
                    'attached_lab_slug': 'network-security-lab',
                }
            ]
        }
    ]
}
