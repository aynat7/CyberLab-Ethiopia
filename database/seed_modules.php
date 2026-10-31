<?php
/**
 * CyberLab Ethiopia - Extended Module + Lesson Seeder
 * Run: C:\xampp\php\php.exe seed_modules.php
 *
 * Adds modules and lessons for courses 2–5 (beginner) and 8–9 (intermediate)
 * so every enrolled student sees real curriculum content.
 */

define('CYBERLAB', true);
define('APP_ROOT', __DIR__ . '/..');
require_once APP_ROOT . '/app/config/config.php';
require_once APP_ROOT . '/app/config/database.php';

$pdo = Database::getConnection();
$pdo->exec("USE cyberlab_ethiopia");

echo "CyberLab Ethiopia - Extended Module Seeder\n";
echo "===========================================\n";

// ─── Helper ────────────────────────────────────────────────────────────────
function insertModule(PDO $pdo, int $courseId, string $title, string $desc, int $order): int {
    $st = $pdo->prepare("INSERT IGNORE INTO modules (course_id,title,description,sort_order) VALUES (?,?,?,?)");
    $st->execute([$courseId, $title, $desc, $order]);
    if ($pdo->lastInsertId()) return (int)$pdo->lastInsertId();
    // If IGNORE fired, fetch existing
    $st2 = $pdo->prepare("SELECT id FROM modules WHERE course_id=? AND sort_order=?");
    $st2->execute([$courseId, $order]);
    return (int)$st2->fetchColumn();
}

function insertLesson(PDO $pdo, int $moduleId, int $courseId, string $title, string $content, int $order, int $mins = 20): void {
    $st = $pdo->prepare("INSERT IGNORE INTO lessons (module_id,course_id,title,content,type,duration_mins,sort_order) VALUES (?,?,?,?,'text',?,?)");
    $st->execute([$moduleId, $courseId, $title, $content, $mins, $order]);
}

// ════════════════════════════════════════════════════════════════════════════
// COURSE 2 — CIA Triad (Beginner)
// ════════════════════════════════════════════════════════════════════════════
$c2m1 = insertModule($pdo, 2, 'The Three Pillars', 'Deep dive into Confidentiality, Integrity, and Availability', 1);
$c2m2 = insertModule($pdo, 2, 'Real-World Applications', 'How the CIA Triad applies to everyday security decisions', 2);

insertLesson($pdo, $c2m1, 2, 'Confidentiality Explained',
'<h2>Confidentiality</h2>
<p>Confidentiality ensures that information is accessible only to those authorized to access it. It is the "need-to-know" principle applied to data.</p>
<h3>Controls That Enforce Confidentiality</h3>
<ul>
  <li><strong>Encryption:</strong> Transforms readable data into ciphertext. Only those with the correct key can decrypt it. Used in HTTPS, disk encryption, and end-to-end messaging.</li>
  <li><strong>Access Control Lists (ACLs):</strong> Define exactly which users or services can read specific files, directories, or APIs.</li>
  <li><strong>Data Classification:</strong> Labels data (Public, Internal, Confidential, Secret) so teams know how to handle and protect each category.</li>
  <li><strong>Need-to-Know Policies:</strong> Even authorized users only receive access to the specific data required for their role.</li>
</ul>
<h3>Confidentiality Violations</h3>
<ul>
  <li>Data breaches leaking customer records</li>
  <li>Eavesdropping on unencrypted network traffic</li>
  <li>Insider threats copying sensitive files</li>
</ul>
<div class="alert alert-info"><strong>💡 Ethiopian Context:</strong> Patient health records stored in a hospital system must remain confidential. A nurse should not be able to read financial or executive data, and a billing clerk should not see clinical notes.</div>', 1, 20);

insertLesson($pdo, $c2m1, 2, 'Integrity Explained',
'<h2>Integrity</h2>
<p>Integrity ensures that data is accurate, trustworthy, and has not been tampered with — either accidentally or maliciously.</p>
<h3>Controls That Enforce Integrity</h3>
<ul>
  <li><strong>Cryptographic Hashes:</strong> SHA-256 produces a unique fingerprint of data. Any modification changes the hash, revealing tampering.</li>
  <li><strong>Digital Signatures:</strong> Combine hashing with public-key cryptography to verify both authenticity and integrity of messages or files.</li>
  <li><strong>Version Control:</strong> Git records every change with a hash, making unauthorized modifications detectable.</li>
  <li><strong>Write-Once Storage:</strong> Audit logs written to append-only storage cannot be silently edited by an attacker who gains access.</li>
</ul>
<h3>Integrity Violations</h3>
<ul>
  <li>Man-in-the-middle attacks modifying data in transit</li>
  <li>Database tampering altering financial records</li>
  <li>Malware modifying system binaries</li>
</ul>
<div class="alert alert-info"><strong>💡 Example:</strong> When you download software, checking the SHA-256 hash against the official website value verifies that the file was not tampered with during download.</div>', 2, 20);

insertLesson($pdo, $c2m1, 2, 'Availability Explained',
'<h2>Availability</h2>
<p>Availability ensures that systems and data are accessible when authorized users need them. A system that is secure but always offline provides no value.</p>
<h3>Controls That Enforce Availability</h3>
<ul>
  <li><strong>Redundancy:</strong> Multiple servers, power supplies, and network paths ensure no single point of failure.</li>
  <li><strong>Backups:</strong> Regular, tested backups stored off-site allow recovery after ransomware or hardware failures.</li>
  <li><strong>DDoS Mitigation:</strong> Traffic scrubbing services absorb volumetric attacks before they reach origin servers.</li>
  <li><strong>Monitoring and Alerting:</strong> Automated alerts detect outages quickly, reducing Mean Time to Recovery (MTTR).</li>
</ul>
<h3>Availability Violations</h3>
<ul>
  <li>Ransomware encrypting all files and demanding payment</li>
  <li>Distributed Denial-of-Service (DDoS) attacks overwhelming servers</li>
  <li>Hardware failures without redundancy or backups</li>
</ul>', 3, 20);

insertLesson($pdo, $c2m2, 2, 'Balancing the Triad',
'<h2>When CIA Properties Conflict</h2>
<p>Security decisions often involve trade-offs between CIA properties. Understanding these trade-offs is a core security engineering skill.</p>
<h3>Common Trade-offs</h3>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>Scenario</th><th>Tension</th><th>Resolution</th></tr></thead>
  <tbody>
    <tr><td>Adding encryption to database</td><td>Confidentiality ↑, Availability ↓ (performance)</td><td>Use selective encryption for sensitive columns only</td></tr>
    <tr><td>Logging all user activity</td><td>Integrity/Availability ↑, Confidentiality ↓</td><td>Anonymize or pseudonymize log data</td></tr>
    <tr><td>Frequent automated backups</td><td>Availability ↑, slight performance cost</td><td>Schedule backups during off-peak hours</td></tr>
    <tr><td>Emergency access override</td><td>Availability ↑, Confidentiality/Integrity risk ↑</td><td>Break-glass procedures with full audit logging</td></tr>
  </tbody>
</table>
<h3>CIA in Security Architecture Reviews</h3>
<p>A structured way to evaluate any new feature or control is to ask:</p>
<ol>
  <li>Does this protect or weaken Confidentiality?</li>
  <li>Does this protect or weaken Integrity?</li>
  <li>Does this protect or weaken Availability?</li>
</ol>
<p>If a control weakens any property, quantify the risk and apply compensating controls.</p>', 1, 25);

echo "✓ Course 2 (CIA Triad) modules and lessons added\n";

// ════════════════════════════════════════════════════════════════════════════
// COURSE 3 — Linux Fundamentals (Beginner)
// ════════════════════════════════════════════════════════════════════════════
$c3m1 = insertModule($pdo, 3, 'Getting Started with Linux', 'The Linux file system, shell, and basic navigation', 1);
$c3m2 = insertModule($pdo, 3, 'Users, Permissions & Processes', 'User management, file permissions, and process control', 2);
$c3m3 = insertModule($pdo, 3, 'Linux for Security', 'Security-relevant commands and hardening basics', 3);

insertLesson($pdo, $c3m1, 3, 'Why Linux for Cybersecurity?',
'<h2>Linux in Cybersecurity</h2>
<p>Linux powers the majority of web servers, cloud infrastructure, IoT devices, and cybersecurity tools. Kali Linux, Parrot OS, and Ubuntu are essential environments for security professionals.</p>
<h3>Key Reasons</h3>
<ul>
  <li><strong>Open Source:</strong> Source code is auditable — you can verify exactly what the OS does.</li>
  <li><strong>Tooling:</strong> Most penetration testing tools (Nmap, Metasploit, Wireshark, Burp Suite) run natively on Linux.</li>
  <li><strong>Server Dominance:</strong> Understanding Linux means understanding most of the internet infrastructure you will secure.</li>
  <li><strong>Scripting Power:</strong> Bash scripting automates repetitive security tasks and log analysis.</li>
</ul>
<h3>The Linux File System Hierarchy</h3>
<div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
<div class="terminal-body"><code class="text-cyan">/           # Root of the entire file system
/bin        # Essential system binaries (ls, cp, mv)
/etc        # Configuration files — critical for security review
/home       # User home directories (/home/abebe)
/var/log    # System and application logs
/tmp        # Temporary files (world-writable — security concern)
/usr        # Installed user programs and libraries
/root       # Root user home directory (not in /home)</code></div></div>', 1, 25);

insertLesson($pdo, $c3m1, 3, 'Essential Shell Commands',
'<h2>Essential Linux Commands</h2>
<h3>Navigation and Files</h3>
<div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
<div class="terminal-body"><code class="text-cyan">pwd               # Print current directory
ls -la            # List files including hidden, with permissions
cd /etc/apache2   # Change to directory
cat /etc/passwd   # Display file content
grep "root" /etc/passwd  # Search for pattern in file
find / -name "*.conf" 2>/dev/null  # Find all .conf files
cp file.txt backup.txt   # Copy file
mv old.txt new.txt       # Rename/move file
rm file.txt              # Delete file</code></div></div>
<h3>Viewing System Information</h3>
<div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
<div class="terminal-body"><code class="text-cyan">uname -a          # Kernel version and architecture
whoami            # Current username
id                # User ID, group ID, all groups
hostname          # Machine name
df -h             # Disk usage in human-readable format
free -h           # Memory usage
ps aux            # All running processes</code></div></div>', 2, 30);

insertLesson($pdo, $c3m2, 3, 'File Permissions and Ownership',
'<h2>Linux File Permissions</h2>
<p>Linux uses a permission model with three categories (owner, group, others) and three permission types (read, write, execute).</p>
<div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
<div class="terminal-body"><code class="text-cyan">$ ls -la /etc/shadow
-rw-r----- 1 root shadow 1234 Oct 2024 /etc/shadow
# ^ permissions
# - = regular file (d = directory, l = symlink)
# rw- = owner (root) can read+write
# r-- = group (shadow) can read only
# --- = others have no access</code></div></div>
<h3>Changing Permissions with chmod</h3>
<div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
<div class="terminal-body"><code class="text-cyan">chmod 600 private.key   # Owner read/write only — good for SSH keys
chmod 644 index.html    # Owner rw, others r — good for web files
chmod 755 script.sh     # Owner rwx, others rx — executable script
chmod +x script.sh      # Add execute permission
chown abebe:users file  # Change owner to abebe, group to users</code></div></div>
<h3>The SUID/SGID Bits — Security Concern</h3>
<p>SUID (chmod 4755) makes a file run as its owner even when executed by another user. Misconfigured SUID binaries are a common privilege escalation vector in CTF challenges and real-world systems.</p>
<div class="terminal"><div class="terminal-body"><code class="text-warning">find / -perm -4000 2>/dev/null  # Find all SUID binaries — review carefully</code></div></div>', 1, 30);

insertLesson($pdo, $c3m3, 3, 'Log Analysis and Security Commands',
'<h2>Security-Relevant Linux Commands</h2>
<h3>Log Analysis</h3>
<div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div>
<div class="terminal-body"><code class="text-cyan">tail -f /var/log/auth.log          # Real-time login activity
grep "Failed password" /var/log/auth.log | tail -20  # Failed logins
last                               # Recent login history
lastb                              # Failed login attempts
journalctl -u apache2 --since today  # Apache logs today</code></div></div>
<h3>Network Security Commands</h3>
<div class="terminal"><div class="terminal-body"><code class="text-cyan">ss -tulnp                          # Open ports and listening services
netstat -tulnp                     # Same (older systems)
iptables -L -v -n                  # Firewall rules
ufw status verbose                 # UFW firewall status (Ubuntu)</code></div></div>
<h3>Hardening Checklist</h3>
<ul>
  <li>✅ Disable root SSH login (<code>PermitRootLogin no</code> in sshd_config)</li>
  <li>✅ Use SSH key authentication, disable password auth</li>
  <li>✅ Enable automatic security updates</li>
  <li>✅ Remove unused services (<code>systemctl disable servicename</code>)</li>
  <li>✅ Review SUID binaries and remove unnecessary ones</li>
  <li>✅ Set up a firewall — allow only required ports</li>
</ul>', 1, 25);

echo "✓ Course 3 (Linux Fundamentals) modules and lessons added\n";

// ════════════════════════════════════════════════════════════════════════════
// COURSE 4 — Networking Fundamentals (Beginner)
// ════════════════════════════════════════════════════════════════════════════
$c4m1 = insertModule($pdo, 4, 'TCP/IP and the OSI Model', 'Understanding how network communication works', 1);
$c4m2 = insertModule($pdo, 4, 'Protocols and Security', 'Key protocols and their security implications', 2);

insertLesson($pdo, $c4m1, 4, 'The OSI Model',
'<h2>The OSI Reference Model</h2>
<p>The OSI (Open Systems Interconnection) model describes network communication in 7 layers. As a security professional, you need to understand where different attacks and defenses operate.</p>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>#</th><th>Layer</th><th>Examples</th><th>Security Concerns</th></tr></thead>
  <tbody>
    <tr><td>7</td><td>Application</td><td>HTTP, HTTPS, DNS, SMTP</td><td>XSS, SQLi, phishing</td></tr>
    <tr><td>6</td><td>Presentation</td><td>TLS/SSL, encoding</td><td>Weak cipher suites, cert issues</td></tr>
    <tr><td>5</td><td>Session</td><td>NetBIOS, RPC</td><td>Session hijacking</td></tr>
    <tr><td>4</td><td>Transport</td><td>TCP, UDP</td><td>Port scanning, DoS</td></tr>
    <tr><td>3</td><td>Network</td><td>IP, ICMP, routing</td><td>IP spoofing, routing attacks</td></tr>
    <tr><td>2</td><td>Data Link</td><td>Ethernet, MAC, ARP</td><td>ARP poisoning, MAC flooding</td></tr>
    <tr><td>1</td><td>Physical</td><td>Cables, WiFi signals</td><td>Eavesdropping, jamming</td></tr>
  </tbody>
</table>
<div class="alert alert-info"><strong>💡 Memory Aid:</strong> "All People Seem To Need Data Processing" (Application → Physical) or reversed: "Please Do Not Throw Sausage Pizza Away".</div>', 1, 25);

insertLesson($pdo, $c4m1, 4, 'IP Addresses and Subnets',
'<h2>IP Addressing</h2>
<h3>IPv4</h3>
<p>IPv4 addresses are 32-bit numbers expressed as four octets (e.g., 192.168.1.100). The subnet mask defines which portion is the network address.</p>
<div class="terminal"><div class="terminal-body"><code class="text-cyan">192.168.1.100/24
# 192.168.1 = network portion (24 bits)
# .100      = host portion (8 bits)
# /24 = 254 usable hosts (192.168.1.1 – 192.168.1.254)

# Reserved ranges (private, not routable on internet):
10.0.0.0/8          # Large private networks
172.16.0.0/12       # Medium private networks
192.168.0.0/16      # Home/office networks
127.0.0.0/8         # Loopback (localhost)</code></div></div>
<h3>Why This Matters for Security</h3>
<ul>
  <li>Knowing IP ranges helps you identify what is internal vs external traffic</li>
  <li>Network segmentation (VLANs, subnets) limits lateral movement during an attack</li>
  <li>Firewall rules are applied based on source/destination IP and subnet</li>
</ul>', 2, 20);

insertLesson($pdo, $c4m2, 4, 'Common Protocols and Their Security',
'<h2>Security-Critical Network Protocols</h2>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>Protocol</th><th>Port</th><th>Purpose</th><th>Security Note</th></tr></thead>
  <tbody>
    <tr><td>HTTP</td><td>80</td><td>Web traffic (unencrypted)</td><td>⚠️ Plaintext — avoid for sensitive data</td></tr>
    <tr><td>HTTPS</td><td>443</td><td>Encrypted web traffic (TLS)</td><td>✅ Use everywhere</td></tr>
    <tr><td>SSH</td><td>22</td><td>Secure remote shell</td><td>✅ Use key auth, disable password auth</td></tr>
    <tr><td>FTP</td><td>21</td><td>File transfer (unencrypted)</td><td>⚠️ Use SFTP instead</td></tr>
    <tr><td>DNS</td><td>53</td><td>Domain name resolution</td><td>⚠️ Vulnerable to poisoning — use DNSSEC</td></tr>
    <tr><td>SMTP</td><td>25/587</td><td>Email sending</td><td>⚠️ Use TLS, SPF, DKIM, DMARC</td></tr>
    <tr><td>RDP</td><td>3389</td><td>Remote desktop</td><td>⚠️ Never expose directly to internet</td></tr>
    <tr><td>MySQL</td><td>3306</td><td>Database connections</td><td>⚠️ Bind to 127.0.0.1 only</td></tr>
  </tbody>
</table>
<div class="alert alert-warning mt-3"><strong>⚠️ Port Scanning:</strong> Tools like Nmap can scan which ports are open on a target. Only use network scanning tools on systems you own or have explicit written authorization to test.</div>', 1, 25);

echo "✓ Course 4 (Networking) modules and lessons added\n";

// ════════════════════════════════════════════════════════════════════════════
// COURSE 5 — HTTP and HTTPS (Beginner)
// ════════════════════════════════════════════════════════════════════════════
$c5m1 = insertModule($pdo, 5, 'How HTTP Works', 'Requests, responses, methods, and headers', 1);
$c5m2 = insertModule($pdo, 5, 'HTTPS and TLS', 'Certificates, encryption, and secure transport', 2);

insertLesson($pdo, $c5m1, 5, 'HTTP Requests and Responses',
'<h2>How HTTP Works</h2>
<p>HTTP (HyperText Transfer Protocol) is a stateless, text-based protocol used for web communication. Every website interaction is a sequence of HTTP request/response pairs.</p>
<h3>An HTTP Request</h3>
<div class="terminal"><div class="terminal-body"><code class="text-cyan">GET /login HTTP/1.1
Host: cyberlab.local
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)
Accept: text/html,application/xhtml+xml
Cookie: session_id=abc123
Connection: keep-alive</code></div></div>
<h3>An HTTP Response</h3>
<div class="terminal"><div class="terminal-body"><code class="text-success">HTTP/1.1 200 OK
Content-Type: text/html; charset=UTF-8
Set-Cookie: session_id=abc123; HttpOnly; Secure; SameSite=Strict
X-Content-Type-Options: nosniff
Content-Security-Policy: default-src \'self\'

&lt;!DOCTYPE html&gt;...page content...</code></div></div>
<h3>HTTP Methods</h3>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>Method</th><th>Purpose</th><th>Security Note</th></tr></thead>
  <tbody>
    <tr><td>GET</td><td>Retrieve resource</td><td>Never use for state changes; parameters in URL (logged)</td></tr>
    <tr><td>POST</td><td>Submit data / create resource</td><td>Use for sensitive data; body not in URL logs</td></tr>
    <tr><td>PUT/PATCH</td><td>Update resource</td><td>Require authentication and authorization checks</td></tr>
    <tr><td>DELETE</td><td>Delete resource</td><td>Require authentication, CSRF protection</td></tr>
  </tbody>
</table>', 1, 25);

insertLesson($pdo, $c5m1, 5, 'HTTP Status Codes and Security Headers',
'<h2>HTTP Status Codes</h2>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>Code</th><th>Meaning</th><th>Security Implication</th></tr></thead>
  <tbody>
    <tr><td>200</td><td>OK</td><td>Resource returned successfully</td></tr>
    <tr><td>301/302</td><td>Redirect</td><td>Can be abused for open redirects — validate redirect targets</td></tr>
    <tr><td>400</td><td>Bad Request</td><td>Malformed input — useful for input validation feedback</td></tr>
    <tr><td>401</td><td>Unauthorized</td><td>Authentication required</td></tr>
    <tr><td>403</td><td>Forbidden</td><td>Authenticated but lacking permission (authorization check)</td></tr>
    <tr><td>404</td><td>Not Found</td><td>Avoid verbose error messages that reveal file structure</td></tr>
    <tr><td>500</td><td>Server Error</td><td>Never expose stack traces — log server-side, show generic error</td></tr>
  </tbody>
</table>
<h3>Essential Security Response Headers</h3>
<div class="terminal"><div class="terminal-body"><code class="text-success">Content-Security-Policy: default-src \'self\'        // Blocks XSS
X-Content-Type-Options: nosniff                        // Blocks MIME sniffing
X-Frame-Options: DENY                                  // Blocks clickjacking
Strict-Transport-Security: max-age=31536000            // Forces HTTPS
Referrer-Policy: no-referrer-when-downgrade</code></div></div>', 2, 20);

insertLesson($pdo, $c5m2, 5, 'HTTPS and TLS',
'<h2>How HTTPS Secures Communications</h2>
<p>HTTPS = HTTP + TLS (Transport Layer Security). TLS encrypts all data between the browser and server, providing:</p>
<ul>
  <li><strong>Confidentiality:</strong> Encrypted payload — ISPs and attackers cannot read the content</li>
  <li><strong>Integrity:</strong> Message Authentication Codes (MACs) detect tampering in transit</li>
  <li><strong>Authentication:</strong> TLS certificates verify the server is who it claims to be</li>
</ul>
<h3>The TLS Handshake (Simplified)</h3>
<ol>
  <li>Client sends "ClientHello" with supported cipher suites and TLS version</li>
  <li>Server sends its certificate (signed by a trusted Certificate Authority)</li>
  <li>Client verifies the certificate chain up to a trusted root CA</li>
  <li>Client and server agree on a session key using asymmetric cryptography</li>
  <li>All subsequent communication is encrypted with the session key (symmetric)</li>
</ol>
<h3>Certificate Verification</h3>
<p>Browsers maintain a built-in list of trusted Certificate Authorities (CAs). A certificate is trusted if it is signed by a CA in this list. A self-signed certificate generates a browser warning because no trusted CA vouches for it.</p>
<div class="alert alert-info"><strong>💡 Free Certificates:</strong> Let\'s Encrypt provides free, automatically renewed TLS certificates for any domain — there is no excuse for running HTTP in production.</div>', 1, 25);

echo "✓ Course 5 (HTTP/HTTPS) modules and lessons added\n";

// ════════════════════════════════════════════════════════════════════════════
// COURSE 8 — Authentication & Authorization (Intermediate)
// ════════════════════════════════════════════════════════════════════════════
$c8m1 = insertModule($pdo, 8, 'Authentication Fundamentals', 'How authentication works and where it fails', 1);
$c8m2 = insertModule($pdo, 8, 'Authorization and Access Control', 'Role-based access, RBAC, and authorization failures', 2);

insertLesson($pdo, $c8m1, 8, 'Authentication vs Authorization',
'<h2>Authentication vs Authorization</h2>
<p>These two terms are often confused but are fundamentally different security concepts.</p>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>Concept</th><th>Question Answered</th><th>Example</th></tr></thead>
  <tbody>
    <tr><td><strong>Authentication</strong></td><td>"Who are you?"</td><td>Verifying username + password at login</td></tr>
    <tr><td><strong>Authorization</strong></td><td>"What are you allowed to do?"</td><td>Checking if a student can access admin pages</td></tr>
  </tbody>
</table>
<h3>Authentication Factors</h3>
<ul>
  <li><strong>Something you know:</strong> Password, PIN, security question</li>
  <li><strong>Something you have:</strong> Authenticator app, hardware token, SMS OTP</li>
  <li><strong>Something you are:</strong> Fingerprint, face recognition, iris scan</li>
</ul>
<p>Multi-Factor Authentication (MFA) requires two or more of these categories. A password + SMS code is two-factor authentication (2FA).</p>
<h3>Common Authentication Vulnerabilities</h3>
<ul>
  <li>Weak or default passwords</li>
  <li>No rate limiting on login attempts (brute force)</li>
  <li>Session fixation — not regenerating session ID after login</li>
  <li>Predictable "remember me" tokens</li>
  <li>Password reset flaws (predictable tokens, no expiry)</li>
</ul>', 1, 25);

insertLesson($pdo, $c8m1, 8, 'Secure Password Storage',
'<h2>Why Password Storage Is Critical</h2>
<p>When an attacker breaches a database, the first target is the users table. How passwords are stored determines whether the breach also compromises user accounts across other sites (password reuse is common).</p>
<h3>Storage Methods Compared</h3>
<div class="terminal"><div class="terminal-body"><code class="text-danger">// ❌ Plaintext — catastrophic breach impact
password = "letmein123"

// ❌ MD5 — broken, rainbow-table crackable in seconds
md5_hash = "0d107d09f5bbe40cade3de5c71e9e9b7"

// ❌ SHA-256 without salt — still crackable for common passwords
sha256 = "2a97516c354b68848cdbd8f54a226a0a55b21ed138e207ad6c5cbb9c00aa5aea"</code></div></div>
<div class="terminal"><div class="terminal-body"><code class="text-success">// ✅ bcrypt with cost factor 12 (PHP)
$hash = password_hash($password, PASSWORD_BCRYPT, ["cost" => 12]);
// Produces: $2y$12$[22-char-salt][31-char-hash]

// ✅ Argon2id (PHP 7.2+) — even stronger
$hash = password_hash($password, PASSWORD_ARGON2ID);

// ✅ Verification — constant-time comparison
if (password_verify($inputPassword, $storedHash)) {
    // Authenticated
}</code></div></div>
<h3>Why bcrypt Is Secure</h3>
<ul>
  <li><strong>Salted:</strong> Each hash includes a unique random salt, defeating rainbow tables</li>
  <li><strong>Slow by design:</strong> The cost factor (12 = ~250ms per hash) makes brute force infeasible at scale</li>
  <li><strong>One-way:</strong> Cannot be reversed — only verification is possible</li>
</ul>', 2, 25);

insertLesson($pdo, $c8m2, 8, 'Role-Based Access Control',
'<h2>Authorization: RBAC</h2>
<p>Role-Based Access Control (RBAC) assigns permissions to roles, then assigns roles to users. This is simpler to manage than per-user permissions at scale.</p>
<h3>CyberLab Ethiopia RBAC Example</h3>
<table class="table table-dark table-bordered mt-3">
  <thead><tr><th>Action</th><th>Student</th><th>Admin</th></tr></thead>
  <tbody>
    <tr><td>View published courses</td><td>✅</td><td>✅</td></tr>
    <tr><td>Enroll in courses</td><td>✅</td><td>✅</td></tr>
    <tr><td>Mark lessons complete</td><td>✅ (own)</td><td>✅</td></tr>
    <tr><td>Create/edit courses</td><td>❌</td><td>✅</td></tr>
    <tr><td>Manage users</td><td>❌</td><td>✅</td></tr>
    <tr><td>View all students\' progress</td><td>❌</td><td>✅</td></tr>
  </tbody>
</table>
<h3>Server-Side Authorization — Critical</h3>
<div class="terminal"><div class="terminal-body"><code class="text-danger">// ❌ WRONG — relying on hidden UI elements
// Student just changes URL to /admin/courses.php</code></div></div>
<div class="terminal"><div class="terminal-body"><code class="text-success">// ✅ CORRECT — every backend endpoint checks role
Auth::requireAdmin(); // Redirects to login if not admin

// Plus ownership checks for student resources:
if ($lesson["course_id"] !== $userEnrolledCourseId) {
    http_response_code(403); die("Forbidden");
}</code></div></div>
<p>Never rely on hidden buttons, disabled fields, or client-side role checks. Every state-changing operation must validate authorization on the server.</p>', 1, 25);

echo "✓ Course 8 (Auth & Authorization) modules and lessons added\n";

// ════════════════════════════════════════════════════════════════════════════
// COURSE 9 — IDOR (Intermediate)
// ════════════════════════════════════════════════════════════════════════════
$c9m1 = insertModule($pdo, 9, 'Understanding IDOR', 'What IDOR is and how it arises', 1);
$c9m2 = insertModule($pdo, 9, 'Finding and Fixing IDOR', 'Testing methodology and remediation', 2);

insertLesson($pdo, $c9m1, 9, 'What is IDOR?',
'<h2>Insecure Direct Object Reference (IDOR)</h2>
<p>IDOR is an access control vulnerability that occurs when an application uses user-controllable input to access objects directly without verifying that the user is authorized to access that specific object.</p>
<h3>Classic IDOR Example</h3>
<div class="terminal"><div class="terminal-body"><code class="text-warning"># You are logged in as User #42
# Your invoice URL: https://app.example.com/invoice?id=1000

# You change the ID to:
https://app.example.com/invoice?id=999
# → Server returns another user\'s invoice — IDOR vulnerability!</code></div></div>
<h3>Why IDOR Is Dangerous</h3>
<ul>
  <li>Can expose sensitive records: medical data, financial records, personal information</li>
  <li>Often scalable — attackers enumerate IDs to harvest thousands of records</li>
  <li>No special technical knowledge required — just changing a number in a URL</li>
  <li>Consistently in OWASP Top 10 under "Broken Access Control"</li>
</ul>
<h3>IDOR is Not Just URLs</h3>
<p>IDOR can occur in any user-controlled input that references an object:</p>
<ul>
  <li>URL parameters: <code>?user_id=42</code></li>
  <li>POST body: <code>{"account_id": 1001}</code></li>
  <li>Cookies or HTTP headers: <code>X-User-ID: 42</code></li>
  <li>Hidden form fields: <code>&lt;input type="hidden" name="order_id" value="500"&gt;</code></li>
</ul>', 1, 25);

insertLesson($pdo, $c9m1, 9, 'IDOR in Real-World Context',
'<h2>Notable IDOR Vulnerabilities</h2>
<p>IDOR vulnerabilities have been found in major platforms. These are documented public disclosures — studying them teaches patterns to look for.</p>
<h3>Pattern 1: Sequential IDs</h3>
<p>Applications using auto-incrementing integer IDs are most vulnerable because adjacent IDs are trivially predictable. An attacker can simply iterate: 1, 2, 3, ... 999, 1000.</p>
<h3>Pattern 2: Predictable GUIDs</h3>
<p>Some applications switch from integers to GUIDs (e.g., UUID4) believing they are unguessable. However, if UUIDs are exposed in application responses or URLs and can be captured via other means, enumeration is still possible.</p>
<h3>Pattern 3: Encoded References</h3>
<p>Base64-encoding an ID (<code>MTAwMA==</code> = <code>1000</code>) is not security — it is trivially reversible and provides no authorization control.</p>
<div class="alert alert-info"><strong>💡 Key Insight:</strong> Security through obscurity (hiding IDs, using non-sequential IDs) is never a substitute for proper server-side authorization checks. Both can be used together, but authorization is the essential control.</div>', 2, 20);

insertLesson($pdo, $c9m2, 9, 'Preventing IDOR',
'<h2>How to Prevent IDOR Vulnerabilities</h2>
<h3>The Golden Rule: Always Check Authorization</h3>
<div class="terminal"><div class="terminal-body"><code class="text-danger">// ❌ VULNERABLE — fetches any order by ID from URL
$orderId = $_GET["id"];
$order = $db->query("SELECT * FROM orders WHERE id = $orderId")->fetch();
// No check: does $order["user_id"] match the logged-in user?</code></div></div>
<div class="terminal"><div class="terminal-body"><code class="text-success">// ✅ SAFE — fetch order AND verify ownership in one query
$stmt = $pdo->prepare(
    "SELECT * FROM orders WHERE id = ? AND user_id = ?"
);
$stmt->execute([$orderId, Auth::userId()]);
$order = $stmt->fetch();

if (!$order) {
    http_response_code(404); // Do not reveal whether it exists
    die("Not found");
}
// Now $order is guaranteed to belong to the logged-in user</code></div></div>
<h3>Additional Controls</h3>
<ul>
  <li><strong>Use indirect references:</strong> Map user-specific tokens to real IDs server-side, so the client never sees the real database ID</li>
  <li><strong>Audit access patterns:</strong> Log all access to sensitive objects and alert on unusual patterns (one user accessing 500 different profiles)</li>
  <li><strong>Automated testing:</strong> Include IDOR tests in your CI/CD pipeline using two test accounts and verifying cross-account access is rejected</li>
</ul>', 1, 25);

echo "✓ Course 9 (IDOR) modules and lessons added\n";

// ─── Summary ────────────────────────────────────────────────────────────────
echo "\n=== Extended Seed Complete ===\n";
$tables = ['modules','lessons'];
foreach ($tables as $t) {
    $n = $pdo->query("SELECT COUNT(*) FROM $t")->fetchColumn();
    echo "  $t: $n rows\n";
}

// Show per-course breakdown
echo "\nModules per course:\n";
$rows = $pdo->query("SELECT c.id, c.title, COUNT(m.id) as mods, COUNT(l.id) as lessons
    FROM courses c
    LEFT JOIN modules m ON c.id = m.course_id
    LEFT JOIN lessons l ON c.id = l.course_id
    GROUP BY c.id ORDER BY c.id")->fetchAll(PDO::FETCH_ASSOC);
foreach ($rows as $r) {
    echo "  Course {$r['id']}: {$r['title']} — {$r['mods']} modules, {$r['lessons']} lessons\n";
}
