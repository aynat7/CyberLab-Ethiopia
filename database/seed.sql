-- CyberLab Ethiopia Seed Data
-- All users and content are FICTIONAL and for educational/development purposes only
-- NEVER deploy these credentials to a production environment
-- Default password for all demo accounts: password123
-- Hash generated with: password_hash("password123", PASSWORD_BCRYPT, ["cost"=>12])

USE `cyberlab_ethiopia`;

-- Categories
INSERT INTO `categories` (`name`,`slug`,`description`,`icon`,`color`,`sort_order`) VALUES
('Fundamentals','fundamentals','Core concepts every security professional must know','shield','#00d4ff',1),
('Web Security','web-security','Vulnerabilities and defenses in web applications','globe','#1a6ef7',2),
('Network Security','network-security','Protecting and analyzing network infrastructure','wifi','#00ff88',3),
('Ethical Hacking','ethical-hacking','Offensive security used in authorized penetration tests','unlock','#ff6b35',4),
('Secure Coding','secure-coding','Writing secure, robust application code','code-slash','#a855f7',5);

-- Admin and demo student users (password: password123)
INSERT INTO `users` (`full_name`,`email`,`password_hash`,`role`,`university`,`bio`,`is_active`,`email_verified`) VALUES
('Admin User','admin@cyberlab.local','$2y$12$LQv3c1yqBWVHxkd0LHAkCOYz6TirMutHVa0UePbVD2Xv9w7ePjhHu','admin','CyberLab Ethiopia','Platform administrator',1,1),
('Abebe Tadesse','abebe@student.local','$2y$12$LQv3c1yqBWVHxkd0LHAkCOYz6TirMutHVa0UePbVD2Xv9w7ePjhHu','student','Addis Ababa University','Computer Science student passionate about cybersecurity',1,1),
('Tigist Haile','tigist@student.local','$2y$12$LQv3c1yqBWVHxkd0LHAkCOYz6TirMutHVa0UePbVD2Xv9w7ePjhHu','student','Jimma University','IT student exploring ethical hacking',1,1),
('Dawit Bekele','dawit@student.local','$2y$12$LQv3c1yqBWVHxkd0LHAkCOYz6TirMutHVa0UePbVD2Xv9w7ePjhHu','student','Bahir Dar University','Network engineering enthusiast',1,1);

-- Courses
INSERT INTO `courses` (`category_id`,`title`,`slug`,`description`,`short_desc`,`difficulty`,`duration_hours`,`is_published`,`sort_order`,`created_by`) VALUES
(1,'Introduction to Cybersecurity','intro-cybersecurity','A comprehensive introduction to cybersecurity. Learn what cybersecurity is, why it matters, and the core concepts that form the foundation of every security career. Covers the cybersecurity landscape, key terminology, threat actors, common attack types, and practical advice for daily digital safety.','Start your cybersecurity journey with essential foundations.','beginner',4.0,1,1,1),
(1,'The CIA Triad','cia-triad','Deep dive into the three pillars of information security: Confidentiality, Integrity, and Availability. Understand how these principles guide every security decision and how violations of each principle manifest in real-world breaches and attacks.','Master the fundamental framework of information security.','beginner',2.5,1,2,1),
(1,'Linux Fundamentals for Security','linux-fundamentals','Linux is the operating system of security professionals. Learn essential Linux commands, file system navigation, permissions, process management, and basic shell scripting. These skills are prerequisites for nearly every advanced cybersecurity topic.','Learn Linux commands essential for security work.','beginner',6.0,1,3,1),
(3,'Networking Fundamentals','networking-fundamentals','Understand how networks work from the ground up. Cover OSI model, TCP/IP, IP addressing, subnetting, routing, DNS, DHCP, and common protocols. Essential knowledge for understanding how attacks traverse networks and how defenders detect intrusions.','Understand networks to understand how attacks work.','beginner',5.0,1,4,1),
(2,'HTTP and HTTPS Deep Dive','http-https','The web runs on HTTP. Learn how requests and responses work, status codes, methods, headers, cookies, sessions, and the critical differences between HTTP and HTTPS. Understand TLS, certificate validation, and interception prevention.','Master web communication protocols used by every website.','beginner',3.5,1,5,1),
(2,'SQL Injection Attacks','sql-injection','SQL injection remains one of the most dangerous web vulnerabilities. This course covers how SQLi works, the different types (in-band, blind, out-of-band), how to identify vulnerable code, and how to defend against it with parameterized queries and input validation.','Learn the number one web vulnerability and how to prevent it.','intermediate',5.0,1,6,1),
(2,'Cross-Site Scripting (XSS)','cross-site-scripting','XSS allows attackers to inject malicious scripts into web pages viewed by other users. Study reflected, stored, and DOM-based XSS, real-world attack scenarios, content security policies, and secure output encoding techniques.','Understand and prevent one of the most common web attacks.','intermediate',4.5,1,7,1),
(2,'Authentication and Authorization','auth-and-authz','Authentication proves who you are; authorization proves what you can do. This course covers secure authentication design, password storage, session management, multi-factor authentication, OAuth concepts, role-based access control, and common authentication bypass flaws.','Build secure login systems and access control.','intermediate',5.5,1,8,1),
(2,'Insecure Direct Object References','idor','IDOR vulnerabilities occur when an application exposes internal object references without proper authorization. Learn to identify IDOR in APIs and web apps, understand privilege escalation, and implement server-side authorization checks.','Prevent unauthorized data access through IDOR flaws.','intermediate',3.0,1,9,1),
(2,'Security Misconfiguration','security-misconfiguration','Security misconfiguration is the most commonly found issue in web applications. Study default credentials, unnecessary features, improper permissions, error handling that leaks info, missing security headers, and how to audit and harden deployments.','Harden applications against configuration-based attacks.','intermediate',4.0,1,10,1),
(4,'API Security Testing','api-security','Modern applications rely on APIs, but APIs introduce unique security challenges. This course covers REST API security, authentication schemes (API keys, JWT, OAuth), rate limiting, injection in APIs, mass assignment, and systematic API security testing.','Secure and test modern REST APIs.','advanced',6.0,1,11,1),
(4,'Server-Side Request Forgery','ssrf','SSRF allows attackers to make the server issue requests to internal resources. Learn how SSRF works, how to exploit it to access internal services and cloud metadata, bypass techniques, and secure coding patterns that prevent SSRF.','Understand and prevent SSRF in modern applications.','advanced',4.0,1,12,1),
(5,'File Upload Security','file-upload-security','File uploads are high-risk features frequently exploited for remote code execution. Study file type validation, MIME type spoofing, path traversal in filenames, storage security, and how to implement genuinely secure upload handlers.','Make file uploads safe against exploitation.','advanced',3.5,1,13,1),
(4,'Security Testing Methodology','security-testing-method','A systematic approach to security testing: reconnaissance, scanning, enumeration, exploitation, post-exploitation, and reporting. Learn to structure a penetration test, document findings, and communicate risks to technical and non-technical stakeholders.','Conduct structured, professional security assessments.','advanced',8.0,1,14,1),
(4,'Vulnerability Reporting','vulnerability-reporting','Responsible disclosure and professional vulnerability reporting. Learn to write clear, actionable reports with CVSS scoring, proof-of-concept details, impact analysis, and remediation recommendations that help developers fix issues quickly.','Write professional vulnerability reports that get results.','advanced',3.0,1,15,1);

-- Modules for Course 1 (Intro to Cybersecurity)
INSERT INTO `modules` (`course_id`,`title`,`description`,`sort_order`) VALUES
(1,'What is Cybersecurity?','Foundations and definitions',1),
(1,'The Threat Landscape','Types of threats and threat actors',2),
(1,'Core Security Concepts','Key terms and frameworks',3),
(1,'Career Paths in Cybersecurity','Roles, certifications, and opportunities',4);

-- Modules for Course 6 (SQL Injection)
INSERT INTO `modules` (`course_id`,`title`,`description`,`sort_order`) VALUES
(6,'SQL Injection Fundamentals','Understanding how SQL injection works',1),
(6,'Types of SQL Injection','In-band, blind, and out-of-band attacks',2),
(6,'Prevention and Defense','Parameterized queries and input validation',3);

-- Modules for Course 7 (XSS)
INSERT INTO `modules` (`course_id`,`title`,`description`,`sort_order`) VALUES
(7,'XSS Fundamentals','Understanding cross-site scripting',1),
(7,'XSS Prevention Techniques','Output encoding and Content Security Policy',2);

-- Lessons for Course 1
INSERT INTO `lessons` (`module_id`,`course_id`,`title`,`content`,`type`,`duration_mins`,`sort_order`) VALUES
(1,1,'Defining Cybersecurity','<h2>What is Cybersecurity?</h2><p>Cybersecurity is the practice of protecting computer systems, networks, programs, and data from digital attacks, damage, or unauthorized access. As our world becomes increasingly connected, the importance of cybersecurity has grown from a niche technical concern into a critical global priority.</p><h3>Why Cybersecurity Matters</h3><ul><li><strong>Personal impact:</strong> Identity theft, financial fraud, privacy violations</li><li><strong>Business impact:</strong> Data breaches, ransomware, reputational damage</li><li><strong>National impact:</strong> Critical infrastructure attacks, espionage</li></ul><div class="alert alert-info"><strong>Key Insight:</strong> Cybersecurity involves people, processes, and technology working together. The weakest link is often human behavior.</div><h3>Common Terms</h3><table class="table table-dark table-bordered"><thead><tr><th>Term</th><th>Definition</th></tr></thead><tbody><tr><td>Vulnerability</td><td>A weakness that can be exploited</td></tr><tr><td>Threat</td><td>Any potential danger to information</td></tr><tr><td>Exploit</td><td>Code that takes advantage of a vulnerability</td></tr><tr><td>Risk</td><td>Potential for loss when a threat meets a vulnerability</td></tr></tbody></table>','text',20,1),
(1,1,'The Cybersecurity Landscape','<h2>The Cybersecurity Landscape</h2><p>The cybersecurity landscape describes the ever-changing environment of cyber threats, defensive tools, and the organizations involved in both attacking and defending digital systems.</p><h3>Types of Cyber Threats</h3><ul><li><strong>Malware:</strong> Viruses, ransomware, spyware, and trojans</li><li><strong>Phishing:</strong> Deceptive communications tricking users into revealing credentials</li><li><strong>Social Engineering:</strong> Psychological manipulation to gain trust and access</li><li><strong>DoS/DDoS:</strong> Overwhelming systems to make them unavailable</li><li><strong>Zero-Day Attacks:</strong> Exploiting vulnerabilities before patches exist</li></ul><h3>Threat Actors</h3><table class="table table-dark table-bordered"><thead><tr><th>Actor</th><th>Motivation</th><th>Sophistication</th></tr></thead><tbody><tr><td>Script Kiddies</td><td>Fame, curiosity</td><td>Low</td></tr><tr><td>Hacktivists</td><td>Political goals</td><td>Medium</td></tr><tr><td>Cybercriminals</td><td>Financial gain</td><td>High</td></tr><tr><td>Nation-State</td><td>Espionage</td><td>Very High</td></tr></tbody></table>','text',25,2),
(2,1,'Understanding the CIA Triad','<h2>The CIA Triad</h2><p>The CIA Triad is the foundational model of information security, representing the three core goals: Confidentiality, Integrity, and Availability.</p><h3>Confidentiality</h3><p>Ensuring information is accessible only to authorized parties. Violations include data breaches and unauthorized access.</p><h3>Integrity</h3><p>Ensuring information is accurate and has not been tampered with. Violations include data manipulation and man-in-the-middle attacks.</p><h3>Availability</h3><p>Ensuring systems and data are accessible when needed. Violations include DDoS attacks and ransomware.</p><div class="alert alert-info">Every security decision can be evaluated by asking: does this protect Confidentiality, Integrity, or Availability?</div>','text',20,1);

-- Lessons for Course 6 (SQL Injection)
INSERT INTO `lessons` (`module_id`,`course_id`,`title`,`content`,`type`,`duration_mins`,`sort_order`) VALUES
(5,6,'How SQL Injection Works','<h2>SQL Injection: How It Works</h2><p>SQL injection occurs when user-supplied data is incorporated into a SQL query without proper sanitization, allowing attackers to manipulate the query structure.</p><h3>Vulnerable Code Example</h3><div class="terminal"><div class="terminal-header"><span class="dot red"></span><span class="dot yellow"></span><span class="dot green"></span></div><div class="terminal-body"><code class="text-danger">// VULNERABLE - never do this<br>$q = "SELECT * FROM users WHERE email='".$_POST["email"]."'";</code></div></div><h3>What Happens with Injection</h3><p>Input: <code>admin@example.com'' --</code></p><p>Resulting query: <code class="text-warning">SELECT * FROM users WHERE email=''admin@example.com''--</code></p><p>The -- comments out the rest, bypassing password verification entirely.</p><h3>The Safe Alternative</h3><div class="terminal"><div class="terminal-body"><code class="text-success">// SAFE - parameterized query<br>$stmt = $pdo->prepare("SELECT * FROM users WHERE email = ?");<br>$stmt->execute([$email]);</code></div></div>','text',30,1),
(6,6,'Types of SQL Injection','<h2>Types of SQL Injection</h2><h3>In-Band SQLi</h3><p>Uses the same channel for attack and data extraction. Includes Error-Based (extracts data from error messages) and Union-Based (uses UNION to combine results).</p><h3>Blind SQLi</h3><p>No data returned directly. Boolean-Based: infers data from true/false responses. Time-Based: uses SLEEP() to infer information through timing.</p><h3>Out-of-Band SQLi</h3><p>Uses a different channel (DNS, HTTP) to exfiltrate data. Less common but very dangerous.</p><div class="alert alert-warning"><strong>Important:</strong> These techniques are for educational understanding. Only test systems you own or have explicit authorization to test.</div>','text',25,1),
(7,6,'Preventing SQL Injection','<h2>SQL Injection Prevention</h2><h3>Primary Defense: Prepared Statements</h3><div class="terminal"><div class="terminal-body"><code class="text-success">// PDO prepared statements (PHP)<br>$stmt = $pdo->prepare("SELECT * FROM users WHERE id = :id");<br>$stmt->bindValue('':id'', $userId, PDO::PARAM_INT);<br>$stmt->execute();</code></div></div><h3>Defense Checklist</h3><ul><li>Every database query uses prepared statements</li><li>User input is never concatenated into SQL strings</li><li>Database errors are logged, not shown to users</li><li>Database user has minimum required privileges</li><li>Input validation applied as additional layer</li></ul>','text',20,1);

-- Lessons for Course 7 (XSS)
INSERT INTO `lessons` (`module_id`,`course_id`,`title`,`content`,`type`,`duration_mins`,`sort_order`) VALUES
(8,7,'Understanding XSS','<h2>Cross-Site Scripting (XSS)</h2><p>XSS allows attackers to inject malicious scripts into web pages executed by other users'' browsers. It is consistently among the OWASP Top 10 vulnerabilities.</p><h3>Three Types</h3><ul><li><strong>Reflected XSS:</strong> Payload in the request, immediately reflected back</li><li><strong>Stored XSS:</strong> Payload stored in the database, served to multiple users</li><li><strong>DOM-Based XSS:</strong> Payload manipulates the DOM without going through the server</li></ul><h3>Prevention: Output Encoding</h3><div class="terminal"><div class="terminal-body"><code class="text-danger">// VULNERABLE<br>echo $_GET[''name''];</code><br><br><code class="text-success">// SAFE<br>echo htmlspecialchars($_GET[''name''], ENT_QUOTES, ''UTF-8'');</code></div></div>','text',25,1),
(9,7,'XSS Prevention Deep Dive','<h2>Preventing XSS Effectively</h2><h3>Context-Aware Encoding</h3><p>The encoding method depends on where the output appears in HTML:</p><ul><li><strong>HTML content:</strong> htmlspecialchars()</li><li><strong>HTML attributes:</strong> htmlspecialchars() with ENT_QUOTES</li><li><strong>JavaScript:</strong> json_encode() or strict allow-listing</li><li><strong>URLs:</strong> urlencode()</li></ul><h3>Content Security Policy (CSP)</h3><p>The Content-Security-Policy header restricts which scripts can execute, providing defense-in-depth against XSS.</p><div class="terminal"><div class="terminal-body"><code class="text-success">header("Content-Security-Policy: default-src ''self''; script-src ''self''");</code></div></div>','text',20,1);

-- Labs
INSERT INTO `labs` (`course_id`,`title`,`slug`,`description`,`objectives`,`difficulty`,`lab_type`,`is_published`,`sort_order`) VALUES
(6,'SQL Injection Awareness Lab','sql-injection-lab','Experience SQL injection in a completely safe fictional simulation. Learn to recognize injection patterns and see how parameterized queries prevent attacks.','Identify SQL injection patterns;Understand vulnerable vs safe queries;See how parameterized queries prevent injection','intermediate','simulation',1,1),
(7,'XSS Awareness Lab','xss-lab','Explore cross-site scripting in an isolated simulation. Understand how XSS payloads work and how output encoding prevents script injection.','Identify XSS payloads;Understand unsafe vs safe rendering;Apply htmlspecialchars() encoding','intermediate','simulation',1,2),
(8,'Authentication Security Lab','auth-security-lab','Analyze authentication implementations and learn what makes authentication systems secure or vulnerable to attack.','Identify weak authentication patterns;Understand session fixation;Learn about password storage security','intermediate','simulation',1,3),
(9,'IDOR Awareness Lab','idor-lab','See how Insecure Direct Object Reference vulnerabilities work in a fictional multi-user simulation, and how server-side authorization checks prevent unauthorized access.','Understand IDOR mechanics;See how missing authorization leads to data exposure;Implement server-side authorization','intermediate','simulation',1,4),
(NULL,'HTTP Security Headers Lab','http-headers-lab','Learn about HTTP security headers that protect web applications from common attacks. Understand what each header does and how to configure them correctly.','Identify essential security headers;Understand each header''s protection;Learn correct header configuration','beginner','reference',1,5),
(NULL,'Password Security Lab','password-lab','Explore password security: strength analysis, common weak passwords, and how password hashing protects stored credentials.','Analyze password strength;Understand hashing vs encryption;Recognize common weak passwords','beginner','simulation',1,6);

-- Achievements
INSERT INTO `achievements` (`name`,`description`,`icon`,`badge_color`,`criteria`) VALUES
('First Login','Welcome to CyberLab Ethiopia! Your security journey begins.','🎉','#00d4ff','first_login'),
('Course Enrolled','You enrolled in your first course. Knowledge is power!','📚','#1a6ef7','first_enrollment'),
('First Lesson Done','You completed your first lesson. Keep the momentum going!','✅','#00ff88','first_lesson'),
('Quiz Champion','Scored 100% on a quiz. Outstanding knowledge!','🏆','#ffd700','quiz_perfect'),
('Lab Explorer','Completed your first interactive security lab.','🔬','#a855f7','first_lab'),
('SQL Defender','Completed the SQL Injection course.','🛡️','#ff6b35','course_6'),
('XSS Guardian','Completed the Cross-Site Scripting course.','⚡','#00d4ff','course_7'),
('Security Enthusiast','Completed 5 or more courses.','🌟','#ffd700','five_courses'),
('Persistent Learner','Logged in 7 days in a row.','🔥','#ff4757','streak_7');

-- Quizzes
INSERT INTO `quizzes` (`course_id`,`title`,`description`,`passing_score`,`time_limit_mins`,`max_attempts`) VALUES
(1,'Cybersecurity Foundations Quiz','Test your understanding of fundamental cybersecurity concepts.',70,15,3),
(6,'SQL Injection Quiz','Demonstrate your knowledge of SQL injection vulnerabilities and prevention.',75,20,3),
(7,'XSS Knowledge Check','Test your understanding of cross-site scripting attacks and defenses.',70,15,3);

-- Questions for Quiz 1 (Cybersecurity Fundamentals)
INSERT INTO `questions` (`quiz_id`,`question`,`explanation`,`points`,`sort_order`) VALUES
(1,'Which of the following BEST defines cybersecurity?','Cybersecurity is the broad practice of protecting digital systems, networks, and data — not just antivirus or internet security alone.',1,1),
(1,'What does CIA stand for in the CIA Triad?','Confidentiality, Integrity, Availability is the foundational security framework. All other options are incorrect acronyms.',1,2),
(1,'Which threat actor is primarily motivated by financial gain?','Cybercriminals focus on financial gain through ransomware, fraud, and data theft. Nation-states focus on espionage, hacktivists on ideology.',1,3),
(1,'A software weakness exploitable by attackers is called a:','A vulnerability is a specific flaw. A threat is a potential danger. A risk combines threat and vulnerability. An exploit is the tool used to abuse a vulnerability.',1,4),
(1,'Which is a classic example of a social engineering attack?','Phishing uses deception to trick people into revealing credentials. DDoS, port scanning, and buffer overflow are technical attacks, not social engineering.',1,5);

INSERT INTO `answer_options` (`question_id`,`option_text`,`is_correct`,`sort_order`) VALUES
(1,'Installing antivirus software on all computers',0,1),(1,'Protecting systems, networks, and data from digital attacks',1,2),(1,'Only securing internet connections',0,3),(1,'Using strong passwords for all accounts',0,4),
(2,'Confidentiality, Integrity, Availability',1,1),(2,'Control, Investigation, Analysis',0,2),(2,'Cryptography, Identity, Authentication',0,3),(2,'Compliance, Intrusion, Audit',0,4),
(3,'Nation-state actors',0,1),(3,'Hacktivists',0,2),(3,'Cybercriminals',1,3),(3,'Script kiddies',0,4),
(4,'A threat',0,1),(4,'A vulnerability',1,2),(4,'A risk',0,3),(4,'An exploit',0,4),
(5,'A distributed denial-of-service attack',0,1),(5,'A phishing email impersonating a bank',1,2),(5,'Port scanning a network',0,3),(5,'Exploiting a buffer overflow',0,4);

-- Questions for Quiz 2 (SQL Injection)
INSERT INTO `questions` (`quiz_id`,`question`,`explanation`,`points`,`sort_order`) VALUES
(2,'What is the PRIMARY cause of SQL injection vulnerabilities?','SQLi occurs when user input is concatenated directly into SQL queries, allowing input to change the query structure.',2,1),
(2,'Which defense is MOST effective against SQL injection?','Prepared statements completely separate code from data, making injection structurally impossible. WAFs and validation are supplementary.',2,2),
(2,'In blind SQL injection, the attacker:','Blind SQLi infers information from application behavior (true/false responses or timing) rather than seeing data directly.',2,3),
(2,'Which PHP code is SAFE from SQL injection?','PDO prepared statements with bound parameters prevent SQLi. String concatenation in SQL is always vulnerable.',2,4);

INSERT INTO `answer_options` (`question_id`,`option_text`,`is_correct`,`sort_order`) VALUES
(6,'Weak passwords in the database',0,1),(6,'Concatenating user input directly into SQL queries',1,2),(6,'Not using HTTPS',0,3),(6,'Missing firewall rules',0,4),
(7,'Input validation only',0,1),(7,'Web Application Firewall (WAF)',0,2),(7,'Parameterized queries / prepared statements',1,3),(7,'Storing passwords in MD5',0,4),
(8,'Sees all database contents immediately',0,1),(8,'Infers information from application responses without seeing data directly',1,2),(8,'Can only delete records',0,3),(8,'Needs physical server access',0,4),
(9,'SELECT * FROM users WHERE email = \''. $_POST[''email''] .'\'',0,1),(9,'$stmt = $pdo->prepare("SELECT * FROM users WHERE id = ?"); $stmt->execute([$id]);',1,2),(9,'SELECT * FROM users WHERE id = {$_GET[''id'']}',0,3),(9,'mysqli_query($conn, "SELECT * FROM users WHERE name=" . $name)',0,4);

-- Sample enrollments for demo students
INSERT INTO `enrollments` (`user_id`,`course_id`,`progress`) VALUES (2,1,66),(2,6,33),(3,1,33),(4,4,100);

-- Sample lesson progress
INSERT INTO `lesson_progress` (`user_id`,`lesson_id`,`course_id`,`completed`,`completed_at`) VALUES
(2,1,1,1,NOW()),(2,2,1,1,NOW()),(2,3,1,1,NOW()),(2,4,6,1,NOW()),(3,1,1,1,NOW()),(4,1,1,1,NOW());

-- Sample quiz attempts
INSERT INTO `quiz_attempts` (`user_id`,`quiz_id`,`score`,`max_score`,`passed`,`completed_at`) VALUES
(2,1,80.00,100,1,NOW()),(3,1,60.00,100,0,NOW()),(2,2,75.00,100,1,NOW());

-- Achievements for demo users
INSERT INTO `user_achievements` (`user_id`,`achievement_id`) VALUES (2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(4,1);

-- Lab progress for demo users
INSERT INTO `lab_progress` (`user_id`,`lab_id`,`completed`,`score`,`attempts`,`completed_at`) VALUES
(2,1,1,85,2,NOW()),(2,5,1,100,1,NOW()),(3,5,0,0,1,NULL);

-- Sample feedback
INSERT INTO `feedback` (`user_id`,`name`,`email`,`subject`,`message`) VALUES
(2,'Abebe Tadesse','abebe@student.local','General Feedback','The platform is excellent for learning cybersecurity. The interactive labs make it much easier to understand real-world vulnerabilities than just reading text.'),
(3,'Tigist Haile','tigist@student.local','Course Request','Could you add a course on wireless network security? It would be very useful for students studying networking in Ethiopia.'),
(NULL,'Anonymous Visitor','visitor@example.com','General Inquiry','How can I enroll as a student? The platform looks very professional and well-designed.');
