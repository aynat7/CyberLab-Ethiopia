"""
CyberLab Ethiopia — Complete Cybersecurity Curriculum Data (Part 3)
Courses:
5. Ethical Hacking and Penetration Testing (Intermediate)
6. Network Security (Intermediate)
"""

COURSE_5_DATA = {
    'slug': 'ethical-hacking-penetration-testing',
    'title': 'Ethical Hacking and Penetration Testing',
    'category_slug': 'defensive-security',
    'difficulty': 'intermediate',
    'duration_hours': 14.0,
    'short_desc': 'Master structured penetration testing methodologies, reconnaissance, vulnerability assessment, safe exploitation, and executive remediation reporting.',
    'description': (
        'Ethical Hacking and Penetration Testing takes students into professional offensive security assessment '
        'from an authorized, defensive perspective. Grounded in industry frameworks like PTES and NIST SP 800-115, '
        'students learn scoping and rules of engagement, passive/active reconnaissance, vulnerability triage, '
        'exploitation mechanics, privilege escalation, and high-impact executive and technical reporting.'
    ),
    'modules': [
        {
            'title': 'Module 1: Penetration Testing Methodology & Reconnaissance',
            'description': 'Scoping standards, rules of engagement, passive OSINT, and active network enumeration.',
            'sort_order': 1,
            'lessons': [
                {
                    'title': 'Ethical Hacking Legalities, Scoping & Rules of Engagement',
                    'short_desc': 'Understand authorization boundaries, legal frameworks (CFAA, Computer Misuse Acts), and the PTES methodology.',
                    'duration_mins': 35,
                    'difficulty': 'intermediate',
                    'type': 'text',
                    'learning_objectives': (
                        "Contrast black-box, white-box, and gray-box penetration testing approaches.\n"
                        "Define the Penetration Testing Execution Standard (PTES) phases.\n"
                        "Formulate comprehensive Rules of Engagement (RoE) and Statements of Work (SoW).\n"
                        "Understand legal liabilities and non-disclosure agreements in security consulting."
                    ),
                    'section_intro': (
                        "The defining difference between a malicious threat actor and an ethical penetration tester "
                        "is explicit, informed, written authorization. Without documented legal consent, any unauthorized "
                        "access or probing of computer systems constitutes a serious cybercrime under national and international laws."
                    ),
                    'section_explanation': (
                        "<h3>The Penetration Testing Execution Standard (PTES)</h3>\n"
                        "<p>Professional penetration tests adhere to established industry frameworks to guarantee repeatability, safety, and thoroughness:</p>\n"
                        "<ul>\n"
                        "  <li><strong>Pre-engagement Interactions:</strong> Defining scope, IP ranges, testing windows, communication escalation paths, and emergency contacts.</li>\n"
                        "  <li><strong>Intelligence Gathering:</strong> OSINT, passive infrastructure reconnaissance, and public footprinting.</li>\n"
                        "  <li><strong>Threat Modeling:</strong> Identifying high-value assets and potential adversary attack paths.</li>\n"
                        "  <li><strong>Vulnerability Analysis:</strong> Automated scanning and manual verification of security flaws.</li>\n"
                        "  <li><strong>Exploitation:</strong> Safely proving the impact of identified vulnerabilities without causing unintended system outages.</li>\n"
                        "  <li><strong>Post-Exploitation:</strong> Assessing data exposure risk and lateral movement potential.</li>\n"
                        "  <li><strong>Reporting:</strong> Delivering executive summaries, risk matrices, and actionable remediation steps.</li>\n"
                        "</ul>\n"
                        "<h3>Assessment Paradigms</h3>\n"
                        "<table class='table-dark'>\n"
                        "  <thead><tr><th>Paradigm</th><th>Knowledge Provided</th><th>Simulation Objective</th></tr></thead>\n"
                        "  <tbody>\n"
                        "    <tr><td><strong>Black Box</strong></td><td>Zero prior knowledge (only domain/IP list)</td><td>Simulates external opportunistic or targeted threat actors.</td></tr>\n"
                        "    <tr><td><strong>White Box</strong></td><td>Full architectural diagrams, source code, credentials</td><td>Maximizes code coverage and depth of vulnerability discovery.</td></tr>\n"
                        "    <tr><td><strong>Gray Box</strong></td><td>Standard user account credentials and partial architecture</td><td>Simulates compromised insider access or credential theft.</td></tr>\n"
                        "  </tbody>\n"
                        "</table>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-yaml\"># Example Rules of Engagement (RoE) Scope Summary\n"
                        "client: \"Acme Financial Services PLC\"\n"
                        "assessment_type: \"Gray-Box Web Application & API Penetration Test\"\n"
                        "testing_window:\n"
                        "  start_utc: \"2026-12-01T00:00:00Z\"\n"
                        "  end_utc: \"2026-12-14T23:59:59Z\"\n"
                        "in_scope_targets:\n"
                        "  - \"api.acme-corp.et (196.188.42.10)\"\n"
                        "  - \"portal.acme-corp.et (196.188.42.11)\"\n"
                        "out_of_scope:\n"
                        "  - \"196.188.42.0/24 (except specific host addresses above)\"\n"
                        "  - \"Denial of Service (DoS/DDoS) stress testing\"\n"
                        "  - \"Physical facility social engineering\"\n"
                        "emergency_stop_contact:\n"
                        "  name: \"Abebe Tadesse (CISO)\"\n"
                        "  phone: \"+251-911-000000\"\n"
                        "</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Pre-Engagement Readiness Checklist:</strong></p>\n"
                        "<ol>\n"
                        "  <li>Confirm that the client sign-off comes from an executive with legal authority over the IP address space (e.g., CISO, CIO, or Legal Counsel).</li>\n"
                        "  <li>Notify hosting providers or cloud platforms (AWS, Azure, GCP) if testing limits require prior authorization.</li>\n"
                        "  <li>Establish a shared secure PGP/Signal communication channel for notifying stakeholders immediately if critical zero-day vulnerabilities or active intrusions are uncovered.</li>\n"
                        "</ol>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li><strong>Scope Creep:</strong> Testing IP addresses or subdomains discovered during reconnaissance without validating whether they belong to a third-party SaaS provider.</li>\n"
                        "  <li><strong>Missing 'Get Out of Jail Free' Letter:</strong> Operating without an explicit signed authorization memo carrying 24/7 client executive contact numbers.</li>\n"
                        "  <li><strong>Uncontrolled Automated Exploitation:</strong> Running aggressive exploits against production databases during peak business hours.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Never test any asset without an executed Statement of Work and formal Rules of Engagement.</li>\n"
                        "  <li>Log every action, timestamp, source IP address, and payload used throughout the engagement for audit verification.</li>\n"
                        "  <li>Immediately pause and escalate if evidence of prior uncontained adversary compromise is detected on the target network.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Ethical hacking requires strict adherence to legal boundaries, professional methodologies (such as PTES), "
                        "and well-defined scoping agreements. Proper authorization protects both the security consultant and the client organization."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='http://www.pentest-standard.org/' target='_blank'>Penetration Testing Execution Standard (PTES) Official Guide</a></li>\n"
                        "  <li><a href='https://csrc.nist.gov/publications/detail/sp/800-115/final' target='_blank'>NIST SP 800-115: Technical Guide to Information Security Testing and Assessment</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'Which penetration testing paradigm provides testers with complete source code, architectural documentation, and administrative credentials?',
                        'options': ['Black Box Testing', 'White Box Testing', 'Red Team Physical Emulation', 'Double-Blind Testing'],
                        'correct_idx': 1,
                        'explanation': 'White box testing provides assessors with comprehensive internal knowledge (source code, diagrams, credentials) to maximize test coverage.'
                    }
                },
                {
                    'title': 'Passive & Active Reconnaissance: OSINT, WHOIS & Shodan',
                    'short_desc': 'Discover target attack surfaces using open-source intelligence, DNS harvesting, ASN mapping, and Internet scanning telemetry.',
                    'duration_mins': 40,
                    'difficulty': 'intermediate',
                    'type': 'text',
                    'learning_objectives': (
                        "Distinguish between passive reconnaissance (undetectable) and active reconnaissance (direct target interaction).\n"
                        "Harvest DNS records, subdomains, and mail server reputations using amass, sublist3r, and dig.\n"
                        "Query Shodan and Censys APIs for exposed IoT devices, industrial control systems, and outdated SSL certificates.\n"
                        "Map organizational Autonomous System Numbers (ASNs) and netblocks."
                    ),
                    'section_intro': (
                        "Reconnaissance accounts for 70% of an adversary's preparation time. Passive reconnaissance harvests intelligence "
                        "from third-party repositories without sending a single network packet to the target's perimeter servers, ensuring total operational stealth."
                    ),
                    'section_explanation': (
                        "<h3>OSINT Methodology</h3>\n"
                        "<p>Information gathering begins broadly and focuses progressively onto specific vulnerable services:</p>\n"
                        "<ul>\n"
                        "  <li><strong>Domain & WHOIS:</strong> Registrant information, administrative contacts, name servers, and NetRange blocks.</li>\n"
                        "  <li><strong>Certificate Transparency Logs:</strong> Public logs recorded by Certificate Authorities reveal freshly provisioned internal subdomains (e.g., <code>vpn-dev.acme.et</code> or <code>staging-api.acme.et</code>).</li>\n"
                        "  <li><strong>Search Engine Dorking (Google Hacking):</strong> Identifying exposed files, sensitive configuration dumps, and admin portals using operators like <code>site:</code>, <code>filetype:</code>, and <code>inurl:</code>.</li>\n"
                        "  <li><strong>Shodan & Censys:</strong> Telemetry search engines that continuously crawl the IPv4 address space, indexing banner banners, open ports, SSH keys, and TLS certificates.</li>\n"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-bash\"># 1. Inspect DNS records and zone transfer vulnerabilities\ndig ANY acme-corp.et @8.8.8.8\ndig AXFR acme-corp.et @ns1.acme-corp.et\n\n# 2. Query Certificate Transparency logs using crt.sh\ncurl -s \"https://crt.sh/?q=%25.acme-corp.et&output=json\" | jq -r '.[].name_value' | sort -u\n\n# 3. Google Dorking for exposed sensitive documents\nsite:acme-corp.et filetype:pdf \"confidential\" | \"internal use only\"\nsite:acme-corp.et inurl:wp-config.php.bak\n\n# 4. Search Shodan for exposed vulnerable RDP services\nshodan search \"org:'Acme Financial' port:3389\"</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Subdomain Enumeration Workflow:</strong></p>\n"
                        "<ol>\n"
                        "  <li>Run passive enumeration tools (e.g., <code>subfinder -d target.com -silent</code>).</li>\n"
                        "  <li>Extract SAN (Subject Alternative Names) from existing TLS certificates.</li>\n"
                        "  <li>Resolve valid subdomains against authoritative DNS resolvers using <code>dnsx</code> or <code>massdns</code> to eliminate dead hostnames.</li>\n"
                        "  <li>Identify which IP addresses point to cloud providers (AWS S3, Azure Blob) to assess potential subdomain takeover risks.</li>\n"
                        "</ol>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Sending active DNS brute-force queries during an engagement phase restricted solely to passive reconnaissance.</li>\n"
                        "  <li>Neglecting historical DNS records, which frequently expose deprecated development servers still running legacy vulnerable code.</li>\n"
                        "  <li>Over-relying on automated tools without manually cross-referencing company employee structures on LinkedIn and GitHub commits.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Use curated wordlists (e.g., SecLists) tailored to common enterprise infrastructure naming conventions.</li>\n"
                        "  <li>Correlate findings across multiple search engines and threat intelligence feeds.</li>\n"
                        "  <li>Document all findings with timestamps and exact search queries for reproducible reporting.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Reconnaissance exposes an organization's external attack surface before physical exploitation begins. "
                        "Combining Certificate Transparency logs, OSINT tools, and search engine telemetry provides deep architectural insights."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://crt.sh/' target='_blank'>crt.sh: Certificate Transparency Search Engine</a></li>\n"
                        "  <li><a href='https://www.shodan.io/' target='_blank'>Shodan Search Engine for Internet-Connected Devices</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'Which technique allows discovery of new organizational subdomains passively without sending requests to the target domain servers?',
                        'options': ['SYN Port Scanning', 'Certificate Transparency Log Inspection', 'ARP Poisoning', 'SQL Injection'],
                        'correct_idx': 1,
                        'explanation': 'Certificate Transparency logs are maintained publicly by Certificate Authorities and can be queried without alerting or contacting the target server.'
                    }
                },
                {
                    'title': 'Network Port Scanning & Service Enumeration with Nmap',
                    'short_desc': 'Operate Nmap with precision: TCP SYN vs. Connect scans, timing templates, service banners, and NSE vulnerability scripts.',
                    'duration_mins': 45,
                    'difficulty': 'intermediate',
                    'type': 'code',
                    'attached_lab_slug': 'network-security-lab',
                    'learning_objectives': (
                        "Understand TCP three-way handshake packet states (SYN, SYN-ACK, RST) in port scanning.\n"
                        "Configure Nmap scan types: TCP SYN (-sS), TCP Connect (-sT), and UDP (-sU).\n"
                        "Perform accurate service version detection (-sV) and OS fingerprinting (-O).\n"
                        "Utilize the Nmap Scripting Engine (NSE) for vulnerability discovery and safe validation."
                    ),
                    'section_intro': (
                        "Nmap (Network Mapper) is the global standard for active network discovery and security auditing. "
                        "Mastering Nmap allows security professionals to determine live hosts, open ports, underlying operating systems, "
                        "and exact service versions exposed to potential attackers."
                    ),
                    'section_explanation': (
                        "<h3>TCP Port Scanning Mechanics</h3>\n"
                        "<p>The response of a target host to specific TCP flags reveals its port status:</p>\n"
                        "<ul>\n"
                        "  <li><strong>SYN Scan (Stealth Scan, <code>-sS</code>):</strong> Sends a SYN packet. If the port replies with SYN-ACK, the port is OPEN; Nmap immediately responds with RST to teardown before the OS completes the handshake. If RST is returned, the port is CLOSED. If no reply or ICMP unreachable, it is FILTERED.</li>\n"
                        "  <li><strong>TCP Connect Scan (<code>-sT</code>):</strong> Completes the full three-way handshake via the OS kernel socket API. Required when running without root/admin raw socket privileges.</li>\n"
                        "  <li><strong>UDP Scan (<code>-sU</code>):</strong> UDP is stateless; an open UDP port often produces no response, while a closed port responds with ICMP Type 3 Code 3 (Port Unreachable).</li>\n"
                        "</ul>\n"
                        "<h3>Nmap Timing and Performance</h3>\n"
                        "<p>Timing templates range from <code>-T0</code> (Paranoid, for IDS evasion) to <code>-T4</code> (Aggressive, recommended for fast reliable networks) and <code>-T5</code> (Insane, prone to packet drops).</p>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-bash\"># 1. Fast initial discovery across top 1000 ports\nnmap -sS -T4 -n --top-ports 1000 192.168.1.0/24 -oA initial_scan\n\n# 2. Comprehensive service versioning and default scripts on discovered targets\nnmap -sS -sV -sC -O -p 22,80,443,3306,8080 192.168.1.50 -oN targeted_services.txt\n\n# 3. Thorough full 65,535 TCP port audit\nnmap -p- -T4 --min-rate 1000 192.168.1.50 -oG all_ports.gnmap\n\n# 4. Vulnerability check using safe Nmap Scripting Engine (NSE)\nnmap --script \"vuln and safe\" -p 80,443 192.168.1.50</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Interpreting Scan Output:</strong></p>\n"
                        "<pre><code>PORT     STATE SERVICE     VERSION\n"
                        "22/tcp   open  ssh         OpenSSH 8.9p1 Ubuntu 3ubuntu0.6 (Ubuntu Linux; protocol 2.0)\n"
                        "80/tcp   open  http        Apache httpd 2.4.52 ((Ubuntu))\n"
                        "|_http-server-header: Apache/2.4.52 (Ubuntu)\n"
                        "|_http-title: CyberLab Ethiopia Portal\n"
                        "443/tcp  open  ssl/http    Apache httpd 2.4.52 ((Ubuntu))\n"
                        "3306/tcp open  mysql       MySQL 8.0.36-0ubuntu0.22.04.1\n"
                        "Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel</code></pre>\n"
                        "<p>This output immediately tells the tester the exact kernel family, web server build, and database engine, providing specific CVE lookup targets.</p>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Scanning all 65,535 ports with <code>-T5</code>, leading to dropped packets and missed open ports due to router rate limiting.</li>\n"
                        "  <li>Neglecting UDP scans on critical services like DNS (53), SNMP (161), and NTP (123).</li>\n"
                        "  <li>Running disruptive NSE scripts (<code>--script=vuln</code> without <code>and safe</code>) against production environments without explicit consent.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Always use <code>-oA &lt;basename&gt;</code> to save scan outputs simultaneously in normal, XML, and grepable formats.</li>\n"
                        "  <li>Use <code>-n</code> to disable reverse DNS resolution when scanning large ranges to significantly increase scan speed.</li>\n"
                        "  <li>Test findings in CyberLab's hands-on Network Security Lab.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Nmap is an indispensable tool for network enumeration. Understanding TCP flag handling, scan types, "
                        "and timing templates enables accurate port and service discovery while preserving target stability."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://nmap.org/book/man.html' target='_blank'>Nmap Official Reference Guide</a></li>\n"
                        "  <li><a href='https://nmap.org/nsedoc/' target='_blank'>Nmap Scripting Engine (NSE) Documentation</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'What packet flag does Nmap send in a SYN stealth scan (-sS) immediately upon receiving a SYN-ACK from an open port?',
                        'options': ['ACK to complete handshake', 'RST to terminate handshake', 'FIN to close connection', 'PSH to transmit data'],
                        'correct_idx': 1,
                        'explanation': 'In a SYN scan (-sS), Nmap sends an RST packet immediately after receiving SYN-ACK to avoid completing the full 3-way handshake.'
                    }
                }
            ]
        },
        {
            'title': 'Module 2: Vulnerability Analysis & Exploitation Mechanics',
            'description': 'CVE research, CVSS scoring, exploit frameworks (Metasploit), and credential recovery.',
            'sort_order': 2,
            'lessons': [
                {
                    'title': 'Vulnerability Assessment, CVE Identification & CVSS Scoring',
                    'short_desc': 'Analyze security flaws, correlate services with MITRE CVE IDs, and calculate CVSS v3.1 severity scores.',
                    'duration_mins': 35,
                    'difficulty': 'intermediate',
                    'type': 'text',
                    'learning_objectives': (
                        "Navigate the Common Vulnerabilities and Exposures (CVE) and National Vulnerability Database (NVD).\n"
                        "Calculate CVSS v3.1 Base, Temporal, and Environmental metrics.\n"
                        "Differentiate between vulnerability assessment and penetration testing.\n"
                        "Triage false positives in automated vulnerability scanner reports (Nessus, OpenVAS)."
                    ),
                    'section_intro': (
                        "Discovering open ports is only the first step. Security professionals must evaluate whether exposed software "
                        "contains known unpatched security vulnerabilities, map them to international CVE identifiers, and prioritize remediation by risk severity."
                    ),
                    'section_explanation': (
                        "<h3>Understanding CVE and NVD</h3>\n"
                        "<p>The <strong>Common Vulnerabilities and Exposures (CVE)</strong> system assigns standardized identifiers "
                        "(e.g., <code>CVE-2021-44228</code>) to publicly known cybersecurity vulnerabilities. Maintained by MITRE and the US NIST "
                        "National Vulnerability Database (NVD), each entry contains technical descriptions, affected versions, and patch advisories.</p>\n"
                        "<h3>CVSS v3.1 Scoring Framework</h3>\n"
                        "<p>The <strong>Common Vulnerability Scoring System (CVSS)</strong> provides a numerical rating (0.0 to 10.0) based on severity:</p>\n"
                        "<ul>\n"
                        "  <li><strong>None:</strong> 0.0</li>\n"
                        "  <li><strong>Low:</strong> 0.1 – 3.9</li>\n"
                        "  <li><strong>Medium:</strong> 4.0 – 6.9</li>\n"
                        "  <li><strong>High:</strong> 7.0 – 8.9</li>\n"
                        "  <li><strong>Critical:</strong> 9.0 – 10.0</li>\n"
                        "</ul>\n"
                        "<p>The Base Metric Group measures qualities intrinsic to the vulnerability: Attack Vector (AV), Attack Complexity (AC), "
                        "Privileges Required (PR), User Interaction (UI), Scope (S), and Confidentiality/Integrity/Availability impact (C/I/A).</p>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-text\">Example CVSS v3.1 Vector String:\n"
                        "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H\n\n"
                        "Vector Breakdown:\n"
                        "  AV:N  -> Attack Vector: Network (Remotely exploitable)\n"
                        "  AC:L  -> Attack Complexity: Low (No specialized conditions)\n"
                        "  PR:N  -> Privileges Required: None (Unauthenticated)\n"
                        "  UI:N  -> User Interaction: None (No human victim needed)\n"
                        "  S:U   -> Scope: Unchanged\n"
                        "  C:H   -> Confidentiality Impact: High\n"
                        "  I:H   -> Integrity Impact: High\n"
                        "  A:H   -> Availability Impact: High\n\n"
                        "Base Score: 9.8 (CRITICAL) -> Immediate patching required.</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Vulnerability Correlation Process:</strong></p>\n"
                        "<ol>\n"
                        "  <li>Extract exact product version from Nmap banner (e.g., <code>OpenSSH 7.2p2</code>).</li>\n"
                        "  <li>Search the NIST NVD database: <code>https://nvd.nist.gov/vuln/search</code>.</li>\n"
                        "  <li>Query offline databases using <code>searchsploit openssh 7.2</code>.</li>\n"
                        "  <li>Filter out vulnerabilities that depend on non-default configuration flags not present on the target.</li>\n"
                        "</ol>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Relying blindly on automated scanner reports without manually verifying whether a vulnerability is a false positive.</li>\n"
                        "  <li>Treating all CVSS 9.0+ vulnerabilities equally regardless of whether the affected host is in an isolated internal VLAN or on the public Internet.</li>\n"
                        "  <li>Failing to consider Compensating Controls (such as WAF rules or network segmentation) that mitigate practical exploitation.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Combine CVSS Base scores with CISA Known Exploited Vulnerabilities (KEV) catalog data to prioritize active threats.</li>\n"
                        "  <li>Always verify vulnerability existence with safe, non-destructive proof-of-concept tests before attempting exploitation.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Vulnerability assessment establishes an objective, metrics-driven view of organizational risk. "
                        "The CVE and CVSS frameworks provide standardized languages to communicate security severity across engineering and executive teams."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://nvd.nist.gov/' target='_blank'>NIST National Vulnerability Database (NVD)</a></li>\n"
                        "  <li><a href='https://www.first.org/cvss/calculator/3.1' target='_blank'>FIRST CVSS v3.1 Calculator</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'What CVSS v3.1 Base Score range is classified as "Critical"?',
                        'options': ['7.0 – 8.9', '8.0 – 9.0', '9.0 – 10.0', '10.0 only'],
                        'correct_idx': 2,
                        'explanation': 'In CVSS v3.1, a Base Score between 9.0 and 10.0 represents a Critical severity vulnerability.'
                    }
                },
                {
                    'title': 'Exploitation Frameworks & Metasploit Architecture Overview',
                    'short_desc': 'Understand exploit modules, payloads (staged vs. stageless), encoders, and the Metasploit Framework in controlled labs.',
                    'duration_mins': 45,
                    'difficulty': 'intermediate',
                    'type': 'code',
                    'learning_objectives': (
                        "Describe the modular architecture of the Metasploit Framework (MSF).\n"
                        "Differentiate between exploits, payloads, auxiliaries, encoders, and post modules.\n"
                        "Explain the technical distinction between staged and stageless Meterpreter payloads.\n"
                        "Safely configure listeners (exploit/multi/handler) in controlled educational sandbox environments."
                    ),
                    'section_intro': (
                        "Exploitation is the controlled execution of code or input designed to take advantage of an identified vulnerability. "
                        "The Metasploit Framework simplifies this process by decoupling the delivery mechanism (the exploit) from the code executed upon success (the payload)."
                    ),
                    'section_explanation': (
                        "<h3>Metasploit Module Categories</h3>\n"
                        "<ul>\n"
                        "  <li><strong>Exploits:</strong> Code that triggers a vulnerability (buffer overflow, remote code execution, SQLi) to force the target to execute the payload.</li>\n"
                        "  <li><strong>Payloads:</strong> Code executed after exploitation. Includes bind shells, reverse shells, and Meterpreter.</li>\n"
                        "  <li><strong>Auxiliary:</strong> Non-exploit modules used for network scanning, fingerprinting, fuzzing, and protocol authentication testing.</li>\n"
                        "  <li><strong>Post:</strong> Post-exploitation modules for gathering credentials, collecting system information, or inspecting network configurations.</li>\n"
                        "</ul>\n"
                        "<h3>Staged vs. Stageless Payloads</h3>\n"
                        "<p>In Metasploit naming conventions:</p>\n"
                        "<ul>\n"
                        "  <li><code>linux/x64/meterpreter/reverse_tcp</code> (with a slash): <strong>Staged</strong>. Sends a tiny initial 'stager' that connects back and downloads the full Meterpreter binary into memory. Essential when exploit buffer space is restricted.</li>\n"
                        "  <li><code>linux/x64/meterpreter_reverse_tcp</code> (with an underscore): <strong>Stageless</strong>. Bundles the complete payload in one single self-contained binary. More reliable over unstable or firewalled connections.</li>\n"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-bash\"># Starting Metasploit Console in an isolated lab\nmsfconsole -q\n\n# Configure a generic reverse TCP handler\nmsf6 > use exploit/multi/handler\nmsf6 exploit(multi/handler) > set PAYLOAD linux/x64/shell_reverse_tcp\nmsf6 exploit(multi/handler) > set LHOST 10.0.0.5\nmsf6 exploit(multi/handler) > set LPORT 4444\nmsf6 exploit(multi/handler) > exploit -j\n\n# Search and inspect modules safely\nmsf6 > search type:exploit name:vsftpd\nmsf6 > info exploit/unix/ftp/vsftpd_234_backdoor\n</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Meterpreter In-Memory Execution:</strong></p>\n"
                        "<p>Meterpreter runs completely in memory via Reflective DLL injection (on Windows) or anonymous memory mappings (on Linux), avoiding disk writes. This evasion technique highlights why modern Endpoint Detection & Response (EDR) systems monitor process memory allocations rather than relying solely on static disk signatures.</p>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Firing exploits indiscriminately without confirming target service version, risking kernel panics or crash of mission-critical services.</li>\n"
                        "  <li>Misconfiguring <code>LHOST</code> (setting it to 127.0.0.1 instead of the tester's reachable lab IP address).</li>\n"
                        "  <li>Assuming that successful payload generation automatically guarantees bypassing modern host antivirus or EDR solutions.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Only test exploits against authorized educational targets (such as CyberLab isolated virtual machines).</li>\n"
                        "  <li>Prefer manual verification or lightweight proof-of-concept scripts over automated heavy exploitation when assessing enterprise stability.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Metasploit provides a standardized framework for verifying vulnerabilities. Understanding its modular structure, "
                        "payload mechanics, and memory execution pathways is vital for offensive verification and defensive hardening."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://docs.metasploit.com/' target='_blank'>Metasploit Official Documentation</a></li>\n"
                        "  <li><a href='https://attack.mitre.org/' target='_blank'>MITRE ATT&CK Enterprise Matrix</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'In Metasploit naming conventions, what does a payload name with underscores (e.g. linux/x64/meterpreter_reverse_tcp) signify?',
                        'options': ['Staged payload', 'Stageless (single) payload', 'Auxiliary scanner', 'Encrypted TLS wrapper'],
                        'correct_idx': 1,
                        'explanation': 'Payloads with an underscore (meterpreter_reverse_tcp) are stageless (singles); payloads with a slash (meterpreter/reverse_tcp) are staged.'
                    }
                },
                {
                    'title': 'Password Cracking Theory, Hashcat & John the Ripper',
                    'short_desc': 'Explore cryptographic hash collisions, salt mechanisms, dictionary attacks, rule-based mutations, and GPU acceleration.',
                    'duration_mins': 40,
                    'difficulty': 'intermediate',
                    'type': 'code',
                    'attached_lab_slug': 'password-lab',
                    'learning_objectives': (
                        "Understand one-way cryptographic hash functions (MD5, SHA-1, SHA-256, bcrypt, argon2).\n"
                        "Explain how salts and work factors prevent precomputed rainbow table attacks.\n"
                        "Operate John the Ripper and Hashcat with custom wordlists and mutation rules.\n"
                        "Design robust corporate password policies and multi-factor authentication requirements."
                    ),
                    'section_intro': (
                        "Passphrases and credentials remain prime targets for unauthorized access. When password databases are leaked, "
                        "threat actors attempt offline cracking. Understanding offline recovery techniques allows security teams to audit password strength and enforce defensive cryptography."
                    ),
                    'section_explanation': (
                        "<h3>Hash Function Weaknesses vs. Modern Key Derivation</h3>\n"
                        "<p>Standard hashing algorithms (MD5, SHA-256) were designed for rapid cryptographic verification, making them catastrophic for passwords because modern GPUs can compute billions of SHA-256 hashes per second.</p>\n"
                        "<table class='table-dark'>\n"
                        "  <thead><tr><th>Algorithm</th><th>Security Assessment</th><th>Recommendation</th></tr></thead>\n"
                        "  <tbody>\n"
                        "    <tr><td><strong>MD5 / NTLM / SHA-1</strong></td><td>Broken, trivially crackable via GPU</td><td>Prohibited for password storage</td></tr>\n"
                        "    <tr><td><strong>SHA-256 / SHA-512 (unsalted)</strong></td><td>Vulnerable to rainbow tables & fast cracking</td><td>Prohibited for password storage</td></tr>\n"
                        "    <tr><td><strong>bcrypt (cost 12+)</strong></td><td>Adaptive, memory-hardened work factor</td><td>Recommended standard</td></tr>\n"
                        "    <tr><td><strong>Argon2id</strong></td><td>Winner of Password Hashing Competition; resistant to GPU/ASIC</td><td>Modern best practice</td></tr>\n"
                        "  </tbody>\n"
                        "</table>\n"
                        "<h3>Attack Methodologies</h3>\n"
                        "<ul>\n"
                        "  <li><strong>Dictionary Attack:</strong> Tests lists of known passwords (e.g., rockyou.txt).</li>\n"
                        "  <li><strong>Rule-Based Mutation:</strong> Applies rules to dictionary words (capitalization, leetspeak, appending years: <code>Password -> P@ssw0rd2026!</code>).</li>\n"
                        "  <li><strong>Mask Attack:</strong> Brute-forces specific character subsets (e.g., lowercase + uppercase + 2 digits).</li>\n"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-bash\"># 1. Identify hash type using hashid\nhashid -m \"$2b$12$e8Y9z7Wq6m...\"\n\n# 2. Audit a password dump using John the Ripper\njohn --wordlist=/usr/share/wordlists/rockyou.txt hashes.txt\njohn --show hashes.txt\n\n# 3. Fast GPU audit using Hashcat (Mode 0: MD5, Mode 1000: NTLM, Mode 3200: bcrypt)\nhashcat -m 1000 -a 0 ntlm_hashes.txt /usr/share/wordlists/rockyou.txt -r /usr/share/hashcat/rules/best64.rule\n\n# 4. Benchmark GPU hash throughput\nhashcat -b -m 1000</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Testing Password Resistance in CyberLab:</strong></p>\n"
                        "<ol>\n"
                        "  <li>Navigate to the hands-on <strong>Password Security Lab</strong>.</li>\n"
                        "  <li>Compare the cracking time of unsalted MD5 vs. properly salted Argon2 hashes.</li>\n"
                        "  <li>Observe how adding a salt ensures that two users with identical passwords (e.g., <code>Summer2026!</code>) produce completely different hash outputs.</li>\n"
                        "</ol>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Using fast hashes like SHA-256 for user credentials instead of dedicated slow key derivation functions like bcrypt or Argon2.</li>\n"
                        "  <li>Using a static global salt (pepper only) instead of a unique cryptographic salt per user.</li>\n"
                        "  <li>Enforcing arbitrary 90-day password expiration rules that encourage users to adopt predictable pattern increments.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Always store credentials using Argon2id or bcrypt with high work factors.</li>\n"
                        "  <li>Check new passwords against the HaveIBeenPwned breached password database upon registration.</li>\n"
                        "  <li>Enforce hardware token Multi-Factor Authentication (FIDO2 / WebAuthn) to negate the impact of credential theft.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Password cracking audits reveal the fragility of simple passwords and legacy cryptographic hashes. "
                        "Organizations must transition to salted, memory-hard algorithms like Argon2id and implement MFA."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://hashcat.net/hashcat/' target='_blank'>Hashcat Advanced Password Recovery</a></li>\n"
                        "  <li><a href='https://pages.nist.gov/800-63-3/sp800-63b.html' target='_blank'>NIST SP 800-63B: Digital Identity Guidelines – Authentication and Lifecycle</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'Why is raw SHA-256 considered unsuitable for storing user passwords compared to bcrypt or Argon2?',
                        'options': ['SHA-256 has been mathematically broken', 'SHA-256 is too fast, enabling billions of guesses per second on GPUs', 'SHA-256 can only hash numeric passwords', 'SHA-256 produces output that is reversible'],
                        'correct_idx': 1,
                        'explanation': 'SHA-256 is designed for speed in file and data integrity. Because it is computationally inexpensive, GPUs can calculate billions of SHA-256 hashes per second, making offline cracking trivial.'
                    }
                }
            ]
        },
        {
            'title': 'Module 3: Post-Exploitation & Remediation Reporting',
            'description': 'Lateral movement concepts, privilege triage, technical remediation documentation, and executive risk matrices.',
            'sort_order': 3,
            'lessons': [
                {
                    'title': 'Post-Exploitation Fundamentals, Privilege Triage & Lateral Movement',
                    'short_desc': 'Understand the MITRE ATT&CK lifecycle after initial access: situational awareness, credential harvesting, and lateral movement.',
                    'duration_mins': 40,
                    'difficulty': 'intermediate',
                    'type': 'text',
                    'learning_objectives': (
                        "Describe the purpose of post-exploitation in assessing true organizational business impact.\n"
                        "Perform host-based situational awareness queries (whoami, id, netstat, routing tables).\n"
                        "Understand pivoting and port forwarding techniques across segmented network zones.\n"
                        "Identify indicators of compromise (IoCs) generated during penetration testing."
                    ),
                    'section_intro': (
                        "Gaining initial low-privilege access is rarely the end of an assessment. The critical question for leadership is: "
                        "<em>Can an attacker who compromises a single workstation pivot into the core banking or customer database?</em> "
                        "Post-exploitation answers this question safely."
                    ),
                    'section_explanation': (
                        "<h3>Host Situational Awareness</h3>\n"
                        "<p>Upon landing on a target host, the assessor must establish basic situational awareness without triggering defensive alerts:</p>\n"
                        "<ul>\n"
                        "  <li><strong>Identity:</strong> <code>whoami /all</code> (Windows) or <code>id</code> (Linux). Determine assigned tokens and group memberships.</li>\n"
                        "  <li><strong>Network Context:</strong> <code>ipconfig /all</code>, <code>arp -a</code>, <code>route print</code>, <code>ss -tuln</code>.</li>\n"
                        "  <li><strong>Defensive Software:</strong> Determine if antivirus, Sysmon, or EDR sensors are actively inspecting processes.</li>\n"
                        "</ul>\n"
                        "<h3>Pivoting and Tunneling</h3>\n"
                        "<p><strong>Pivoting</strong> is using a compromised dual-homed system to route traffic into an otherwise unreachable internal network segment. "
                        "Techniques include SSH dynamic port forwarding (SOCKS proxy) and Chisel tunnels.</p>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-bash\"># 1. SSH Dynamic SOCKS Proxy Pivot\nssh -D 1080 -N -f student@192.168.1.100\n\n# 2. Route tools through the internal pivot using proxychains\nproxychains nmap -sT -Pn -p 80,443,3306 10.10.10.0/24\n\n# 3. Inspect Linux environment for credentials and mounted drives\nenv\ncat /etc/fstab\nfind /var/www -type f -name \"*.env\" -o -name \"wp-config.php\" 2>/dev/null</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Simulating Privilege Escalation Safely:</strong></p>\n"
                        "<ol>\n"
                        "  <li>Identify misconfigured SUID binaries or sudo rules (<code>sudo -l</code>).</li>\n"
                        "  <li>Document the exact proof of concept (e.g., verifying that a non-root user can read <code>/etc/shadow</code>) without altering sensitive system files.</li>\n"
                        "  <li>Clean up any temporary test artifacts immediately after capturing evidence.</li>\n"
                        "</ol>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Leaving backdoor accounts or modified registry keys behind on client systems after testing completes.</li>\n"
                        "  <li>Accessing or copying actual sensitive personal customer data (PII) rather than taking a screenshot of non-sensitive proof files.</li>\n"
                        "  <li>Overlooking network noise when pivoting, which can crash low-bandwidth internal switches.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Maintain a detailed cleanup log tracking every file created, modified, or executed during the assessment.</li>\n"
                        "  <li>Adhere strictly to the Principle of Least Privilege when demonstrating lateral movement.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Post-exploitation validates the defense-in-depth posture of internal networks. "
                        "Demonstrating pivot paths and lateral movement risk helps organizations build robust internal segmentation and monitoring."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://attack.mitre.org/tactics/TA0008/' target='_blank'>MITRE ATT&CK: Lateral Movement Tactic</a></li>\n"
                        "  <li><a href='https://gtfobins.github.io/' target='_blank'>GTFOBins: Unix Binaries Privilege Escalation</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'What tool is commonly paired with SSH dynamic port forwarding (-D 1080) to route command-line security tools through a SOCKS proxy?',
                        'options': ['proxychains', 'tcpdump', 'wireshark', 'hashcat'],
                        'correct_idx': 0,
                        'explanation': 'proxychains intercepts network socket calls made by command-line applications and directs them through SOCKS4/5 or HTTP proxies.'
                    }
                },
                {
                    'title': 'Technical Documentation & Executive Risk Reporting',
                    'short_desc': 'Author professional penetration test deliverables: executive summaries, risk matrices, reproducible findings, and remediation guidance.',
                    'duration_mins': 45,
                    'difficulty': 'intermediate',
                    'type': 'text',
                    'learning_objectives': (
                        "Structure an industry-standard penetration test report for technical and executive audiences.\n"
                        "Write clear, non-technical Executive Summaries connecting technical findings to business risk.\n"
                        "Draft reproducible technical findings with evidence, CVSS scores, and precise remediation steps.\n"
                        "Facilitate constructive debrief meetings with engineering and leadership stakeholders."
                    ),
                    'section_intro': (
                        "The report is the single tangible product of a penetration test. The most sophisticated technical exploit is "
                        "worthless to an organization if the findings are poorly communicated, ambiguous, or lacking actionable remediation guidance."
                    ),
                    'section_explanation': (
                        "<h3>Structure of a Professional Penetration Test Report</h3>\n"
                        "<ol>\n"
                        "  <li><strong>Executive Summary:</strong> High-level business overview written for C-level leadership (CEO, CFO, CISO). Summarizes overall security posture, key risks to revenue/reputation, and strategic investments needed.</li>\n"
                        "  <li><strong>Scope and Methodology:</strong> Details targets, assessment dates, testing types, and exclusions.</li>\n"
                        "  <li><strong>Findings Summary Matrix:</strong> Visual summary table listing all vulnerabilities sorted by severity (Critical, High, Medium, Low, Informational).</li>\n"
                        "  <li><strong>Detailed Technical Findings:</strong> The core section for developers and system administrators. Each finding must contain:\n"
                        "    <ul>\n"
                        "      <li>Title & Severity (CVSS v3.1 score & vector)</li>\n"
                        "      <li>Affected Systems & Endpoints</li>\n"
                        "      <li>Vulnerability Description & Root Cause</li>\n"
                        "      <li>Step-by-Step Proof of Concept (PoC) with screenshots</li>\n"
                        "      <li>Business Impact Analysis</li>\n"
                        "      <li>Actionable Remediation Guidance & Code Examples</li>\n"
                        "      <li>References (CWE, OWASP, Vendor Advisories)</li>\n"
                        "    </ul>\n"
                        "  </li>\n"
                        "  <li><strong>Appendices:</strong> Scan data logs, clean-up verification, and tools inventory.</li>\n"
                        "</ol>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-markdown\">### Finding SEC-01: Remote Code Execution via Insecure File Upload\n"
                        "**Severity:** Critical (CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:H/A:H - 9.9)\n"
                        "**Vulnerability Class:** CWE-434: Unrestricted Upload of File with Dangerous Type\n"
                        "**Affected Component:** `https://portal.acme-corp.et/profile/avatar/upload`\n\n"
                        "#### Summary\n"
                        "The profile avatar upload endpoint fails to validate file extensions on the server side.\n"
                        "An authenticated user can upload a PHP web shell script and execute arbitrary commands\n"
                        "with the privileges of the `www-data` system account.\n\n"
                        "#### Proof of Concept\n"
                        "1. Send the following HTTP request:\n"
                        "   `POST /profile/avatar/upload HTTP/1.1`\n"
                        "   `Content-Disposition: form-data; name=\"avatar\"; filename=\"shell.php\"`\n"
                        "2. Access the uploaded file at `https://portal.acme-corp.et/media/avatars/shell.php?cmd=id`\n"
                        "3. Response: `uid=33(www-data) gid=33(www-data) groups=33(www-data)`\n\n"
                        "#### Remediation\n"
                        "1. Enforce strict server-side extension whitelisting (`.jpg`, `.png`, `.webp` only).\n"
                        "2. Store user-uploaded files outside the web root or on dedicated S3 object storage.\n"
                        "3. Disable script execution permissions on the upload directory (`noexec` mount option).</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Executive Communication Best Practice:</strong></p>\n"
                        "<p>When presenting to the board of directors, avoid jargon like <em>'reflected XSS through DOM manipulation'</em>. "
                        "Translate technical reality into business context: <em>'An attacker can impersonate company executives and approve unauthorized financial transactions without access to corporate email.'</em></p>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Copy-pasting unedited automated vulnerability scanner outputs into the report.</li>\n"
                        "  <li>Failing to provide clear, actionable remediation guidance tailored to the client's technology stack.</li>\n"
                        "  <li>Overlooking client confidentiality by failing to securely encrypt report documents before transmission.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Encrypt all final deliverables using client-approved PGP keys or password-protected archives with out-of-band key exchange.</li>\n"
                        "  <li>Offer a re-testing window (e.g., 30–60 days later) to verify and sign off on remediated findings.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "High-impact reporting bridges the gap between offensive testing and defensive engineering. "
                        "Clear findings, reproducible proofs of concept, and prioritized remediation empower organizations to systematically eliminate security flaws."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://github.com/juliocesarfort/public-pentesting-reports' target='_blank'>Curated Collection of Public Penetration Test Reports</a></li>\n"
                        "  <li><a href='https://owasp.org/www-project-web-security-testing-guide/' target='_blank'>OWASP Web Security Testing Guide (WSTG) Reporting Guidelines</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'Which section of a penetration testing report is specifically designed for C-level leadership (CEO, CFO, CISO) without deep technical jargon?',
                        'options': ['Executive Summary', 'Raw Nmap Output Appendix', 'Disassembly Analysis', 'Port Scanning Matrix'],
                        'correct_idx': 0,
                        'explanation': 'The Executive Summary translates technical findings into business risk, organizational impact, and strategic remediation recommendations for executive leadership.'
                    }
                }
            ]
        }
    ]
}

COURSE_6_DATA = {
    'slug': 'network-security',
    'title': 'Network Security',
    'category_slug': 'network-security',
    'difficulty': 'intermediate',
    'duration_hours': 12.0,
    'short_desc': 'Defend modern enterprise network architectures with deep packet inspection, IDS/IPS (Snort/Suricata), next-gen firewalls, VPN tunnels, and wireless defenses.',
    'description': (
        'Network Security equips students with the defensive engineering skills required to design, deploy, and monitor '
        'secure enterprise networks. Learners explore defense-in-depth architecture, packet analysis using Wireshark and tcpdump, '
        'signature-based intrusion detection with Snort, stateful firewall policies, IPsec/WireGuard VPN tunneling, and DDoS mitigation strategies.'
    ),
    'modules': [
        {
            'title': 'Module 1: Network Defense Architecture & Packet Inspection',
            'description': 'Defense-in-depth, perimeter segmentation, packet capture, and intrusion detection systems.',
            'sort_order': 1,
            'lessons': [
                {
                    'title': 'Defense-in-Depth, Network Segmentation & DMZ Architecture',
                    'short_desc': 'Design layered network perimeters, Demilitarized Zones (DMZs), microsegmentation, and zero-trust network boundaries.',
                    'duration_mins': 35,
                    'difficulty': 'intermediate',
                    'type': 'text',
                    'learning_objectives': (
                        "Explain the concept and philosophy of defense-in-depth in enterprise network engineering.\n"
                        "Design three-tier network architectures utilizing Demilitarized Zones (DMZs).\n"
                        "Implement VLAN-based network segmentation and Access Control Lists (ACLs).\n"
                        "Compare legacy perimeter-based security models with modern Zero Trust Network Architecture (ZTNA)."
                    ),
                    'section_intro': (
                        "Relying on a single perimeter firewall to protect an entire enterprise is obsolete. "
                        "Once an attacker breaches the perimeter, an unsegmented network allows unrestricted lateral movement. "
                        "Defense-in-depth and network segmentation compartmentalize assets so that a breach in one zone does not compromise the whole organization."
                    ),
                    'section_explanation': (
                        "<h3>The Three-Tier Architecture & DMZ</h3>\n"
                        "<p>A <strong>Demilitarized Zone (DMZ)</strong> is a neutral network segment positioned between an untrusted public network (the Internet) and a private corporate intranet:</p>\n"
                        "<ul>\n"
                        "  <li><strong>Internet-Facing Tier (DMZ):</strong> Hosts publicly accessible services (reverse proxies, web servers, external mail relays). If compromised, firewall rules prevent DMZ servers from initiating connections into the internal database zone.</li>\n"
                        "  <li><strong>Application Tier:</strong> Processes business logic and connects securely between the DMZ and database.</li>\n"
                        "  <li><strong>Database / Data Tier:</strong> Houses core relational databases, customer PII, and financial ledgers. Isolated completely from direct Internet routing.</li>\n"
                        "</ul>\n"
                        "<h3>Microsegmentation and Zero Trust</h3>\n"
                        "<p>Zero Trust operates under the doctrine: <em>'Never trust, always verify.'</em> Rather than granting broad trust to any device inside the internal network, every access request is authenticated, authorized, and encrypted based on device identity, posture, and user context.</p>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-text\">+---------------------------------------------------------+\n"
                        "|                     Public Internet                     |\n"
                        "+----------------------------+----------------------------+\n"
                        "                             |\n"
                        "                     [Outer Firewall]\n"
                        "                             |\n"
                        "            +----------------+----------------+\n"
                        "            |  DMZ (Public Web / Reverse Proxy) |\n"
                        "            |  IP: 192.168.10.0/24             |\n"
                        "            +----------------+----------------+\n"
                        "                             |\n"
                        "                     [Inner Firewall]\n"
                        "                             |\n"
                        "            +----------------+----------------+\n"
                        "            |  Internal App & Database Tier   |\n"
                        "            |  IP: 10.0.50.0/24 (No Direct In) |\n"
                        "            +---------------------------------+</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Enforcing Segregation with Linux iptables/nftables:</strong></p>\n"
                        "<pre><code class=\"language-bash\"># Allow DMZ web server (192.168.10.15) to connect only to internal database port 3306\niptables -A FORWARD -s 192.168.10.15 -d 10.0.50.20 -p tcp --dport 3306 -j ACCEPT\n\n# Drop all other traffic originating from DMZ into internal zone\niptables -A FORWARD -s 192.168.10.0/24 -d 10.0.50.0/24 -j DROP</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Allowing DMZ web servers to initiate outbound connections into internal Active Directory domain controllers.</li>\n"
                        "  <li>Using a single flat VLAN for workstations, printers, VoIP phones, and production servers.</li>\n"
                        "  <li>Failing to segment management interfaces (iLO, IPMI, SSH console) onto an isolated out-of-band management network.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Follow the Principle of Least Privilege: all inter-zone firewall traffic should be explicitly denied by default (Default Deny).</li>\n"
                        "  <li>Enforce 802.1Q VLAN tagging and restrict switch trunk ports to prevent VLAN hopping attacks.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Defense-in-depth and DMZ architecture establish multiple defensive containment layers. "
                        "Effective segmentation prevents attackers who breach edge servers from moving freely into internal database assets."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://csrc.nist.gov/publications/detail/sp/800-207/final' target='_blank'>NIST SP 800-207: Zero Trust Architecture</a></li>\n"
                        "  <li><a href='https://www.cisco.com/c/en/us/solutions/enterprise-networks/what-is-network-segmentation.html' target='_blank'>Cisco Network Segmentation Architecture Guide</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'What is the primary architectural purpose of a Demilitarized Zone (DMZ)?',
                        'options': ['To host internal database records', 'To isolate public-facing services from the private internal network', 'To bypass firewall inspection for faster downloads', 'To provide wireless guest internet without authentication'],
                        'correct_idx': 1,
                        'explanation': 'A DMZ isolates public-facing servers so that if an external server is compromised, the attacker cannot directly access internal network assets.'
                    }
                },
                {
                    'title': 'Packet Capture & Protocol Inspection with Wireshark & tcpdump',
                    'short_desc': 'Analyze raw packet streams, dissect protocol headers, write BPF capture filters, and follow TCP streams.',
                    'duration_mins': 45,
                    'difficulty': 'intermediate',
                    'type': 'code',
                    'attached_lab_slug': 'network-security-lab',
                    'learning_objectives': (
                        "Capture raw network traffic from Linux terminal consoles using tcpdump.\n"
                        "Formulate Berkeley Packet Filters (BPF) to isolate targeted protocol exchanges.\n"
                        "Analyze captured PCAP files using Wireshark display filters.\n"
                        "Reconstruct TCP sessions, identify cleartext credentials, and inspect TLS handshakes."
                    ),
                    'section_intro': (
                        "Packets do not lie. When diagnosing anomalous network behavior or investigating an active security incident, "
                        "packet analysis provides undeniable ground truth about what transpired across the wire."
                    ),
                    'section_explanation': (
                        "<h3>Packet Capture Tools: tcpdump vs. Wireshark</h3>\n"
                        "<ul>\n"
                        "  <li><strong>tcpdump:</strong> Lightweight command-line packet analyzer present on virtually every Linux distribution. Ideal for capturing traffic on headless production servers without GUI overhead.</li>\n"
                        "  <li><strong>Wireshark:</strong> Advanced graphical packet inspection tool. Features deep protocol decoders, graphical stream following, bandwidth graphing, and security flow analysis.</li>\n"
                        "</ul>\n"
                        "<h3>Filtering Taxonomies</h3>\n"
                        "<p>There are two distinct filter types:</p>\n"
                        "<ul>\n"
                        "  <li><strong>Capture Filters (BPF):</strong> Applied at the kernel socket level before packets are saved to disk. Reduces CPU and storage load during high-throughput captures (e.g., <code>tcp port 80 and not host 10.0.0.1</code>).</li>\n"
                        "  <li><strong>Display Filters (Wireshark post-capture):</strong> Evaluated dynamically when browsing a saved PCAP file (e.g., <code>http.request.method == \"POST\" || ip.addr == 192.168.1.5</code>).</li>\n"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-bash\"># 1. Capture 100 packets on eth0 on port 80 or 443 and save to pcap\nsudo tcpdump -i eth0 -nn -c 100 'tcp port 80 or tcp port 443' -w web_traffic.pcap\n\n# 2. Capture and print ASCII contents of HTTP traffic in real time\nsudo tcpdump -i eth0 -A -s 0 'tcp port 80 and (((ip[2:2] - ((ip[0]&0xf)<<2)) - ((tcp[12:1]>>4)<<2)) != 0)'\n\n# 3. Wireshark Display Filter Expressions\n# Find all failed HTTP logins (401 or 403)\nhttp.response.code in {401, 403}\n\n# Filter for SYN packets with no ACK (potential port scan)\ntcp.flags.syn == 1 && tcp.flags.ack == 0\n\n# Find DNS queries for suspicious high-entropy subdomains\ndns.flags.response == 0 && dns.qry.name contains \"c2\"</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Analyzing a Cleartext Credential Leak in Wireshark:</strong></p>\n"
                        "<ol>\n"
                        "  <li>Open PCAP file in Wireshark.</li>\n"
                        "  <li>Apply display filter: <code>http.request.method == \"POST\"</code>.</li>\n"
                        "  <li>Right-click on the resulting HTTP packet and select <strong>Follow > TCP Stream</strong>.</li>\n"
                        "  <li>Observe raw credentials sent across unencrypted HTTP: <code>username=admin&password=SuperSecret123!</code>. This demonstration visually reinforces why HTTPS/TLS is mandatory for all web communications.</li>\n"
                        "</ol>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Running packet captures without capture filters on Gigabit uplinks, exhausting disk space within minutes.</li>\n"
                        "  <li>Confusing Wireshark display filter syntax with Berkeley Packet Filter (BPF) capture syntax.</li>\n"
                        "  <li>Attempting to capture switched network traffic without configuring port mirroring (SPAN port) or a network TAP.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Capture on the server closest to the suspected source to avoid missing local retransmissions or drops.</li>\n"
                        "  <li>Always use <code>-nn</code> with tcpdump to prevent DNS and port name resolution delays during live capture.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Packet capture provides unfiltered visibility into network traffic. Mastering tcpdump BPF filters "
                        "and Wireshark protocol dissectors allows defenders to detect intrusions, troubleshoot connectivity, and analyze malware communications."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://www.wireshark.org/docs/' target='_blank'>Wireshark User's Guide</a></li>\n"
                        "  <li><a href='https://www.tcpdump.org/manpages/pcap-filter.7.html' target='_blank'>Berkeley Packet Filter (BPF) Specification</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'What type of filter is evaluated by the kernel before writing packets to disk during a tcpdump capture?',
                        'options': ['Wireshark Display Filter', 'Berkeley Packet Filter (BPF)', 'CSS Selector', 'RegEx String Filter'],
                        'correct_idx': 1,
                        'explanation': 'tcpdump uses Berkeley Packet Filters (BPF) evaluated at the socket level to discard irrelevant packets before copying them into user space.'
                    }
                },
                {
                    'title': 'Signature-Based Intrusion Detection with Snort & Suricata',
                    'short_desc': 'Deploy Network Intrusion Detection Systems (NIDS), dissect Snort rule syntax, and detect port scans and malware beacons.',
                    'duration_mins': 40,
                    'difficulty': 'intermediate',
                    'type': 'code',
                    'learning_objectives': (
                        "Distinguish between Intrusion Detection Systems (IDS) and Intrusion Prevention Systems (IPS).\n"
                        "Understand signature-based vs. anomaly-based intrusion detection methodologies.\n"
                        "Dissect the structure of Snort/Suricata rules (headers, options, content, classtype, sid).\n"
                        "Write custom detection rules for malicious HTTP user-agents and SQL injection attempts."
                    ),
                    'section_intro': (
                        "Network Intrusion Detection Systems (NIDS) function as automated security sensors across the corporate network. "
                        "By continuously matching traffic against known threat signatures, NIDS alert security analysts to unauthorized scans, "
                        "malware command-and-control (C2) beacons, and active exploits."
                    ),
                    'section_explanation': (
                        "<h3>IDS vs. IPS</h3>\n"
                        "<ul>\n"
                        "  <li><strong>NIDS (Passive):</strong> Connected via a switch SPAN/mirror port. Monitors a copy of network traffic and generates alerts without impacting live traffic flow. If an attack occurs, it cannot actively terminate the packets inline.</li>\n"
                        "  <li><strong>NIPS (Inline):</strong> Placed directly in the network transmission path (inline). Can actively drop malicious packets, terminate TCP connections via RST, or dynamically reconfigure firewalls. Introduces latency risk if overloaded.</li>\n"
                        "</ul>\n"
                        "<h3>Anatomy of a Snort Rule</h3>\n"
                        "<p>A Snort rule consists of two main parts: the <strong>Rule Header</strong> and the <strong>Rule Options</strong>:</p>\n"
                        "<pre><code>action protocol src_ip src_port -> dst_ip dst_port (rule_options)</code></pre>\n"
                        "<ul>\n"
                        "  <li><code>alert</code>: Action taken when rule matches (alert, log, drop, reject).</li>\n"
                        "  <li><code>tcp $EXTERNAL_NET any -> $HTTP_SERVERS 80</code>: Traffic direction and endpoints.</li>\n"
                        "  <li><code>content:\"/etc/passwd\"</code>: Byte sequence pattern match.</li>\n"
                        "  <li><code>sid:1000001</code>: Unique Snort Identifier (custom rules start at 1,000,000+).</li>\n"
                        "  <li><code>rev:1</code>: Rule revision number.</li>\n"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-text\"># 1. Detect SQL Injection attempt in HTTP URI\nalert tcp $EXTERNAL_NET any -> $HTTP_SERVERS $HTTP_PORTS (\n    msg:\"CYBERLAB SQLi - UNION SELECT Detected\";\n    flow:to_server,established;\n    http_uri;\n    content:\"UNION\",nocase;\n    content:\"SELECT\",nocase,distance:0;\n    classtype:web-application-attack;\n    sid:1000002;\n    rev:1;\n)\n\n# 2. Detect Nmap default SYN scan flags\nalert tcp $EXTERNAL_NET any -> $HOME_NET any (\n    msg:\"CYBERLAB SCAN - Potential Nmap SYN Scan\";\n    flags:S,12;\n    threshold:type both,track by_src,count 20,seconds 10;\n    classtype:attempted-recon;\n    sid:1000003;\n    rev:1;\n)</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Testing Rules with Snort/Suricata:</strong></p>\n"
                        "<ol>\n"
                        "  <li>Place custom rule into <code>/etc/snort/rules/local.rules</code>.</li>\n"
                        "  <li>Validate syntax: <code>snort -T -c /etc/snort/snort.conf</code>.</li>\n"
                        "  <li>Test against a sample PCAP: <code>snort -r attack.pcap -c /etc/snort/snort.conf -A console</code>.</li>\n"
                        "  <li>Verify alert triggers with correct metadata and timestamp.</li>\n"
                        "</ol>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Writing overly broad rules (e.g., matching common strings without specifying protocol or port), causing alert fatigue and false positives.</li>\n"
                        "  <li>Neglecting rule thresholding or rate-limiting, allowing a simple port scan to generate millions of log entries.</li>\n"
                        "  <li>Forgetting that encrypted TLS traffic cannot be inspected by traditional NIDS without SSL/TLS decryption mirrors.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Always specify <code>flow:established</code> for TCP application-layer inspections to ignore initial SYN handshake noise.</li>\n"
                        "  <li>Regularly update community and commercial threat feeds (e.g., Emerging Threats ruleset).</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Intrusion detection systems analyze traffic flows against signature patterns. "
                        "Writing precise rules with protocol constraints and thresholding allows defenders to rapidly detect threats while minimizing false alarms."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://www.snort.org/documents' target='_blank'>Snort Official Rule Writing Documentation</a></li>\n"
                        "  <li><a href='https://suricata.io/' target='_blank'>Suricata High-Performance NIDS/IPS Engine</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'What is the main operational difference between an inline NIPS and a passive NIDS connected to a SPAN port?',
                        'options': ['An inline NIPS can actively drop malicious packets; a passive NIDS only observes copies', 'A passive NIDS can modify packet contents; a NIPS cannot', 'NIPS can only inspect UDP traffic', 'NIDS requires root privileges while NIPS does not'],
                        'correct_idx': 0,
                        'explanation': 'An inline NIPS sits in the direct packet transmission path and can actively block or drop malicious traffic; a passive NIDS receives mirrored copies and generates alerts.'
                    }
                }
            ]
        },
        {
            'title': 'Module 2: Perimeter Protection & Encryption Tunnels',
            'description': 'Firewall architectures, Next-Generation Firewalls (NGFW), VPN protocols, and MitM defenses.',
            'sort_order': 2,
            'lessons': [
                {
                    'title': 'Stateful Inspection Firewalls vs. Next-Generation Firewalls (NGFW)',
                    'short_desc': 'Evaluate packet-filtering, stateful tracking, application-layer inspection (L7), and SSL/TLS deep packet inspection.',
                    'duration_mins': 40,
                    'difficulty': 'intermediate',
                    'type': 'text',
                    'learning_objectives': (
                        "Differentiate between stateless packet filters, stateful inspection firewalls, and Next-Generation Firewalls (NGFW).\n"
                        "Understand state table tracking for TCP, UDP, and ICMP connections.\n"
                        "Explain Layer 7 application identification (App-ID) and deep packet inspection (DPI).\n"
                        "Analyze challenges and methods of SSL/TLS forward proxy inspection."
                    ),
                    'section_intro': (
                        "Firewalls are the foundation of perimeter network security. As adversaries began tunneling malicious traffic "
                        "over standard open ports like 80 and 443, traditional port-based firewalls became insufficient, driving the evolution toward Next-Generation Firewalls."
                    ),
                    'section_explanation': (
                        "<h3>Generational Evolution of Firewalls</h3>\n"
                        "<ul>\n"
                        "  <li><strong>Packet Filtering (Layer 3/4 Stateless):</strong> Inspects individual packets independently against static ACLs (source IP, dest IP, port). Cannot determine if a packet is part of an existing valid connection.</li>\n"
                        "  <li><strong>Stateful Inspection (Layer 4):</strong> Tracks connection states (<code>NEW</code>, <code>ESTABLISHED</code>, <code>RELATED</code>) in an in-memory state table. Automatically allows inbound reply packets for established outbound connections.</li>\n"
                        "  <li><strong>Next-Generation Firewall (NGFW, Layer 7):</strong> Deep packet inspection capable of identifying the actual application regardless of port (e.g., distinguishing BitTorrent or Facebook traffic running over port 443). Integrates intrusion prevention (IPS), malware sandboxing, and SSL/TLS decryption.</li>\n"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-bash\"># 1. Stateful Linux firewall policy with iptables\n# Allow established connections (crucial for stateful behavior)\niptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT\n\n# Allow loopback interface\niptables -A INPUT -i lo -j ACCEPT\n\n# Allow inbound SSH only from admin management subnet\niptables -A INPUT -p tcp -s 10.0.10.0/24 --dport 22 -m conntrack --ctstate NEW -j ACCEPT\n\n# Drop all other inbound traffic\niptables -P INPUT DROP\niptables -P FORWARD DROP</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Inspecting the Linux Connection State Table:</strong></p>\n"
                        "<pre><code class=\"language-bash\">sudo conntrack -L\n"
                        "# Output:\n"
                        "# tcp 6 431999 ESTABLISHED src=192.168.1.50 dst=10.0.0.1 sport=54322 dport=443 [ASSURED] mark=0 use=1</code></pre>\n"
                        "<p>This live table confirms how the firewall tracks bidirectional state, timeouts, and NAT translations.</p>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Relying solely on port-based rules (e.g., assuming allowing port 443 only permits benign web browsing).</li>\n"
                        "  <li>Deploying NGFW TLS inspection without distributing the firewall's root CA certificate to client machines, generating browser certificate warning errors.</li>\n"
                        "  <li>Placing overly complex regex rules at the top of the firewall rule evaluation chain, degrading throughput.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Place the most specific, frequently matched rules at the top of firewall rule sets.</li>\n"
                        "  <li>Enforce default-deny policies on both ingress and egress perimeters.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Modern enterprise defense requires stateful tracking and Layer 7 application awareness. "
                        "NGFWs provide deep visibility into application protocols, preventing evasion through port tunneling."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://wiki.nftables.org/' target='_blank'>nftables Official Wiki (Modern Linux Packet Filtering)</a></li>\n"
                        "  <li><a href='https://www.paloaltonetworks.com/cyberpedia/what-is-a-next-generation-firewall' target='_blank'>Palo Alto Networks: What is a Next-Generation Firewall?</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'What capability distinguishes a Next-Generation Firewall (NGFW) from a legacy stateful inspection firewall?',
                        'options': ['Support for Ethernet cables', 'Layer 7 application identification and integrated IPS/DPI', 'Inability to inspect IP addresses', 'Exclusively wireless operation'],
                        'correct_idx': 1,
                        'explanation': 'NGFWs operate up to Layer 7, performing deep packet inspection to identify applications and threats regardless of port, and integrating IPS and threat intelligence.'
                    }
                },
                {
                    'title': 'Virtual Private Networks (VPNs): IPsec, OpenVPN & WireGuard',
                    'short_desc': 'Implement secure tunneling architectures: site-to-site vs. remote access, IKEv2/IPsec phases, and modern WireGuard cryptography.',
                    'duration_mins': 45,
                    'difficulty': 'intermediate',
                    'type': 'code',
                    'learning_objectives': (
                        "Compare Site-to-Site and Remote Access VPN architectures.\n"
                        "Explain IPsec protocols: Authentication Header (AH) vs. Encapsulating Security Payload (ESP).\n"
                        "Understand Internet Key Exchange (IKEv1 vs. IKEv2) phases.\n"
                        "Configure modern high-performance WireGuard tunnels using public-key cryptography."
                    ),
                    'section_intro': (
                        "Virtual Private Networks (VPNs) extend a private network across untrusted public communications channels. "
                        "By encapsulating and encrypting network packets, VPNs guarantee confidentiality, integrity, and replay protection "
                        "between distributed branches and remote workers."
                    ),
                    'section_explanation': (
                        "<h3>VPN Architecture Comparison</h3>\n"
                        "<table class='table-dark'>\n"
                        "  <thead><tr><th>Technology</th><th>Layer</th><th>Cryptographic Primitives</th><th>Use Case</th></tr></thead>\n"
                        "  <tbody>\n"
                        "    <tr><td><strong>IPsec (IKEv2)</strong></td><td>Layer 3 (IP)</td><td>AES-GCM, Diffie-Hellman, SHA-256</td><td>Enterprise Site-to-Site branch interconnection</td></tr>\n"
                        "    <tr><td><strong>OpenVPN</strong></td><td>Layer 4 (SSL/TLS)</td><td>OpenSSL TLS ciphers</td><td>Legacy cross-platform remote client access</td></tr>\n"
                        "    <tr><td><strong>WireGuard</strong></td><td>Layer 3 (IP)</td><td>ChaCha20-Poly1305, Curve25519, BLAKE2s</td><td>Modern ultra-fast, lightweight kernel tunnels</td></tr>\n"
                        "  </tbody>\n"
                        "</table>\n"
                        "<h3>IPsec Core Protocols</h3>\n"
                        "<ul>\n"
                        "  <li><strong>ESP (Encapsulating Security Payload, IP protocol 50):</strong> Provides confidentiality (encryption), origin authentication, and anti-replay services.</li>\n"
                        "  <li><strong>AH (Authentication Header, IP protocol 51):</strong> Provides integrity and authentication, but NO encryption. Rarely used today.</li>\n"
                        "  <li><strong>Tunnel Mode vs. Transport Mode:</strong> Tunnel mode encrypts the entire original IP packet and prepends a new outer IP header (standard for gateways). Transport mode encrypts only the payload, leaving the original IP header intact.</li>\n"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-ini\"># WireGuard Configuration (/etc/wireguard/wg0.conf)\n# Server Gateway Configuration\n[Interface]\nAddress = 10.200.0.1/24\nListenPort = 51820\nPrivateKey = aGVsbG93b3JsZGZha2VrZXkxMjM0NTY3ODkwMTI=\nPostUp = iptables -A FORWARD -i %i -j ACCEPT; iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE\nPostDown = iptables -D FORWARD -i %i -j ACCEPT; iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE\n\n# Client Peer (Branch Office)\n[Peer]\nPublicKey = dGVzdHB1YmxpY2tleTEyMzQ1Njc4OTA=\nAllowedIPs = 10.200.0.2/32, 192.168.20.0/24</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Bringing Up WireGuard:</strong></p>\n"
                        "<pre><code class=\"language-bash\"># Enable and start the tunnel\nsudo wg-quick up wg0\n\n# Inspect live handshake and data transfer\nsudo wg show\n# Output:\n# interface: wg0\n#   public key: /sO...\n#   listening port: 51820\n# peer: dGV...\n#   endpoint: 196.188.42.20:51820\n#   latest handshake: 14 seconds ago\n#   transfer: 2.14 MiB received, 14.80 MiB sent</code></pre>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Using deprecated IKEv1 aggressive mode with pre-shared keys, allowing offline PSK cracking.</li>\n"
                        "  <li>Allowing Split Tunneling without endpoint security controls, allowing malware on remote laptops to bridge into corporate networks.</li>\n"
                        "  <li>Failing to account for MTU overhead (VPN headers reduce effective packet MTU below 1500 bytes, causing fragmentation).</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Standardize on modern ciphers (ChaCha20-Poly1305 or AES-256-GCM) with Perfect Forward Secrecy (PFS).</li>\n"
                        "  <li>Enforce Multi-Factor Authentication on all remote-access client VPN profiles.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "VPN protocols safeguard data in transit across public infrastructure. "
                        "Modern architectures leverage IPsec for enterprise branch tunnels and WireGuard for high-speed, secure connectivity."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://www.wireguard.com/papers/wireguard.pdf' target='_blank'>WireGuard: Next Generation Kernel Network Tunnel Whitepaper</a></li>\n"
                        "  <li><a href='https://datatracker.ietf.org/doc/html/rfc7296' target='_blank'>RFC 7296: Internet Key Exchange Protocol Version 2 (IKEv2)</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'Which IPsec protocol provides data confidentiality (encryption) in addition to origin authentication and integrity?',
                        'options': ['Authentication Header (AH)', 'Encapsulating Security Payload (ESP)', 'Internet Control Message Protocol (ICMP)', 'Address Resolution Protocol (ARP)'],
                        'correct_idx': 1,
                        'explanation': 'ESP (Encapsulating Security Payload) encrypts packet payloads to guarantee confidentiality, whereas AH only provides integrity and authentication without encryption.'
                    }
                },
                {
                    'title': 'Man-in-the-Middle (MitM) Attacks & ARP Poisoning Mitigation',
                    'short_desc': 'Examine Layer 2 spoofing attacks, gratuitous ARP cache poisoning, and deploy Dynamic ARP Inspection (DAI) and DHCP Snooping.',
                    'duration_mins': 40,
                    'difficulty': 'intermediate',
                    'type': 'code',
                    'attached_lab_slug': 'network-security-lab',
                    'learning_objectives': (
                        "Understand the stateless vulnerability of the Address Resolution Protocol (ARP).\n"
                        "Analyze the execution mechanics of ARP cache poisoning and Man-in-the-Middle (MitM) interception.\n"
                        "Configure switch security defenses: DHCP Snooping and Dynamic ARP Inspection (DAI).\n"
                        "Implement 802.1X port-based Network Access Control (NAC)."
                    ),
                    'section_intro': (
                        "Local Area Networks operate on trust at Layer 2. Because the Address Resolution Protocol (ARP) has no authentication, "
                        "any device on a local switch can claim to own any IP address, enabling Man-in-the-Middle (MitM) packet redirection and credential interception."
                    ),
                    'section_explanation': (
                        "<h3>ARP Poisoning Mechanics</h3>\n"
                        "<p>ARP translates IP addresses to physical MAC addresses. In an ARP poisoning attack:</p>\n"
                        "<ol>\n"
                        "  <li>The attacker sends forged gratuitous ARP replies to the victim: <em>'The Default Gateway (192.168.1.1) is at Attacker MAC (AA:BB:CC:11:22:33)'</em>.</li>\n"
                        "  <li>The attacker sends forged ARP replies to the gateway: <em>'The Victim IP (192.168.1.50) is at Attacker MAC (AA:BB:CC:11:22:33)'</em>.</li>\n"
                        "  <li>The victim and gateway update their ARP caches. All traffic flows through the attacker's system before being forwarded to the real destination.</li>\n"
                        "</ol>\n"
                        "<h3>Enterprise Switch Defenses</h3>\n"
                        "<ul>\n"
                        "  <li><strong>DHCP Snooping:</strong> The switch monitors DHCP transactions and builds a trusted binding database: <code>[MAC, IP, VLAN, Switch Port]</code>. Untrusted ports are prevented from acting as rogue DHCP servers.</li>\n"
                        "  <li><strong>Dynamic ARP Inspection (DAI):</strong> The switch intercepts all ARP requests and responses on untrusted ports, validating them against the DHCP Snooping database. Forged gratuitous ARP packets are dropped instantly at the hardware port.</li>\n"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-text\"># Cisco Switch Configuration for DHCP Snooping and DAI\nSwitch(config)# ip dhcp snooping\nSwitch(config)# ip dhcp snooping vlan 10,20\n\n# Configure trusted uplink to legit DHCP server\nSwitch(config)# interface GigabitEthernet0/1\nSwitch(config-if)# ip dhcp snooping trust\nSwitch(config-if)# exit\n\n# Enable Dynamic ARP Inspection\nSwitch(config)# ip arp inspection vlan 10,20\nSwitch(config)# interface GigabitEthernet0/1\nSwitch(config-if)# ip arp inspection trust\n\n# Enable Port Security on access ports (limit MAC addresses to 1)\nSwitch(config)# interface range FastEthernet0/1 - 24\nSwitch(config-if)# switchport mode access\nSwitch(config-if)# switchport port-security\nSwitch(config-if)# switchport port-security maximum 1\nSwitch(config-if)# switchport port-security violation restrict</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>Observing ARP Cache on a Host:</strong></p>\n"
                        "<pre><code class=\"language-bash\"># Display local ARP cache\narp -n\n# Address         HWtype  HWaddress           Flags Mask  Iface\n# 192.168.1.1     ether   00:50:56:fd:89:12   C           eth0\n# 192.168.1.50    ether   00:50:56:fd:89:12   C           eth0  <-- Duplicate MAC! Poisoned!</code></pre>\n"
                        "<p>Two different IP addresses resolving to the identical MAC address is a primary indicator of active ARP spoofing.</p>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Enabling Dynamic ARP Inspection without first populating the DHCP Snooping binding table, causing the switch to drop all legitimate network traffic.</li>\n"
                        "  <li>Assuming HTTPS completely negates ARP poisoning (attackers can downgrade protocols or present forged certificates if HSTS is not enforced).</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Enable DHCP Snooping, Dynamic ARP Inspection (DAI), and IP Source Guard across all enterprise access layer switches.</li>\n"
                        "  <li>Enforce strict HSTS preloading on web domains to prevent SSL-stripping MitM attacks.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "ARP vulnerabilities allow attackers on local networks to intercept traffic transparently. "
                        "Switch security controls such as DHCP Snooping and Dynamic ARP Inspection provide essential Layer 2 protection."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst3750/software/release/12-2_55_se/configuration/guide/scg3750/swdynarp.html' target='_blank'>Cisco Dynamic ARP Inspection Configuration Guide</a></li>\n"
                        "  <li><a href='https://owasp.org/www-community/attacks/Man-in-the-middle_attack' target='_blank'>OWASP Man-in-the-Middle Attack Analysis</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'Which switch security feature validates ARP packets against an authenticated database to prevent ARP poisoning?',
                        'options': ['Dynamic ARP Inspection (DAI)', 'Spanning Tree Protocol (STP)', 'Link Aggregation (LACP)', 'Border Gateway Protocol (BGP)'],
                        'correct_idx': 0,
                        'explanation': 'Dynamic ARP Inspection (DAI) uses the DHCP Snooping binding database to inspect and drop forged ARP packets on untrusted switch ports.'
                    }
                }
            ]
        },
        {
            'title': 'Module 3: Wireless Defense & Network Resilience',
            'description': 'Wi-Fi security standards (WPA2 vs. WPA3), enterprise 802.1X authentication, and DDoS mitigation strategies.',
            'sort_order': 3,
            'lessons': [
                {
                    'title': 'Wireless Security Protocols: WEP, WPA2 & WPA3-Enterprise',
                    'short_desc': 'Analyze wireless encryption standards: WEP RC4 flaws, WPA2 4-way handshakes, KRACK attacks, and WPA3 SAE Dragonfly.',
                    'duration_mins': 40,
                    'difficulty': 'intermediate',
                    'type': 'text',
                    'learning_objectives': (
                        "Explain the fatal cryptographic weaknesses of Wired Equivalent Privacy (WEP).\n"
                        "Analyze the WPA2 4-way handshake (PMK, PTK) and offline dictionary attacks.\n"
                        "Understand WPA3 Simultaneous Authentication of Equals (SAE) Dragonfly exchange.\n"
                        "Deploy WPA2/WPA3-Enterprise using 802.1X, RADIUS, and EAP-TLS certificate authentication."
                    ),
                    'section_intro': (
                        "Radio frequencies pass through physical corporate walls into parking lots and public spaces. "
                        "Without rigorous wireless encryption and certificate-based mutual authentication, wireless access points "
                        "become open doors for remote adversaries."
                    ),
                    'section_explanation': (
                        "<h3>Evolution of Wireless Encryption</h3>\n"
                        "<ul>\n"
                        "  <li><strong>WEP (Wired Equivalent Privacy):</strong> Utilized the RC4 stream cipher with a 24-bit Initialization Vector (IV). Trivially cracked in seconds due to IV collision patterns.</li>\n"
                        "  <li><strong>WPA2-Personal (Pre-Shared Key):</strong> Utilizes AES-CCMP encryption. However, the 4-way handshake can be captured by an eavesdropper and cracked offline via dictionary attacks. Vulnerable to Key Reinstallation Attacks (KRACK).</li>\n"
                        "  <li><strong>WPA3-Personal (SAE):</strong> Replaces PSK with Simultaneous Authentication of Equals (Dragonfly handshake). Provides forward secrecy: even if an attacker discovers the Wi-Fi password in the future, they cannot decrypt previously captured traffic. Immune to offline dictionary cracking.</li>\n"
                        "  <li><strong>WPA2/WPA3-Enterprise (802.1X):</strong> Uses an enterprise RADIUS authentication server (e.g., FreeRADIUS). Each user authenticates with individual credentials or client certificates (EAP-TLS), eliminating shared pre-shared keys.</li>\n"
                        "</ul>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-text\"># Enterprise 802.1X EAP-TLS Architecture\n[Wireless Client (Supplicant)]\n         |\n    (EAPoL / 802.11)\n         |\n[Access Point (Authenticator)]\n         |\n    (RADIUS Protocol / UDP 1812)\n         |\n[FreeRADIUS Server (Authentication Server)]\n         |\n[Certificate Authority / Active Directory LDAP]</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>WPA3 SAE Security Demonstration:</strong></p>\n"
                        "<p>In WPA2-PSK, an attacker who records a user connecting can capture the 4-way handshake (EAPOL frames) and take it home to crack offline with Hashcat. In WPA3-Personal, the Dragonfly handshake requires the attacker to interact with the access point for every single guess, effectively restricting brute-force attacks to real-time attempts that are quickly rate-limited or blocked.</p>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Using a single pre-shared key (WPA2-Personal) for an enterprise office of 200+ employees.</li>\n"
                        "  <li>Leaving Wi-Fi Protected Setup (WPS) enabled on routers, which can be brute-forced in hours via the Reaver tool.</li>\n"
                        "  <li>Deploying guest Wi-Fi on the same VLAN as internal corporate servers without wireless client isolation.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Deploy WPA3-Enterprise or WPA2-Enterprise with EAP-TLS (certificate-based) for all corporate wireless networks.</li>\n"
                        "  <li>Enable Client Isolation on guest Wi-Fi networks so guests cannot probe each other's devices.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "Wireless networks require robust protocols to prevent unauthorized interception. "
                        "WPA3 and 802.1X Enterprise architectures eliminate pre-shared key vulnerabilities through individualized authentication and forward secrecy."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://www.wi-fi.org/discover-wi-fi/security' target='_blank'>Wi-Fi Alliance WPA3 Security Standards</a></li>\n"
                        "  <li><a href='https://freeradius.org/' target='_blank'>FreeRADIUS Server Documentation</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'What handshake algorithm does WPA3-Personal introduce to prevent offline dictionary attacks against Wi-Fi handshakes?',
                        'options': ['Simultaneous Authentication of Equals (SAE)', 'RC4 Stream Initialization', 'MD5 Challenge Handshake', 'Telnet Plaintext Protocol'],
                        'correct_idx': 0,
                        'explanation': 'WPA3 replaces the vulnerable 4-way PSK handshake with Simultaneous Authentication of Equals (SAE / Dragonfly), making captured handshakes immune to offline dictionary cracking.'
                    }
                },
                {
                    'title': 'Denial of Service (DoS/DDoS) Mitigation & Network Resilience',
                    'short_desc': 'Mitigate volumetric and application-layer DoS attacks: SYN floods, DNS/NTP amplification, BGP Anycast routing, and rate limiting.',
                    'duration_mins': 45,
                    'difficulty': 'intermediate',
                    'type': 'code',
                    'learning_objectives': (
                        "Classify DoS/DDoS attacks: Volumetric (L3/4), Protocol exhaustion, and Application-layer (L7).\n"
                        "Explain DNS and NTP reflection and amplification attacks utilizing spoofed UDP packets.\n"
                        "Implement SYN Cookies on Linux servers to defeat TCP SYN flood attacks.\n"
                        "Analyze architectural DDoS resilience: BGP Anycast, Content Delivery Networks (CDNs), and scrubbing centers."
                    ),
                    'section_intro': (
                        "Denial of Service (DoS) attacks target the Availability pillar of the CIA Triad. "
                        "By overwhelming network bandwidth or exhausting server connection tables, attackers disrupt critical public services, "
                        "e-commerce platforms, and financial infrastructure."
                    ),
                    'section_explanation': (
                        "<h3>DDoS Attack Taxonomies</h3>\n"
                        "<ul>\n"
                        "  <li><strong>Volumetric Attacks (Gbps/Tbps):</strong> Floods the network uplink with sheer data volume. Examples: UDP reflection, ICMP floods, DNS amplification. Requires upstream ISP mitigation or Anycast CDN scrubbing.</li>\n"
                        "  <li><strong>Protocol Exhaustion Attacks (Packets Per Second):</strong> Consumes state tables in firewalls, load balancers, or web servers. Examples: TCP SYN flood, Ping of Death.</li>\n"
                        "  <li><strong>Application Layer Attacks (Requests Per Second, L7):</strong> Exhausts backend application resources (CPU, RAM, database query pools) using low-bandwidth requests that appear legitimate. Examples: Slowloris, HTTP POST floods, expensive search queries.</li>\n"
                        "</ul>\n"
                        "<h3>Reflection & Amplification</h3>\n"
                        "<p>Attackers exploit stateless UDP protocols with spoofed source IPs (set to the victim's IP):</p>\n"
                        "<pre>Attacker -> sends small 60-byte DNS query -> Open DNS Resolver -> sends 4,000-byte reply -> Victim</pre>\n"
                        "<p>This achieves an amplification factor of up to 70x, weaponizing thousands of misconfigured third-party servers.</p>"
                    ),
                    'section_examples': (
                        "<pre><code class=\"language-bash\"># 1. Enable Linux Kernel SYN Cookies to defeat TCP SYN Floods\nsysctl -w net.ipv4.tcp_syncookies=1\n\n# 2. Configure rate-limiting with iptables\n# Limit new incoming TCP connections per IP to 25/minute\niptables -A INPUT -p tcp --dport 80 -m conntrack --ctstate NEW -m limit --limit 25/minute --limit-burst 50 -j ACCEPT\niptables -A INPUT -p tcp --dport 80 -m conntrack --ctstate NEW -j DROP\n\n# 3. Nginx Application-Layer Rate Limiting\n# In nginx.conf:\nlimit_req_zone $binary_remote_addr zone=one:10m rate=10r/s;\n\nserver {\n    location /api/ {\n        limit_req zone=one burst=20 nodelay;\n    }\n}</code></pre>"
                    ),
                    'section_demonstration': (
                        "<p><strong>How SYN Cookies Work:</strong></p>\n"
                        "<p>Normally, a server allocates memory in its SYN backlog queue when a SYN arrives. In a SYN flood, the queue fills up and legitimate connections are dropped. When <strong>SYN Cookies</strong> are enabled, the server does not allocate memory for half-open connections. Instead, it encodes the connection state inside the initial TCP Sequence Number sent back in the SYN-ACK. When the client returns the final ACK, the server validates the cookie mathematically and only then creates the socket structure.</p>"
                    ),
                    'section_common_mistakes': (
                        "<ul>\n"
                        "  <li>Attempting to stop a 100 Gbps volumetric DDoS attack using an on-premise firewall with a 1 Gbps Internet uplink (the uplink saturates before the firewall sees the packets).</li>\n"
                        "  <li>Disabling SYN cookies in server performance tuning without realizing it leaves the machine open to SYN floods.</li>\n"
                        "  <li>Operating open recursive DNS resolvers on the public Internet.</li>\n"
                        "</ul>"
                    ),
                    'section_best_practices': (
                        "<ul>\n"
                        "  <li>Deploy upstream DDoS protection with Anycast distribution (Cloudflare, AWS Shield) for public endpoints.</li>\n"
                        "  <li>Implement BCP 38 (ingress and egress packet filtering) to block IP address spoofing at the network edge.</li>\n"
                        "</ul>"
                    ),
                    'section_summary': (
                        "DDoS defense requires a multi-layered approach across the protocol stack. "
                        "Defenders mitigate protocol attacks with kernel tuning (SYN cookies) and rate limiting, while volumetric attacks require upstream CDN scrubbing and BGP Anycast."
                    ),
                    'section_further_reading': (
                        "<ul>\n"
                        "  <li><a href='https://www.rfc-editor.org/rfc/rfc4987' target='_blank'>RFC 4987: TCP SYN Flooding Attacks and Common Mitigations</a></li>\n"
                        "  <li><a href='https://www.cisa.gov/news-events/news/understanding-denial-service-attacks' target='_blank'>CISA: Understanding Denial-of-Service Attacks</a></li>\n"
                        "</ul>"
                    ),
                    'quiz_question': {
                        'text': 'What kernel mechanism allows a Linux server to withstand TCP SYN flood attacks without allocating memory for half-open connections?',
                        'options': ['TCP SYN Cookies', 'ARP Cache Poisoning', 'DNS Recursion', 'BGP Anycast Poisoning'],
                        'correct_idx': 0,
                        'explanation': 'TCP SYN cookies encode connection parameters into the sequence number of the SYN-ACK response, allowing the server to avoid allocating memory until the client completes the handshake.'
                    }
                }
            ]
        }
    ]
}
