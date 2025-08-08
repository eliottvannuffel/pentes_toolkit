#!/usr/bin/env python3
"""
HTTP/1.1 Scanner - Web Scraper for HTTP/1.1 Detection
This script scans websites to identify those using HTTP/1.1 and potentially vulnerable to desync attacks.

WARNING: This tool is for educational and authorized testing purposes only.
Only scan websites you own or have explicit permission to test.
"""

import requests
import socket
import ssl
import time
import random
import csv
import json
import argparse
import sys
import threading
import re
from urllib.parse import urlparse, urljoin
from concurrent.futures import ThreadPoolExecutor, as_completed
from colorama import init, Fore, Style
import dns.resolver
import whois
from datetime import datetime
from bs4 import BeautifulSoup
import urllib.robotparser

init(autoreset=True)

class HTTP11Scanner:
    def __init__(self, max_workers=10, timeout=10, user_agent=None, max_urls=100, respect_robots=True):
        self.max_workers = max_workers
        self.timeout = timeout
        self.user_agent = user_agent or "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        self.max_urls = max_urls
        self.respect_robots = respect_robots
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': self.user_agent})
        self.results = []
        self.scanned_urls = set()
        self.discovered_urls = set()
        self.lock = threading.Lock()
        
    def scan_single_site(self, url):
        """Scan a single website for HTTP/1.1 usage and potential vulnerabilities"""
        try:
            # Normalize URL
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            parsed_url = urlparse(url)
            domain = parsed_url.netloc
            
            print(f"{Fore.CYAN}[*] Scanning: {domain}{Style.RESET_ALL}")
            
            # Test HTTP/1.1 detection
            http11_info = self.detect_http11(url)
            
            # Test for potential desync vulnerabilities
            desync_indicators = self.test_desync_indicators(url)
            
            # Get additional information
            additional_info = self.get_additional_info(domain)
            
            # Combine results
            result = {
                'url': url,
                'domain': domain,
                'timestamp': datetime.now().isoformat(),
                'http11_detected': http11_info['detected'],
                'http_version': http11_info['version'],
                'server_header': http11_info['server'],
                'desync_indicators': desync_indicators,
                'vulnerability_score': self.calculate_vulnerability_score(http11_info, desync_indicators),
                'additional_info': additional_info
            }
            
            with self.lock:
                self.results.append(result)
            
            # Print results
            self.print_scan_result(result)
            
            return result
            
        except Exception as e:
            error_result = {
                'url': url,
                'domain': urlparse(url).netloc if '://' in url else url,
                'timestamp': datetime.now().isoformat(),
                'error': str(e),
                'http11_detected': False,
                'vulnerability_score': 0
            }
            
            with self.lock:
                self.results.append(error_result)
            
            print(f"{Fore.RED}[✗] Error scanning {url}: {str(e)}{Style.RESET_ALL}")
            return error_result
    
    def detect_http11(self, url):
        """Detect if a website uses HTTP/1.1"""
        try:
            # Test with requests
            response = self.session.get(url, timeout=self.timeout, allow_redirects=False)
            
            # Check HTTP version in response
            http_version = response.raw.version
            version_str = f"HTTP/{http_version//10}.{http_version%10}"
            
            # Check for HTTP/1.1 specific indicators
            http11_indicators = []
            
            # Check for HTTP/1.1 in response headers (more specific)
            if 'HTTP/1.1' in str(response.headers):
                http11_indicators.append('HTTP/1.1 in headers')
            
            # Check for chunked transfer encoding (HTTP/1.1 specific)
            if 'chunked' in response.headers.get('transfer-encoding', '').lower():
                http11_indicators.append('chunked transfer encoding')
            
            # Check for keep-alive connection (HTTP/1.1 specific)
            if 'keep-alive' in response.headers.get('connection', '').lower():
                http11_indicators.append('keep-alive connection')
            
            # Check for multiple content-length headers (potential vulnerability)
            content_length_headers = [v for k, v in response.headers.items() if k.lower() == 'content-length']
            if len(content_length_headers) > 1:
                http11_indicators.append('multiple content-length headers')
            
            # Check for conflicting headers (HTTP/1.1 vulnerability indicator)
            if 'content-length' in response.headers and 'transfer-encoding' in response.headers:
                http11_indicators.append('conflicting content-length and transfer-encoding')
            
            # More accurate detection logic
            # Only detect HTTP/1.1 if the actual protocol version is HTTP/1.1
            # OR if we find specific HTTP/1.1 vulnerability indicators
            is_http11_protocol = version_str == 'HTTP/1.1'
            has_vulnerability_indicators = any(indicator in ['multiple content-length headers', 'conflicting content-length and transfer-encoding'] for indicator in http11_indicators)
            
            # Determine if this is likely a modern site using HTTP/1.1 via CDN/load balancer
            server_header = response.headers.get('server', 'Unknown').lower()
            modern_indicators = ['cloudflare', 'esf', 'fastly', 'akamai', 'cdn']
            is_modern_site = any(indicator in server_header for indicator in modern_indicators)
            
            return {
                'detected': is_http11_protocol or has_vulnerability_indicators,
                'version': version_str,
                'server': response.headers.get('server', 'Unknown'),
                'indicators': http11_indicators,
                'status_code': response.status_code,
                'protocol_version': version_str,
                'is_modern_site': is_modern_site,
                'has_vulnerability_indicators': has_vulnerability_indicators
            }
            
        except Exception as e:
            return {
                'detected': False,
                'version': 'Unknown',
                'server': 'Unknown',
                'indicators': [],
                'error': str(e)
            }
    
    def test_desync_indicators(self, url):
        """Test for potential HTTP desync vulnerability indicators"""
        indicators = []
        
        try:
            # Test 1: Check for hidden Content-Length headers
            headers = {
                'Content-Length: ': '7',  # Hidden header with space
                'Transfer-Encoding': 'chunked',
                'Transfer-Encoding': 'identity'  # Conflicting headers
            }
            
            response = self.session.post(url, headers=headers, timeout=self.timeout)
            
            # Check for unusual responses that might indicate desync
            if response.status_code in [400, 411, 413, 501]:
                indicators.append('unusual_error_response')
            
            # Test 2: Check for early response gadgets
            early_response_paths = ['/con', '/prn', '/aux', '/nul', '/com1', '/com2']
            for path in early_response_paths:
                try:
                    test_url = urljoin(url, path)
                    response = self.session.get(test_url, timeout=5)
                    if response.status_code == 200 and response.elapsed.total_seconds() < 0.1:
                        indicators.append(f'early_response_gadget_{path}')
                except:
                    pass
            
            # Test 3: Check for Expect header handling
            expect_headers = {
                'Expect': 'y 100-continue',  # Obfuscated expect header
                'Content-Length': '10'
            }
            
            response = self.session.post(url, headers=expect_headers, timeout=self.timeout)
            if response.status_code in [417, 100]:
                indicators.append('expect_header_vulnerability')
            
        except Exception as e:
            indicators.append(f'desync_test_error: {str(e)}')
        
        return indicators
    
    def crawl_and_discover_urls(self, start_url, max_depth=2):
        """Crawl websites to discover URLs automatically"""
        print(f"{Fore.CYAN}[*] Starting web crawler from: {start_url}{Style.RESET_ALL}")
        
        discovered_urls = set()
        to_visit = [(start_url, 0)]  # (url, depth)
        visited = set()
        
        while to_visit and len(discovered_urls) < self.max_urls:
            current_url, depth = to_visit.pop(0)
            
            if current_url in visited or depth > max_depth:
                continue
                
            visited.add(current_url)
            
            try:
                print(f"{Fore.YELLOW}[*] Crawling: {current_url} (depth {depth}){Style.RESET_ALL}")
                
                # Check robots.txt if enabled
                if self.respect_robots and not self.can_crawl(current_url):
                    print(f"{Fore.YELLOW}[!] Skipping {current_url} (robots.txt disallows){Style.RESET_ALL}")
                    continue
                
                # Get the page
                response = self.session.get(current_url, timeout=self.timeout, allow_redirects=True)
                
                if response.status_code == 200:
                    # Extract URLs from the page
                    new_urls = self.extract_urls_from_page(response.text, current_url)
                    
                    for url in new_urls:
                        if url not in discovered_urls and len(discovered_urls) < self.max_urls:
                            discovered_urls.add(url)
                            
                            # Add to visit queue if within depth limit
                            if depth < max_depth:
                                to_visit.append((url, depth + 1))
                
                # Brief delay to be respectful
                time.sleep(0.5)
                
            except Exception as e:
                print(f"{Fore.RED}[!] Error crawling {current_url}: {str(e)}{Style.RESET_ALL}")
        
        print(f"{Fore.GREEN}[✓] Discovered {len(discovered_urls)} URLs{Style.RESET_ALL}")
        return list(discovered_urls)
    
    def can_crawl(self, url):
        """Check if we can crawl a URL according to robots.txt"""
        try:
            parsed_url = urlparse(url)
            robots_url = f"{parsed_url.scheme}://{parsed_url.netloc}/robots.txt"
            
            rp = urllib.robotparser.RobotFileParser()
            rp.set_url(robots_url)
            rp.read()
            
            return rp.can_fetch(self.user_agent, url)
        except:
            return True  # If robots.txt fails, assume we can crawl
    
    def extract_urls_from_page(self, html_content, base_url):
        """Extract URLs from HTML content"""
        urls = set()
        
        try:
            # Parse HTML
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # Find all links
            for link in soup.find_all('a', href=True):
                href = link['href']
                
                # Convert relative URLs to absolute
                absolute_url = urljoin(base_url, href)
                
                # Filter URLs
                if self.is_valid_url(absolute_url):
                    urls.add(absolute_url)
            
            # Also look for URLs in JavaScript and other content
            script_urls = re.findall(r'["\'](https?://[^"\']+)["\']', html_content)
            for url in script_urls:
                if self.is_valid_url(url):
                    urls.add(url)
                    
        except Exception as e:
            print(f"{Fore.RED}[!] Error extracting URLs: {str(e)}{Style.RESET_ALL}")
        
        return urls
    
    def is_valid_url(self, url):
        """Check if URL is valid for scanning"""
        try:
            parsed = urlparse(url)
            
            # Must have scheme and netloc
            if not parsed.scheme or not parsed.netloc:
                return False
            
            # Only HTTP and HTTPS
            if parsed.scheme not in ['http', 'https']:
                return False
            
            # Skip common non-content URLs
            skip_extensions = ['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.zip', '.rar', '.exe', '.jpg', '.jpeg', '.png', '.gif', '.css', '.js']
            if any(url.lower().endswith(ext) for ext in skip_extensions):
                return False
            
            # Skip common non-content paths
            skip_paths = ['/mailto:', '/tel:', '/javascript:', '/#']
            if any(path in url.lower() for path in skip_paths):
                return False
            
            return True
            
        except:
            return False
    
    def discover_from_search_engines(self, keywords=None, max_results=50):
        """Discover URLs from search engines"""
        if not keywords:
            keywords = ['http', 'api', 'web', 'service', 'test']
        
        discovered_urls = set()
        
        print(f"{Fore.CYAN}[*] Discovering URLs from search engines...{Style.RESET_ALL}")
        
        # Note: This is a simplified approach. In practice, you'd use search engine APIs
        # For educational purposes, we'll use some common test domains
        test_domains = [
            'httpbin.org',
            'jsonplaceholder.typicode.com',
            'postman-echo.com',
            'reqbin.com',
            'httpstat.us',
            'example.com',
            'test.com',
            'demo.com'
        ]
        
        for domain in test_domains:
            if len(discovered_urls) >= max_results:
                break
                
            discovered_urls.add(f'https://{domain}')
            discovered_urls.add(f'http://{domain}')
        
        print(f"{Fore.GREEN}[✓] Discovered {len(discovered_urls)} URLs from search{Style.RESET_ALL}")
        return list(discovered_urls)
    
    def discover_from_dns(self, domain_list=None):
        """Discover URLs from DNS queries"""
        if not domain_list:
            domain_list = ['example.com', 'test.com', 'demo.com']
        
        discovered_urls = set()
        
        print(f"{Fore.CYAN}[*] Discovering URLs from DNS...{Style.RESET_ALL}")
        
        for domain in domain_list:
            try:
                # Try to resolve domain
                a_records = dns.resolver.resolve(domain, 'A')
                
                if a_records:
                    discovered_urls.add(f'https://{domain}')
                    discovered_urls.add(f'http://{domain}')
                    
            except Exception as e:
                print(f"{Fore.YELLOW}[!] Could not resolve {domain}: {str(e)}{Style.RESET_ALL}")
        
        print(f"{Fore.GREEN}[✓] Discovered {len(discovered_urls)} URLs from DNS{Style.RESET_ALL}")
        return list(discovered_urls)
    
    def auto_discover_urls(self, method='crawl', start_url=None, keywords=None):
        """Automatically discover URLs using various methods"""
        discovered_urls = set()
        
        if method == 'crawl' and start_url:
            print(f"{Fore.CYAN}[*] Using crawling method from {start_url}{Style.RESET_ALL}")
            crawled_urls = self.crawl_and_discover_urls(start_url)
            discovered_urls.update(crawled_urls)
        
        elif method == 'search':
            print(f"{Fore.CYAN}[*] Using search engine method{Style.RESET_ALL}")
            search_urls = self.discover_from_search_engines(keywords)
            discovered_urls.update(search_urls)
        
        elif method == 'dns':
            print(f"{Fore.CYAN}[*] Using DNS method{Style.RESET_ALL}")
            dns_urls = self.discover_from_dns()
            discovered_urls.update(dns_urls)
        
        elif method == 'all':
            print(f"{Fore.CYAN}[*] Using all discovery methods{Style.RESET_ALL}")
            
            if start_url:
                crawled_urls = self.crawl_and_discover_urls(start_url)
                discovered_urls.update(crawled_urls)
            
            search_urls = self.discover_from_search_engines(keywords)
            discovered_urls.update(search_urls)
            
            dns_urls = self.discover_from_dns()
            discovered_urls.update(dns_urls)
        
        # Limit to max_urls
        limited_urls = list(discovered_urls)[:self.max_urls]
        
        print(f"{Fore.GREEN}[✓] Auto-discovery found {len(limited_urls)} URLs{Style.RESET_ALL}")
        return limited_urls
    
    def get_additional_info(self, domain):
        """Get additional information about the domain"""
        info = {}
        
        try:
            # DNS information
            try:
                a_records = dns.resolver.resolve(domain, 'A')
                info['ip_addresses'] = [str(record) for record in a_records]
            except:
                info['ip_addresses'] = []
            
            # WHOIS information (basic)
            try:
                w = whois.whois(domain)
                info['registrar'] = w.registrar
                info['creation_date'] = str(w.creation_date) if w.creation_date else 'Unknown'
            except:
                info['registrar'] = 'Unknown'
                info['creation_date'] = 'Unknown'
            
            # SSL/TLS information
            try:
                context = ssl.create_default_context()
                with socket.create_connection((domain, 443), timeout=5) as sock:
                    with context.wrap_socket(sock, server_hostname=domain) as ssock:
                        info['ssl_version'] = ssock.version()
                        info['ssl_cipher'] = ssock.cipher()[0]
            except:
                info['ssl_version'] = 'No SSL'
                info['ssl_cipher'] = 'None'
                
        except Exception as e:
            info['error'] = str(e)
        
        return info
    
    def calculate_vulnerability_score(self, http11_info, desync_indicators):
        """Calculate a vulnerability score based on findings"""
        score = 0
        
        # HTTP/1.1 detection
        if http11_info['detected']:
            score += 20
        
        # Desync indicators
        score += len(desync_indicators) * 10
        
        # Specific high-risk indicators
        if 'multiple content-length headers' in http11_info.get('indicators', []):
            score += 30
        
        if 'conflicting content-length and transfer-encoding' in http11_info.get('indicators', []):
            score += 25
        
        if 'early_response_gadget' in str(desync_indicators):
            score += 20
        
        if 'expect_header_vulnerability' in desync_indicators:
            score += 15
        
        # Reduce score for modern protected sites
        if http11_info.get('is_modern_site', False):
            score = max(0, score - 15)  # Reduce by 15 points for CDN protection
        
        # Increase score for direct HTTP/1.1 servers
        server_header = http11_info.get('server', '').lower()
        direct_servers = ['apache', 'nginx', 'iis', 'gunicorn', 'uwsgi']
        if any(server in server_header for server in direct_servers):
            score += 10  # Add 10 points for direct server exposure
        
        return min(score, 100)  # Cap at 100
    
    def print_scan_result(self, result):
        """Print scan results in a formatted way"""
        domain = result['domain']
        
        if result.get('error'):
            print(f"{Fore.RED}[✗] {domain} - ERROR: {result['error']}{Style.RESET_ALL}")
            return
        
        if result['http11_detected']:
            print(f"{Fore.GREEN}[✓] {domain} - HTTP/1.1 DETECTED{Style.RESET_ALL}")
            print(f"    Protocol Version: {result['http_version']}")
            print(f"    Server: {result['server_header']}")
            print(f"    Vulnerability Score: {result['vulnerability_score']}/100")
            
            # Add note about modern websites
            if result.get('is_modern_site', False):
                print(f"    Note: Modern site using HTTP/1.1 (likely via CDN/load balancer)")
            
            if result.get('has_vulnerability_indicators', False):
                print(f"    Warning: HTTP/1.1 vulnerability indicators detected!")
            
            if result.get('indicators'):
                print(f"    HTTP/1.1 Indicators: {', '.join(result['indicators'])}")
            
            if result['desync_indicators']:
                print(f"    Desync Indicators: {', '.join(result['desync_indicators'])}")
        else:
            print(f"{Fore.YELLOW}[○] {domain} - HTTP/1.1 NOT DETECTED{Style.RESET_ALL}")
            print(f"    Protocol Version: {result['http_version']}")
            print(f"    Server: {result['server_header']}")
            
            # Add note about modern protocols
            if result['http_version'] in ['HTTP/2', 'HTTP/3']:
                print(f"    Note: Modern protocol detected - less vulnerable to desync attacks")
    
    def scan_from_file(self, filename):
        """Scan websites from a file (one URL per line)"""
        try:
            with open(filename, 'r') as f:
                urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
            
            print(f"{Fore.CYAN}[*] Loaded {len(urls)} URLs from {filename}{Style.RESET_ALL}")
            return self.scan_multiple_sites(urls)
            
        except FileNotFoundError:
            print(f"{Fore.RED}[✗] File {filename} not found{Style.RESET_ALL}")
            return []
    
    def scan_multiple_sites(self, urls):
        """Scan multiple websites concurrently"""
        print(f"{Fore.CYAN}[*] Starting scan of {len(urls)} websites with {self.max_workers} workers{Style.RESET_ALL}")
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {executor.submit(self.scan_single_site, url): url for url in urls}
            
            for future in as_completed(futures):
                try:
                    future.result()
                except Exception as e:
                    url = futures[future]
                    print(f"{Fore.RED}[✗] Error scanning {url}: {str(e)}{Style.RESET_ALL}")
        
        return self.results
    
    def save_results(self, filename, format='csv'):
        """Save scan results to file"""
        if format.lower() == 'csv':
            with open(filename, 'w', newline='') as csvfile:
                fieldnames = ['url', 'domain', 'timestamp', 'http11_detected', 'http_version', 
                             'server_header', 'vulnerability_score', 'desync_indicators']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for result in self.results:
                    if not result.get('error'):
                        writer.writerow({
                            'url': result['url'],
                            'domain': result['domain'],
                            'timestamp': result['timestamp'],
                            'http11_detected': result['http11_detected'],
                            'http_version': result.get('http_version', 'Unknown'),
                            'server_header': result.get('server_header', 'Unknown'),
                            'vulnerability_score': result['vulnerability_score'],
                            'desync_indicators': '; '.join(result.get('desync_indicators', []))
                        })
        
        elif format.lower() == 'json':
            with open(filename, 'w') as jsonfile:
                json.dump(self.results, jsonfile, indent=2)
        
        print(f"{Fore.GREEN}[✓] Results saved to {filename}{Style.RESET_ALL}")
    
    def print_summary(self):
        """Print scan summary"""
        if not self.results:
            print(f"{Fore.YELLOW}[!] No results to summarize{Style.RESET_ALL}")
            return
        
        total = len(self.results)
        http11_detected = sum(1 for r in self.results if r.get('http11_detected', False))
        errors = sum(1 for r in self.results if r.get('error'))
        high_risk = sum(1 for r in self.results if r.get('vulnerability_score', 0) >= 50)
        
        print(f"\n{Fore.MAGENTA}[*] Scan Summary:{Style.RESET_ALL}")
        print(f"    Total websites scanned: {total}")
        print(f"    HTTP/1.1 detected: {http11_detected}")
        print(f"    High risk (score >= 50): {high_risk}")
        print(f"    Errors: {errors}")
        
        if http11_detected > 0:
            avg_score = sum(r.get('vulnerability_score', 0) for r in self.results if r.get('http11_detected', False)) / http11_detected
            print(f"    Average vulnerability score: {avg_score:.1f}/100")

def main():
    parser = argparse.ArgumentParser(
        description="HTTP/1.1 Scanner - Detect websites using HTTP/1.1",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 http_scanner.py -u example.com
  python3 http_scanner.py -f urls.txt -o results.csv
  python3 http_scanner.py -u example.com -u test.com --format json
  python3 http_scanner.py -f urls.txt --workers 20 --timeout 15
  
  # Auto-discovery examples:
  python3 http_scanner.py --auto-discover --start-url https://example.com
  python3 http_scanner.py --auto-discover --discovery-method search --keywords api web
  python3 http_scanner.py --auto-discover --discovery-method all --start-url https://example.com --max-urls 50
  python3 http_scanner.py --auto-discover --discovery-method crawl --start-url https://example.com --max-depth 3 --no-robots
        """
    )
    
    parser.add_argument('-u', '--url', action='append', help='Single URL to scan')
    parser.add_argument('-f', '--file', help='File containing URLs (one per line)')
    parser.add_argument('--auto-discover', action='store_true', help='Automatically discover URLs to scan')
    parser.add_argument('--discovery-method', choices=['crawl', 'search', 'dns', 'all'], default='crawl', 
                       help='URL discovery method (default: crawl)')
    parser.add_argument('--start-url', help='Starting URL for crawling (required with --auto-discover)')
    parser.add_argument('--keywords', nargs='+', help='Keywords for search-based discovery')
    parser.add_argument('--max-urls', type=int, default=100, help='Maximum URLs to discover/scan (default: 100)')
    parser.add_argument('--max-depth', type=int, default=2, help='Maximum crawl depth (default: 2)')
    parser.add_argument('--no-robots', action='store_true', help='Ignore robots.txt')
    parser.add_argument('-o', '--output', help='Output file for results')
    parser.add_argument('--format', choices=['csv', 'json'], default='csv', help='Output format (default: csv)')
    parser.add_argument('--workers', type=int, default=10, help='Number of worker threads (default: 10)')
    parser.add_argument('--timeout', type=int, default=10, help='Request timeout in seconds (default: 10)')
    parser.add_argument('--user-agent', help='Custom User-Agent string')
    
    args = parser.parse_args()
    
    # Banner
    print(f"{Fore.RED}")
    print("=" * 80)
    print("HTTP/1.1 Scanner - Web Scraper for HTTP/1.1 Detection")
    print("Based on 'HTTP/1.1 Must Die: The Desync Endgame' by James Kettle")
    print("=" * 80)
    print(f"{Style.RESET_ALL}")
    
    # Warning
    print(f"{Fore.YELLOW}WARNING: This tool is for educational and authorized testing purposes only.{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Only scan websites you own or have explicit permission to test.{Style.RESET_ALL}")
    print()
    
    # Validate arguments
    if not args.url and not args.file and not args.auto_discover:
        print(f"{Fore.RED}[✗] Please provide either -u/--url, -f/--file, or --auto-discover{Style.RESET_ALL}")
        return 1
    
    if args.auto_discover and not args.start_url and args.discovery_method == 'crawl':
        print(f"{Fore.RED}[✗] --start-url is required when using --auto-discover with crawl method{Style.RESET_ALL}")
        return 1
    
    # Initialize scanner
    scanner = HTTP11Scanner(
        max_workers=args.workers,
        timeout=args.timeout,
        user_agent=args.user_agent,
        max_urls=args.max_urls,
        respect_robots=not args.no_robots
    )
    
    # Get URLs to scan
    urls = []
    if args.url:
        urls.extend(args.url)
    if args.file:
        try:
            with open(args.file, 'r') as f:
                file_urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
            urls.extend(file_urls)
        except FileNotFoundError:
            print(f"{Fore.RED}[✗] File {args.file} not found{Style.RESET_ALL}")
            return 1
    if args.auto_discover:
        print(f"{Fore.CYAN}[*] Auto-discovering URLs using {args.discovery_method} method...{Style.RESET_ALL}")
        discovered_urls = scanner.auto_discover_urls(
            method=args.discovery_method,
            start_url=args.start_url,
            keywords=args.keywords
        )
        urls.extend(discovered_urls)
    
    # Remove duplicates
    urls = list(set(urls))
    
    # Start scanning
    try:
        results = scanner.scan_multiple_sites(urls)
        
        # Print summary
        scanner.print_summary()
        
        # Save results
        if args.output:
            scanner.save_results(args.output, args.format)
        
        return 0
        
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[!] Scan interrupted by user{Style.RESET_ALL}")
        return 1
    except Exception as e:
        print(f"{Fore.RED}[✗] Error during scan: {str(e)}{Style.RESET_ALL}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
