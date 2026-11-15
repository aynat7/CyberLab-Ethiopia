import os
import sys
import django

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from courses.models import Resource

def seed_resources():
    resources_data = [
        {
            'title': 'OWASP Top 10 Web Application Security Reference',
            'slug': 'owasp-top-10-reference',
            'category': 'Web Security',
            'resource_type': Resource.TYPE_STANDARD,
            'description': 'Comprehensive overview of the critical security risks to web applications including Broken Access Control, Cryptographic Failures, and Injections.',
            'url': 'https://owasp.org/www-project-top-ten/',
            'is_external': True,
        },
        {
            'title': 'SQL Injection Prevention & Query Parameterization Cheat Sheet',
            'slug': 'sql-injection-prevention-cheatsheet',
            'category': 'Database Security',
            'resource_type': Resource.TYPE_CHEATSHEET,
            'description': 'Best practices for neutralizing SQL injection using Django ORM, prepared statements, parameterized queries, and least privilege database accounts.',
            'url': '/labs/sql-injection-auth-bypass/',
            'is_external': False,
        },
        {
            'title': 'Cross-Site Scripting (XSS) Defense & CSP Header Guidelines',
            'slug': 'xss-defense-csp-cheatsheet',
            'category': 'Web Security',
            'resource_type': Resource.TYPE_CHEATSHEET,
            'description': 'Defense in depth guidelines for context-aware HTML escaping, DOM sanitization, HttpOnly cookies, and strict Content-Security-Policy headers.',
            'url': '/labs/reflected-xss-exploitation/',
            'is_external': False,
        },
        {
            'title': 'NIST Cybersecurity Framework 2.0 Quick Implementation Guide',
            'slug': 'nist-csf-2-guide',
            'category': 'Governance & Risk',
            'resource_type': Resource.TYPE_STANDARD,
            'description': 'Guidance across the 6 core pillars: Govern, Identify, Protect, Detect, Respond, and Recover for enterprise and institutional resilience.',
            'url': 'https://www.nist.gov/cyberframework',
            'is_external': True,
        },
        {
            'title': 'Linux System Hardening & File Permissions Security Checklist',
            'slug': 'linux-system-hardening-checklist',
            'category': 'Linux Security',
            'resource_type': Resource.TYPE_CHEATSHEET,
            'description': 'Essential Linux security tasks including chmod/chown least privilege, SSH key-only authentication, sudoers restrictions, and firewall rules.',
            'url': '/labs/linux-permissions-security/',
            'is_external': False,
        },
        {
            'title': 'HTTP Security Headers Implementation Handbook',
            'slug': 'http-security-headers-handbook',
            'category': 'Network & Web Security',
            'resource_type': Resource.TYPE_GUIDE,
            'description': 'Detailed breakdown of modern headers: Strict-Transport-Security (HSTS), X-Content-Type-Options, X-Frame-Options, and Referrer-Policy.',
            'url': '/labs/http-security-headers/',
            'is_external': False,
        },
        {
            'title': 'Wireshark Network Packet Analysis Guide',
            'slug': 'wireshark-network-analysis-guide',
            'category': 'Network Security Fundamentals',
            'resource_type': Resource.TYPE_TOOL,
            'description': 'Practical packet sniffing, filter syntax, TCP three-way handshake inspection, and anomaly detection workflows.',
            'url': '/labs/network-reconnaissance-nmap/',
            'is_external': False,
        },
        {
            'title': 'Insecure Direct Object Reference (IDOR) Testing Methodology',
            'slug': 'idor-testing-methodology-guide',
            'category': 'Access Control',
            'resource_type': Resource.TYPE_GUIDE,
            'description': 'Systematic authorization testing for UUID/integer object parameter manipulation and broken multi-tenant access controls.',
            'url': '/labs/idor-user-data-leak/',
            'is_external': False,
        },
    ]

    for item in resources_data:
        r, created = Resource.objects.update_or_create(
            slug=item['slug'],
            defaults=item
        )
        print(f"{'Created' if created else 'Updated'}: {r.title}")

    print(f"Total Resources now: {Resource.objects.count()}")

if __name__ == '__main__':
    seed_resources()

