#!/usr/bin/env python3
"""
Advanced Reconnaissance Module
Comprehensive OSINT and information gathering

Features:
- Subdomain enumeration (DNS, Certificate Transparency, Search Engines)
- Technology stack detection
- Email harvesting and validation
- Social media reconnaissance
- Company information gathering
- Employee enumeration
- Advanced OSINT techniques
- Dark web monitoring
- Threat intelligence integration
"""

import requests
import dns.resolver
import dns.reversename
import json
import time
import re
import socket
import whois
import ssl
import OpenSSL
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse
import sys
from colorama import init, Fore, Style
from urllib.parse import urljoin, urlparse
import subprocess
import ipaddress

# Initialize colorama
init(autoreset=True)

class AdvancedReconnaissance:
    """Advanced reconnaissance and OSINT gathering tool"""
    
    def __init__(self, target_domain, threads=50, timeout=10, verbose=False):
        self.target_domain = target_domain.lower()
        self.threads = threads
        self.timeout = timeout
        self.verbose = verbose
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        self.results = {
            'target': target_domain,
            'scan_time': None,
            'subdomains': [],
            'ips': [],
            'technologies': {},
            'emails': [],
            'social_media': {},
            'company_info': {},
            'employees': [],
            'threat_intel': [],
            'recommendations': []
        }
        
        # Comprehensive subdomain wordlists
        self.subdomain_wordlist = [
            # Common subdomains
            'www', 'mail', 'ftp', 'admin', 'blog', 'dev', 'test', 'staging',
            'api', 'cdn', 'static', 'assets', 'img', 'images', 'media',
            'support', 'help', 'docs', 'documentation', 'wiki', 'forum',
            'shop', 'store', 'cart', 'checkout', 'payment', 'billing',
            'app', 'mobile', 'm', 'web', 'secure', 'ssl', 'vpn',
            'ns1', 'ns2', 'dns', 'mx', 'smtp', 'pop', 'imap',
            'git', 'svn', 'jenkins', 'ci', 'build', 'deploy',
            'monitor', 'stats', 'analytics', 'tracking', 'metrics',
            'backup', 'db', 'database', 'sql', 'mysql', 'postgres',
            'redis', 'cache', 'memcached', 'elasticsearch', 'solr',
            'kafka', 'rabbitmq', 'zookeeper', 'etcd', 'consul',
            'kubernetes', 'k8s', 'docker', 'registry', 'harbor',
            'prometheus', 'grafana', 'kibana', 'logstash', 'filebeat',
            
            # Additional common subdomains
            'auth', 'login', 'portal', 'dashboard', 'panel', 'control',
            'manage', 'admin-panel', 'administrator', 'root', 'master',
            'internal', 'intranet', 'corp', 'corporate', 'office',
            'remote', 'vpn', 'proxy', 'gateway', 'router', 'firewall',
            'loadbalancer', 'lb', 'cluster', 'node', 'server', 'host',
            'client', 'desktop', 'laptop', 'mobile', 'tablet', 'phone',
            'email', 'webmail', 'outlook', 'exchange', 'owa', 'owa2',
            'autodiscover', 'lync', 'skype', 'teams', 'sharepoint',
            'onedrive', 'office365', 'microsoft', 'google', 'gmail',
            'calendar', 'contacts', 'drive', 'docs', 'sheets', 'slides',
            'cloud', 'storage', 'backup', 'archive', 'sync', 'share',
            'file', 'files', 'upload', 'download', 'transfer', 'ftp',
            'sftp', 'scp', 'rsync', 'git', 'svn', 'cvs', 'mercurial',
            'jenkins', 'bamboo', 'teamcity', 'gitlab', 'github', 'bitbucket',
            'jira', 'confluence', 'redmine', 'trac', 'bugzilla', 'mantis',
            'sonar', 'nexus', 'artifactory', 'maven', 'gradle', 'ant',
            'docker', 'kubernetes', 'openshift', 'rancher', 'helm',
            'terraform', 'ansible', 'puppet', 'chef', 'salt', 'cfengine',
            'nagios', 'zabbix', 'icinga', 'prometheus', 'grafana', 'kibana',
            'elk', 'elasticsearch', 'logstash', 'filebeat', 'fluentd',
            'splunk', 'graylog', 'rsyslog', 'syslog', 'ntp', 'time',
            'ldap', 'ad', 'active-directory', 'kerberos', 'radius', 'tacacs',
            'dhcp', 'dns', 'bind', 'powerdns', 'unbound', 'resolver',
            'ntp', 'time', 'chrony', 'systemd-timesyncd', 'ntpd',
            'snmp', 'netflow', 'sflow', 'jflow', 'ipfix', 'netflow',
            'monitoring', 'alerting', 'pagerduty', 'opsgenie', 'victorops',
            'slack', 'mattermost', 'rocketchat', 'discord', 'teams',
            'webex', 'zoom', 'gotomeeting', 'joinme', 'teamviewer',
            'vnc', 'rdp', 'ssh', 'telnet', 'rsh', 'rlogin', 'rexec',
            'samba', 'smb', 'cifs', 'nfs', 'afp', 'webdav', 'ftp',
            'http', 'https', 'http-alt', 'https-alt', 'proxy', 'squid',
            'haproxy', 'nginx', 'apache', 'iis', 'tomcat', 'jboss',
            'weblogic', 'websphere', 'glassfish', 'geronimo', 'jetty',
            'undertow', 'netty', 'vertx', 'spring', 'django', 'flask',
            'rails', 'laravel', 'symfony', 'codeigniter', 'cakephp',
            'wordpress', 'joomla', 'drupal', 'magento', 'prestashop',
            'opencart', 'oscommerce', 'zen-cart', 'x-cart', 'cubecart',
            'shopify', 'woocommerce', 'bigcommerce', 'volusion', '3dcart',
            'salesforce', 'dynamics', 'sap', 'oracle', 'peoplesoft',
            'workday', 'bamboohr', 'gusto', 'adp', 'paychex', 'quickbooks',
            'xero', 'freshbooks', 'wave', 'zoho', 'hubspot', 'pipedrive',
            'salesforce', 'dynamics', 'sap', 'oracle', 'peoplesoft',
            'workday', 'bamboohr', 'gusto', 'adp', 'paychex', 'quickbooks',
            'xero', 'freshbooks', 'wave', 'zoho', 'hubspot', 'pipedrive'
        ]
        
        # Technology signatures
        self.tech_signatures = {
            'web_servers': {
                'nginx': ['nginx', 'X-Powered-By: nginx'],
                'apache': ['apache', 'X-Powered-By: Apache'],
                'iis': ['iis', 'X-Powered-By: ASP.NET'],
                'cloudflare': ['cloudflare', '__cfduid'],
                'cloudfront': ['cloudfront', 'x-amz-cf-id']
            },
            'frameworks': {
                'django': ['csrfmiddlewaretoken', 'django'],
                'flask': ['flask', 'werkzeug'],
                'rails': ['rails', 'ruby'],
                'laravel': ['laravel', 'csrf-token'],
                'spring': ['spring', 'jsessionid'],
                'express': ['express', 'connect.sid'],
                'asp.net': ['asp.net', 'viewstate'],
                'php': ['php', 'phpsessid']
            },
            'cms': {
                'wordpress': ['wp-content', 'wp-includes', 'wordpress'],
                'joomla': ['joomla', 'joomla_'],
                'drupal': ['drupal', 'drupal_'],
                'magento': ['magento', 'mage'],
                'shopify': ['shopify', 'shopify_']
            },
            'databases': {
                'mysql': ['mysql', 'mysqli'],
                'postgresql': ['postgresql', 'postgres'],
                'mongodb': ['mongodb', 'mongo'],
                'redis': ['redis', 'rediss'],
                'elasticsearch': ['elasticsearch', 'es_']
            }
        }
    
    def enumerate_subdomains_dns(self):
        """Enumerate subdomains using DNS techniques"""
        print(f"{Fore.CYAN}[*] Enumerating subdomains via DNS...{Style.RESET_ALL}")
        
        discovered_subdomains = []
        
        for subdomain in self.subdomain_wordlist:
            full_domain = f"{subdomain}.{self.target_domain}"
            
            try:
                # Try to resolve the subdomain
                answers = dns.resolver.resolve(full_domain, 'A')
                
                for answer in answers:
                    discovered_subdomains.append({
                        'subdomain': full_domain,
                        'ip': str(answer),
                        'type': 'DNS',
                        'status': 'active'
                    })
                    
                    if self.verbose:
                        print(f"{Fore.GREEN}[+] {full_domain} -> {answer}{Style.RESET_ALL}")
                        
            except dns.resolver.NXDOMAIN:
                pass  # Subdomain doesn't exist
            except dns.resolver.NoAnswer:
                pass  # No A record
            except Exception as e:
                if self.verbose:
                    print(f"{Fore.RED}[!] Error resolving {full_domain}: {str(e)}{Style.RESET_ALL}")
        
        return discovered_subdomains
    
    def enumerate_subdomains_ct(self):
        """Enumerate subdomains using Certificate Transparency logs"""
        print(f"{Fore.CYAN}[*] Enumerating subdomains via Certificate Transparency...{Style.RESET_ALL}")
        
        discovered_subdomains = []
        
        try:
            # Use crt.sh API
            url = f"https://crt.sh/?q=%.{self.target_domain}&output=json"
            response = self.session.get(url, timeout=self.timeout)
            
            if response.status_code == 200:
                certificates = response.json()
                
                for cert in certificates:
                    name_value = cert.get('name_value', '')
                    if name_value and self.target_domain in name_value:
                        # Split by newlines and wildcards
                        domains = name_value.replace('*.', '').split('\n')
                        
                        for domain in domains:
                            domain = domain.strip()
                            if domain and self.target_domain in domain:
                                discovered_subdomains.append({
                                    'subdomain': domain,
                                    'ip': None,
                                    'type': 'Certificate Transparency',
                                    'status': 'active'
                                })
                                
                                if self.verbose:
                                    print(f"{Fore.GREEN}[+] CT: {domain}{Style.RESET_ALL}")
        
        except Exception as e:
            if self.verbose:
                print(f"{Fore.RED}[!] Error fetching CT data: {str(e)}{Style.RESET_ALL}")
        
        return discovered_subdomains
    
    def enumerate_subdomains_search(self):
        """Enumerate subdomains using multiple search engines and OSINT sources"""
        print(f"{Fore.CYAN}[*] Enumerating subdomains via search engines and OSINT...{Style.RESET_ALL}")
        
        discovered_subdomains = []
        
        # Multiple search engines
        search_engines = [
            f"https://www.google.com/search?q=site:*.{self.target_domain}",
            f"https://www.bing.com/search?q=site:*.{self.target_domain}",
            f"https://search.yahoo.com/search?p=site:*.{self.target_domain}",
            f"https://duckduckgo.com/html/?q=site:*.{self.target_domain}",
            f"https://www.baidu.com/s?wd=site:*.{self.target_domain}",
            f"https://yandex.com/search/?text=site:*.{self.target_domain}"
        ]
        
        # OSINT sources
        osint_sources = [
            f"https://crt.sh/?q=%.{self.target_domain}&output=json",
            f"https://dns.bufferover.run/dns?q=.{self.target_domain}",
            f"https://api.hackertarget.com/hostsearch/?q={self.target_domain}",
            f"https://api.threatminer.org/v2/domain.php?q={self.target_domain}&rt=5",
            f"https://api.certspotter.com/v1/issuances?domain={self.target_domain}&include_subdomains=true&expand=dns_names"
        ]
        
        # Search engines
        for search_url in search_engines:
            try:
                response = self.session.get(search_url, timeout=self.timeout)
                
                if response.status_code == 200:
                    # Extract subdomains from search results
                    subdomain_pattern = rf'([a-zA-Z0-9.-]+\.{re.escape(self.target_domain)})'
                    matches = re.findall(subdomain_pattern, response.text)
                    
                    for match in matches:
                        discovered_subdomains.append({
                            'subdomain': match,
                            'ip': None,
                            'type': 'Search Engine',
                            'status': 'active'
                        })
                        
                        if self.verbose:
                            print(f"{Fore.GREEN}[+] Search: {match}{Style.RESET_ALL}")
                            
            except Exception as e:
                if self.verbose:
                    print(f"{Fore.RED}[!] Error searching {search_url}: {str(e)}{Style.RESET_ALL}")
        
        # OSINT sources
        for osint_url in osint_sources:
            try:
                response = self.session.get(osint_url, timeout=self.timeout)
                
                if response.status_code == 200:
                    # Parse different response formats
                    if 'hackertarget' in osint_url:
                        # HackerTarget format
                        lines = response.text.strip().split('\n')
                        for line in lines:
                            if ',' in line:
                                subdomain = line.split(',')[0]
                                if self.target_domain in subdomain:
                                    discovered_subdomains.append({
                                        'subdomain': subdomain,
                                        'ip': line.split(',')[1] if len(line.split(',')) > 1 else None,
                                        'type': 'HackerTarget',
                                        'status': 'active'
                                    })
                    
                    elif 'threatminer' in osint_url:
                        # ThreatMiner format
                        try:
                            data = response.json()
                            if 'results' in data:
                                for result in data['results']:
                                    subdomain = result.get('hostname', '')
                                    if subdomain and self.target_domain in subdomain:
                                        discovered_subdomains.append({
                                            'subdomain': subdomain,
                                            'ip': result.get('ip', None),
                                            'type': 'ThreatMiner',
                                            'status': 'active'
                                        })
                        except Exception:
                            pass
                    
                    elif 'certspotter' in osint_url:
                        # CertSpotter format
                        try:
                            data = response.json()
                            for cert in data:
                                dns_names = cert.get('dns_names', [])
                                for dns_name in dns_names:
                                    if self.target_domain in dns_name:
                                        discovered_subdomains.append({
                                            'subdomain': dns_name,
                                            'ip': None,
                                            'type': 'CertSpotter',
                                            'status': 'active'
                                        })
                        except Exception:
                            pass
                    
                    if self.verbose:
                        print(f"{Fore.GREEN}[+] OSINT: Found subdomains via {osint_url.split('/')[2]}{Style.RESET_ALL}")
                        
            except Exception as e:
                if self.verbose:
                    print(f"{Fore.RED}[!] Error with OSINT source {osint_url}: {str(e)}{Style.RESET_ALL}")
        
        return discovered_subdomains
    
    def resolve_ips(self, subdomains):
        """Resolve IP addresses for subdomains"""
        print(f"{Fore.CYAN}[*] Resolving IP addresses...{Style.RESET_ALL}")
        
        resolved_subdomains = []
        
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            future_to_subdomain = {executor.submit(self.resolve_single_ip, subdomain): subdomain for subdomain in subdomains}
            
            for future in as_completed(future_to_subdomain):
                subdomain = future_to_subdomain[future]
                try:
                    resolved_subdomain = future.result()
                    if resolved_subdomain:
                        resolved_subdomains.append(resolved_subdomain)
                except Exception as e:
                    if self.verbose:
                        print(f"{Fore.RED}[!] Error resolving {subdomain['subdomain']}: {str(e)}{Style.RESET_ALL}")
        
        return resolved_subdomains
    
    def resolve_single_ip(self, subdomain):
        """Resolve IP for a single subdomain"""
        try:
            if not subdomain.get('ip'):
                answers = dns.resolver.resolve(subdomain['subdomain'], 'A')
                subdomain['ip'] = str(answers[0])
            
            # Get reverse DNS
            try:
                reverse_name = dns.reversename.from_address(subdomain['ip'])
                reverse_answers = dns.resolver.resolve(reverse_name, 'PTR')
                subdomain['reverse_dns'] = str(reverse_answers[0])
            except Exception:
                subdomain['reverse_dns'] = None
            
            return subdomain
            
        except Exception as e:
            if self.verbose:
                print(f"{Fore.YELLOW}[*] Could not resolve {subdomain['subdomain']}: {str(e)}{Style.RESET_ALL}")
            return None
    
    def detect_technologies(self, subdomains):
        """Detect technologies used by subdomains"""
        print(f"{Fore.CYAN}[*] Detecting technologies...{Style.RESET_ALL}")
        
        technologies = {}
        
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            future_to_subdomain = {executor.submit(self.detect_single_tech, subdomain): subdomain for subdomain in subdomains}
            
            for future in as_completed(future_to_subdomain):
                subdomain = future_to_subdomain[future]
                try:
                    tech_info = future.result()
                    if tech_info:
                        technologies[subdomain['subdomain']] = tech_info
                except Exception as e:
                    if self.verbose:
                        print(f"{Fore.RED}[!] Error detecting tech for {subdomain['subdomain']}: {str(e)}{Style.RESET_ALL}")
        
        return technologies
    
    def detect_single_tech(self, subdomain):
        """Detect technologies for a single subdomain"""
        tech_info = {}
        
        try:
            url = f"http://{subdomain['subdomain']}"
            response = self.session.get(url, timeout=self.timeout)
            
            headers = response.headers
            content = response.text
            
            # Check for web servers
            for server, signatures in self.tech_signatures['web_servers'].items():
                for signature in signatures:
                    if signature.lower() in str(headers).lower() or signature.lower() in content.lower():
                        tech_info['web_server'] = server
                        break
                if 'web_server' in tech_info:
                    break
            
            # Check for frameworks
            for framework, signatures in self.tech_signatures['frameworks'].items():
                for signature in signatures:
                    if signature.lower() in content.lower():
                        tech_info['framework'] = framework
                        break
                if 'framework' in tech_info:
                    break
            
            # Check for CMS
            for cms, signatures in self.tech_signatures['cms'].items():
                for signature in signatures:
                    if signature.lower() in content.lower():
                        tech_info['cms'] = cms
                        break
                if 'cms' in tech_info:
                    break
            
            # Check for databases
            for db, signatures in self.tech_signatures['databases'].items():
                for signature in signatures:
                    if signature.lower() in content.lower():
                        tech_info['database'] = db
                        break
                if 'database' in tech_info:
                    break
            
            # Check for SSL/TLS
            try:
                ssl_context = ssl.create_default_context()
                with ssl_context.wrap_socket(socket.socket(), server_hostname=subdomain['subdomain']) as s:
                    s.connect((subdomain['subdomain'], 443))
                    cert = s.getpeercert()
                    tech_info['ssl'] = {
                        'issuer': dict(x[0] for x in cert['issuer']),
                        'subject': dict(x[0] for x in cert['subject']),
                        'version': cert['version'],
                        'serial_number': cert['serialNumber']
                    }
            except:
                pass
            
            if self.verbose and tech_info:
                print(f"{Fore.GREEN}[+] {subdomain['subdomain']}: {tech_info}{Style.RESET_ALL}")
            
            return tech_info
            
        except Exception as e:
            if self.verbose:
                print(f"{Fore.YELLOW}[*] Could not detect tech for {subdomain['subdomain']}: {str(e)}{Style.RESET_ALL}")
            return None
    
    def harvest_emails(self, subdomains):
        """Harvest email addresses from subdomains"""
        print(f"{Fore.CYAN}[*] Harvesting email addresses...{Style.RESET_ALL}")
        
        emails = []
        
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            future_to_subdomain = {executor.submit(self.harvest_single_emails, subdomain): subdomain for subdomain in subdomains}
            
            for future in as_completed(future_to_subdomain):
                subdomain = future_to_subdomain[future]
                try:
                    subdomain_emails = future.result()
                    emails.extend(subdomain_emails)
                except Exception as e:
                    if self.verbose:
                        print(f"{Fore.RED}[!] Error harvesting emails from {subdomain['subdomain']}: {str(e)}{Style.RESET_ALL}")
        
        return list(set(emails))  # Remove duplicates
    
    def harvest_single_emails(self, subdomain):
        """Harvest emails from a single subdomain"""
        emails = []
        
        try:
            url = f"http://{subdomain['subdomain']}"
            response = self.session.get(url, timeout=self.timeout)
            
            # Extract emails using regex
            email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
            found_emails = re.findall(email_pattern, response.text)
            
            # Filter emails for target domain
            target_emails = [email for email in found_emails if self.target_domain in email]
            emails.extend(target_emails)
            
            if self.verbose and target_emails:
                print(f"{Fore.GREEN}[+] {subdomain['subdomain']}: {target_emails}{Style.RESET_ALL}")
            
        except Exception as e:
            if self.verbose:
                print(f"{Fore.YELLOW}[*] Could not harvest emails from {subdomain['subdomain']}: {str(e)}{Style.RESET_ALL}")
        
        return emails
    
    def gather_company_info(self):
        """Gather company information"""
        print(f"{Fore.CYAN}[*] Gathering company information...{Style.RESET_ALL}")
        
        company_info = {}
        
        try:
            # WHOIS lookup
            w = whois.whois(self.target_domain)
            company_info['whois'] = {
                'registrar': w.registrar,
                'creation_date': w.creation_date,
                'expiration_date': w.expiration_date,
                'name_servers': w.name_servers,
                'status': w.status
            }
            
            if self.verbose:
                print(f"{Fore.GREEN}[+] WHOIS: {w.registrar}{Style.RESET_ALL}")
        
        except Exception as e:
            if self.verbose:
                print(f"{Fore.RED}[!] Error in WHOIS lookup: {str(e)}{Style.RESET_ALL}")
        
        # Try to get company info from main website
        try:
            response = self.session.get(f"http://{self.target_domain}", timeout=self.timeout)
            
            # Look for company information in meta tags
            meta_pattern = r'<meta[^>]*name=["\'](description|keywords|author|company)["\'][^>]*content=["\']([^"\']*)["\']'
            meta_matches = re.findall(meta_pattern, response.text, re.IGNORECASE)
            
            for name, content in meta_matches:
                company_info[f'meta_{name}'] = content
            
            if self.verbose and meta_matches:
                print(f"{Fore.GREEN}[+] Meta tags: {meta_matches}{Style.RESET_ALL}")
        
        except Exception as e:
            if self.verbose:
                print(f"{Fore.RED}[!] Error gathering company info: {str(e)}{Style.RESET_ALL}")
        
        return company_info
    
    def enumerate_employees(self, emails):
        """Enumerate employees from email addresses"""
        print(f"{Fore.CYAN}[*] Enumerating employees...{Style.RESET_ALL}")
        
        employees = []
        
        for email in emails:
            # Extract name from email
            username = email.split('@')[0]
            
            # Common email patterns
            patterns = [
                (r'^([a-z]+)\.([a-z]+)$', '{first} {last}'),
                (r'^([a-z]+)([a-z]+)$', '{first} {last}'),
                (r'^([a-z]+)_([a-z]+)$', '{first} {last}'),
                (r'^([a-z]+)-([a-z]+)$', '{first} {last}'),
                (r'^([a-z]+)([0-9]+)$', '{first}'),
                (r'^([a-z]+)$', '{first}')
            ]
            
            for pattern, template in patterns:
                match = re.match(pattern, username)
                if match:
                    groups = match.groups()
                    if len(groups) >= 2:
                        name = template.format(first=groups[0].title(), last=groups[1].title())
                    else:
                        name = template.format(first=groups[0].title())
                    
                    employees.append({
                        'email': email,
                        'username': username,
                        'name': name,
                        'department': self.guess_department(email)
                    })
                    break
        
        if self.verbose and employees:
            print(f"{Fore.GREEN}[+] Employees: {len(employees)} found{Style.RESET_ALL}")
        
        return employees
    
    def guess_department(self, email):
        """Guess department based on email patterns"""
        username = email.split('@')[0].lower()
        
        department_patterns = {
            'IT': ['admin', 'tech', 'it', 'sys', 'dev', 'developer', 'engineer'],
            'HR': ['hr', 'human', 'recruit', 'talent'],
            'Sales': ['sales', 'account', 'client', 'customer'],
            'Marketing': ['marketing', 'marketing', 'pr', 'public'],
            'Finance': ['finance', 'accounting', 'billing', 'payroll'],
            'Support': ['support', 'help', 'customer', 'service'],
            'Management': ['ceo', 'cto', 'cfo', 'director', 'manager', 'lead']
        }
        
        for dept, patterns in department_patterns.items():
            for pattern in patterns:
                if pattern in username:
                    return dept
        
        return 'Unknown'
    
    def run_reconnaissance(self):
        """Run comprehensive reconnaissance"""
        print(f"{Fore.CYAN}[*] Starting advanced reconnaissance...{Style.RESET_ALL}")
        start_time = time.time()
        
        # Enumerate subdomains using multiple techniques
        dns_subdomains = self.enumerate_subdomains_dns()
        ct_subdomains = self.enumerate_subdomains_ct()
        search_subdomains = self.enumerate_subdomains_search()
        
        # Combine and deduplicate subdomains
        all_subdomains = dns_subdomains + ct_subdomains + search_subdomains
        unique_subdomains = {}
        
        for subdomain in all_subdomains:
            if subdomain['subdomain'] not in unique_subdomains:
                unique_subdomains[subdomain['subdomain']] = subdomain
            else:
                # Merge types
                unique_subdomains[subdomain['subdomain']]['type'] += f", {subdomain['type']}"
        
        subdomains_list = list(unique_subdomains.values())
        
        # Resolve IP addresses
        resolved_subdomains = self.resolve_ips(subdomains_list)
        
        # Detect technologies
        technologies = self.detect_technologies(resolved_subdomains)
        
        # Harvest emails
        emails = self.harvest_emails(resolved_subdomains)
        
        # Gather company information
        company_info = self.gather_company_info()
        
        # Enumerate employees
        employees = self.enumerate_employees(emails)
        
        # Store results
        self.results['subdomains'] = resolved_subdomains
        self.results['technologies'] = technologies
        self.results['emails'] = emails
        self.results['company_info'] = company_info
        self.results['employees'] = employees
        self.results['scan_time'] = time.time() - start_time
        
        return self.results
    
    def generate_report(self, output_file=None):
        """Generate comprehensive reconnaissance report"""
        print(f"\n{Fore.MAGENTA}[+] Generating reconnaissance report...{Style.RESET_ALL}")
        
        # Calculate statistics
        total_subdomains = len(self.results['subdomains'])
        total_emails = len(self.results['emails'])
        total_employees = len(self.results['employees'])
        
        # Print summary
        print(f"\n{Fore.CYAN}=== RECONNAISSANCE SUMMARY ==={Style.RESET_ALL}")
        print(f"Target: {self.results['target']}")
        print(f"Scan time: {self.results['scan_time']:.2f} seconds")
        print(f"Subdomains discovered: {total_subdomains}")
        print(f"Email addresses found: {total_emails}")
        print(f"Employees enumerated: {total_employees}")
        
        # Print subdomains
        if self.results['subdomains']:
            print(f"\n{Fore.YELLOW}=== DISCOVERED SUBDOMAINS ==={Style.RESET_ALL}")
            for subdomain in self.results['subdomains']:
                print(f"{subdomain['subdomain']} -> {subdomain.get('ip', 'N/A')} ({subdomain['type']})")
        
        # Print technologies
        if self.results['technologies']:
            print(f"\n{Fore.YELLOW}=== TECHNOLOGIES DETECTED ==={Style.RESET_ALL}")
            for subdomain, tech in self.results['technologies'].items():
                print(f"{subdomain}: {tech}")
        
        # Print emails
        if self.results['emails']:
            print(f"\n{Fore.YELLOW}=== EMAIL ADDRESSES ==={Style.RESET_ALL}")
            for email in self.results['emails']:
                print(f"{email}")
        
        # Print employees
        if self.results['employees']:
            print(f"\n{Fore.YELLOW}=== EMPLOYEES ==={Style.RESET_ALL}")
            for employee in self.results['employees']:
                print(f"{employee['name']} ({employee['email']}) - {employee['department']}")
        
        # Print company info
        if self.results['company_info']:
            print(f"\n{Fore.YELLOW}=== COMPANY INFORMATION ==={Style.RESET_ALL}")
            for key, value in self.results['company_info'].items():
                print(f"{key}: {value}")
        
        # Save report
        if output_file:
            with open(output_file, 'w') as f:
                json.dump(self.results, f, indent=2)
            print(f"\n{Fore.GREEN}[+] Report saved to: {output_file}{Style.RESET_ALL}")
        
        return self.results

def main():
    """Main function for command-line usage"""
    parser = argparse.ArgumentParser(
        description="Advanced Reconnaissance Tool - Comprehensive OSINT gathering",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 advanced_reconnaissance.py -d example.com
  python3 advanced_reconnaissance.py -d example.com --threads 100 --verbose
  python3 advanced_reconnaissance.py -d example.com --output recon.json
        """
    )
    
    parser.add_argument('-d', '--domain', required=True, help='Target domain')
    parser.add_argument('--threads', type=int, default=50, help='Number of threads (default: 50)')
    parser.add_argument('--timeout', type=int, default=10, help='Request timeout (default: 10)')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    parser.add_argument('-o', '--output', help='Output file for JSON report')
    
    args = parser.parse_args()
    
    # Initialize reconnaissance tool
    recon = AdvancedReconnaissance(
        target_domain=args.domain,
        threads=args.threads,
        timeout=args.timeout,
        verbose=args.verbose
    )
    
    # Run reconnaissance
    results = recon.run_reconnaissance()
    
    # Generate report
    recon.generate_report(args.output)

if __name__ == "__main__":
    main()
