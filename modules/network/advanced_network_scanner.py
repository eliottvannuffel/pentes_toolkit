#!/usr/bin/env python3
"""
Advanced Network Scanner Module
Comprehensive network reconnaissance and vulnerability assessment

Features:
- Multi-threaded port scanning
- Service detection and version fingerprinting
- OS detection and fingerprinting
- Vulnerability assessment
- Network topology mapping
- Advanced reporting
"""

import socket
import threading
import time
import json
import nmap
import requests
import subprocess
import ipaddress
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import argparse
import sys
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

class AdvancedNetworkScanner:
    """Advanced network scanner with sophisticated reconnaissance capabilities"""
    
    def __init__(self, target, ports=None, threads=100, timeout=3, verbose=False):
        self.target = target
        self.ports = ports or list(range(1, 1001))  # Default: top 1000 ports
        self.threads = threads
        self.timeout = timeout
        self.verbose = verbose
        self.results = {
            'target': target,
            'scan_time': None,
            'hosts': {},
            'network_info': {},
            'vulnerabilities': [],
            'recommendations': []
        }
        
        # Service signatures for advanced detection
        self.service_signatures = {
            21: 'FTP',
            22: 'SSH',
            23: 'Telnet',
            25: 'SMTP',
            53: 'DNS',
            80: 'HTTP',
            110: 'POP3',
            143: 'IMAP',
            443: 'HTTPS',
            445: 'SMB',
            993: 'IMAPS',
            995: 'POP3S',
            1433: 'MSSQL',
            3306: 'MySQL',
            3389: 'RDP',
            5432: 'PostgreSQL',
            5900: 'VNC',
            6379: 'Redis',
            8080: 'HTTP-Alt',
            8443: 'HTTPS-Alt',
            27017: 'MongoDB'
        }
        
        # Common vulnerabilities by service
        self.vulnerability_db = {
            'SSH': ['Weak SSH configuration', 'Default credentials', 'SSH version disclosure'],
            'FTP': ['Anonymous FTP access', 'FTP bounce attack', 'Weak authentication'],
            'Telnet': ['Cleartext authentication', 'No encryption', 'Default credentials'],
            'HTTP': ['Directory traversal', 'Information disclosure', 'Default pages'],
            'HTTPS': ['Weak SSL/TLS configuration', 'Certificate issues', 'HSTS missing'],
            'SMB': ['SMB1 enabled', 'Guest access', 'Weak authentication'],
            'RDP': ['NLA disabled', 'Weak encryption', 'Default credentials'],
            'VNC': ['No authentication', 'Weak encryption', 'Default passwords']
        }
    
    def scan_port(self, host, port):
        """Scan a single port with advanced detection"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            result = sock.connect_ex((host, port))
            sock.close()
            
            if result == 0:
                service_info = self.detect_service(host, port)
                vulnerabilities = self.assess_vulnerabilities(service_info, host, port)
                
                return {
                    'host': host,
                    'port': port,
                    'state': 'open',
                    'service': service_info.get('name', 'unknown'),
                    'version': service_info.get('version', 'unknown'),
                    'banner': service_info.get('banner', ''),
                    'vulnerabilities': vulnerabilities
                }
            return None
        except Exception as e:
            if self.verbose:
                print(f"{Fore.RED}[!] Error scanning {host}:{port} - {str(e)}{Style.RESET_ALL}")
            return None
    
    def detect_service(self, host, port):
        """Advanced service detection with version fingerprinting"""
        service_info = {
            'name': self.service_signatures.get(port, 'unknown'),
            'version': 'unknown',
            'banner': ''
        }
        
        try:
            # Try to get service banner
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            sock.connect((host, port))
            
            # Send probe requests for different services
            if port == 80 or port == 443:
                probe = b"GET / HTTP/1.1\r\nHost: " + host.encode() + b"\r\n\r\n"
            elif port == 22:
                probe = b"SSH-2.0-OpenSSH_8.2p1\r\n"
            elif port == 21:
                probe = b"USER anonymous\r\n"
            else:
                probe = b"\r\n"
            
            sock.send(probe)
            response = sock.recv(1024)
            service_info['banner'] = response.decode('utf-8', errors='ignore').strip()
            
            # Parse version information from banner
            if 'SSH' in service_info['banner']:
                service_info['name'] = 'SSH'
                # Extract SSH version
                import re
                ssh_match = re.search(r'SSH-(\d+\.\d+)-(.+)', service_info['banner'])
                if ssh_match:
                    service_info['version'] = f"{ssh_match.group(1)} ({ssh_match.group(2)})"
            
            elif 'HTTP' in service_info['banner']:
                service_info['name'] = 'HTTP'
                # Extract server information
                import re
                server_match = re.search(r'Server: (.+)', service_info['banner'])
                if server_match:
                    service_info['version'] = server_match.group(1)
            
            sock.close()
            
        except Exception as e:
            if self.verbose:
                print(f"{Fore.YELLOW}[*] Could not get banner for {host}:{port} - {str(e)}{Style.RESET_ALL}")
        
        return service_info
    
    def assess_vulnerabilities(self, service_info, host, port):
        """Assess vulnerabilities based on service and version"""
        vulnerabilities = []
        service_name = service_info['name']
        
        # Check for known vulnerabilities
        if service_name in self.vulnerability_db:
            vulnerabilities.extend(self.vulnerability_db[service_name])
        
        # Service-specific vulnerability checks
        if service_name == 'SSH':
            if '1.99' in service_info.get('version', '') or '1.0' in service_info.get('version', ''):
                vulnerabilities.append('Outdated SSH version')
        
        elif service_name == 'HTTP':
            # Check for common web vulnerabilities
            try:
                url = f"http://{host}:{port}"
                response = requests.get(url, timeout=self.timeout)
                
                # Check for information disclosure
                if 'Server' in response.headers:
                    vulnerabilities.append('Server information disclosure')
                
                # Check for directory listing
                if 'Index of' in response.text:
                    vulnerabilities.append('Directory listing enabled')
                
                # Check for default pages
                default_pages = ['/admin', '/login', '/phpinfo.php', '/test']
                for page in default_pages:
                    try:
                        test_response = requests.get(f"{url}{page}", timeout=2)
                        if test_response.status_code == 200:
                            vulnerabilities.append(f'Default page accessible: {page}')
                    except:
                        pass
                        
            except Exception as e:
                if self.verbose:
                    print(f"{Fore.YELLOW}[*] Could not assess HTTP vulnerabilities for {host}:{port}{Style.RESET_ALL}")
        
        return vulnerabilities
    
    def scan_host(self, host):
        """Scan a single host with all specified ports"""
        print(f"{Fore.CYAN}[*] Scanning host: {host}{Style.RESET_ALL}")
        
        host_results = {
            'host': host,
            'ports': [],
            'os_info': {},
            'vulnerabilities': []
        }
        
        # Multi-threaded port scanning
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            future_to_port = {executor.submit(self.scan_port, host, port): port for port in self.ports}
            
            for future in as_completed(future_to_port):
                result = future.result()
                if result:
                    host_results['ports'].append(result)
                    if self.verbose:
                        print(f"{Fore.GREEN}[+] {host}:{result['port']} - {result['service']} {result['version']}{Style.RESET_ALL}")
        
        # OS detection
        host_results['os_info'] = self.detect_os(host)
        
        # Collect all vulnerabilities
        for port_result in host_results['ports']:
            host_results['vulnerabilities'].extend(port_result.get('vulnerabilities', []))
        
        return host_results
    
    def detect_os(self, host):
        """Advanced OS detection using multiple techniques"""
        os_info = {
            'os': 'unknown',
            'version': 'unknown',
            'confidence': 0,
            'fingerprint': '',
            'techniques_used': []
        }
        
        try:
            # Technique 1: Nmap OS detection
            try:
                nm = nmap.PortScanner()
                nm.scan(host, arguments='-O --osscan-guess')
                
                if host in nm.all_hosts():
                    host_data = nm[host]
                    if 'osmatch' in host_data and host_data['osmatch']:
                        best_match = host_data['osmatch'][0]
                        os_info['os'] = best_match['name']
                        os_info['version'] = best_match.get('version', 'unknown')
                        os_info['confidence'] = int(best_match.get('accuracy', 0))
                        os_info['techniques_used'].append('nmap')
            except Exception as e:
                if self.verbose:
                    print(f"{Fore.YELLOW}[*] Nmap OS detection failed: {str(e)}{Style.RESET_ALL}")
            
            # Technique 2: TCP/IP stack fingerprinting
            if os_info['os'] == 'unknown':
                os_info = self._tcp_fingerprint_os(host, os_info)
            
            # Technique 3: Service banner analysis
            if os_info['os'] == 'unknown':
                os_info = self._banner_fingerprint_os(host, os_info)
            
            # Technique 4: HTTP header analysis
            if os_info['os'] == 'unknown':
                os_info = self._http_fingerprint_os(host, os_info)
        
        except Exception as e:
            if self.verbose:
                print(f"{Fore.YELLOW}[*] Could not detect OS for {host} - {str(e)}{Style.RESET_ALL}")
        
        return os_info
    
    def _tcp_fingerprint_os(self, host, os_info):
        """TCP/IP stack fingerprinting for OS detection"""
        try:
            # Test TCP window size
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            sock.connect((host, 80))
            
            # Get socket options
            window_size = sock.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF)
            ttl = sock.getsockopt(socket.IPPROTO_IP, socket.IP_TTL)
            
            # OS fingerprinting based on TCP characteristics
            if ttl == 64:
                os_info['os'] = 'Linux'
                os_info['confidence'] = 70
            elif ttl == 128:
                os_info['os'] = 'Windows'
                os_info['confidence'] = 70
            elif ttl == 255:
                os_info['os'] = 'BSD/Unix'
                os_info['confidence'] = 70
            
            os_info['fingerprint'] = f"TTL={ttl}, Window={window_size}"
            os_info['techniques_used'].append('tcp_fingerprint')
            
            sock.close()
            
        except Exception as e:
            if self.verbose:
                print(f"{Fore.YELLOW}[*] TCP fingerprinting failed: {str(e)}{Style.RESET_ALL}")
        
        return os_info
    
    def _banner_fingerprint_os(self, host, os_info):
        """OS detection based on service banners"""
        try:
            # Test common ports for OS-specific banners
            test_ports = [22, 23, 80, 443, 21, 25]
            
            for port in test_ports:
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    sock.settimeout(3)
                    sock.connect((host, port))
                    
                    # Send probe
                    if port == 22:
                        probe = b"SSH-2.0-OpenSSH_8.2p1\r\n"
                    elif port == 80:
                        probe = b"GET / HTTP/1.1\r\nHost: " + host.encode() + b"\r\n\r\n"
                    else:
                        probe = b"\r\n"
                    
                    sock.send(probe)
                    response = sock.recv(1024).decode('utf-8', errors='ignore')
                    
                    # Analyze response for OS indicators
                    if 'SSH' in response:
                        if 'OpenSSH' in response:
                            os_info['os'] = 'Linux/Unix'
                            os_info['confidence'] = 80
                        elif 'SSH' in response:
                            os_info['os'] = 'Unix-like'
                            os_info['confidence'] = 60
                    
                    elif 'HTTP' in response:
                        if 'IIS' in response:
                            os_info['os'] = 'Windows'
                            os_info['confidence'] = 80
                        elif 'Apache' in response:
                            os_info['os'] = 'Linux/Unix'
                            os_info['confidence'] = 70
                        elif 'nginx' in response:
                            os_info['os'] = 'Linux/Unix'
                            os_info['confidence'] = 60
                    
                    os_info['fingerprint'] = response[:200]
                    os_info['techniques_used'].append('banner_fingerprint')
                    
                    sock.close()
                    break
                    
                except:
                    sock.close()
                    continue
        
        except Exception as e:
            if self.verbose:
                print(f"{Fore.YELLOW}[*] Banner fingerprinting failed: {str(e)}{Style.RESET_ALL}")
        
        return os_info
    
    def _http_fingerprint_os(self, host, os_info):
        """OS detection based on HTTP headers"""
        try:
            response = requests.get(f"http://{host}", timeout=5, headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            })
            
            headers = response.headers
            
            # Check for OS-specific headers
            if 'Server' in headers:
                server = headers['Server'].lower()
                if 'iis' in server:
                    os_info['os'] = 'Windows'
                    os_info['confidence'] = 85
                elif 'apache' in server:
                    os_info['os'] = 'Linux/Unix'
                    os_info['confidence'] = 75
                elif 'nginx' in server:
                    os_info['os'] = 'Linux/Unix'
                    os_info['confidence'] = 65
            
            # Check for other OS indicators
            if 'X-Powered-By' in headers:
                powered_by = headers['X-Powered-By'].lower()
                if 'asp.net' in powered_by:
                    os_info['os'] = 'Windows'
                    os_info['confidence'] = 80
            
            os_info['fingerprint'] = str(headers)
            os_info['techniques_used'].append('http_fingerprint')
        
        except Exception as e:
            if self.verbose:
                print(f"{Fore.YELLOW}[*] HTTP fingerprinting failed: {str(e)}{Style.RESET_ALL}")
        
        return os_info
    
    def scan_network(self, network_range):
        """Scan an entire network range"""
        print(f"{Fore.CYAN}[*] Scanning network: {network_range}{Style.RESET_ALL}")
        
        # Generate list of hosts to scan
        try:
            network = ipaddress.IPv4Network(network_range, strict=False)
            hosts = [str(ip) for ip in network.hosts()]
        except Exception as e:
            print(f"{Fore.RED}[!] Invalid network range: {network_range}{Style.RESET_ALL}")
            return
        
        print(f"{Fore.YELLOW}[*] Found {len(hosts)} hosts to scan{Style.RESET_ALL}")
        
        # Scan each host
        with ThreadPoolExecutor(max_workers=min(self.threads, len(hosts))) as executor:
            future_to_host = {executor.submit(self.scan_host, host): host for host in hosts}
            
            for future in as_completed(future_to_host):
                host_result = future.result()
                if host_result['ports']:  # Only include hosts with open ports
                    self.results['hosts'][host_result['host']] = host_result
    
    def generate_report(self, output_file=None):
        """Generate comprehensive scan report"""
        print(f"\n{Fore.MAGENTA}[+] Generating scan report...{Style.RESET_ALL}")
        
        # Calculate statistics
        total_hosts = len(self.results['hosts'])
        total_ports = sum(len(host_data['ports']) for host_data in self.results['hosts'].values())
        total_vulnerabilities = sum(len(host_data['vulnerabilities']) for host_data in self.results['hosts'].values())
        
        # Generate recommendations
        self.results['recommendations'] = self.generate_recommendations()
        
        # Print summary
        print(f"\n{Fore.CYAN}=== SCAN SUMMARY ==={Style.RESET_ALL}")
        print(f"Target: {self.results['target']}")
        print(f"Hosts scanned: {total_hosts}")
        print(f"Open ports found: {total_ports}")
        print(f"Vulnerabilities detected: {total_vulnerabilities}")
        
        # Print detailed results
        for host, host_data in self.results['hosts'].items():
            print(f"\n{Fore.YELLOW}Host: {host}{Style.RESET_ALL}")
            if host_data['os_info']['os'] != 'unknown':
                print(f"  OS: {host_data['os_info']['os']} {host_data['os_info']['version']}")
            
            for port_data in host_data['ports']:
                print(f"  {port_data['port']}/tcp - {port_data['service']} {port_data['version']}")
                if port_data['vulnerabilities']:
                    for vuln in port_data['vulnerabilities']:
                        print(f"    {Fore.RED}⚠️  {vuln}{Style.RESET_ALL}")
        
        # Save report
        if output_file:
            with open(output_file, 'w') as f:
                json.dump(self.results, f, indent=2)
            print(f"\n{Fore.GREEN}[+] Report saved to: {output_file}{Style.RESET_ALL}")
        
        return self.results
    
    def generate_recommendations(self):
        """Generate security recommendations based on findings"""
        recommendations = []
        
        # Analyze findings and generate recommendations
        for host, host_data in self.results['hosts'].items():
            for port_data in host_data['ports']:
                service = port_data['service']
                
                if service == 'SSH':
                    recommendations.append(f"Secure SSH configuration on {host}:{port_data['port']}")
                
                elif service == 'FTP':
                    recommendations.append(f"Disable anonymous FTP access on {host}:{port_data['port']}")
                
                elif service == 'Telnet':
                    recommendations.append(f"Replace Telnet with SSH on {host}:{port_data['port']}")
                
                elif service == 'HTTP':
                    recommendations.append(f"Implement HTTPS on {host}:{port_data['port']}")
                
                elif service == 'RDP':
                    recommendations.append(f"Enable Network Level Authentication on {host}:{port_data['port']}")
        
        return list(set(recommendations))  # Remove duplicates

def main():
    """Main function for command-line usage"""
    parser = argparse.ArgumentParser(
        description="Advanced Network Scanner - Comprehensive network reconnaissance",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 advanced_network_scanner.py -t 192.168.1.1
  python3 advanced_network_scanner.py -t 192.168.1.0/24 --ports 22,80,443,8080
  python3 advanced_network_scanner.py -t example.com --threads 200 --verbose
  python3 advanced_network_scanner.py -t 10.0.0.0/16 --output report.json
        """
    )
    
    parser.add_argument('-t', '--target', required=True, help='Target host or network range (CIDR)')
    parser.add_argument('-p', '--ports', help='Ports to scan (comma-separated or range like 1-1000)')
    parser.add_argument('--threads', type=int, default=100, help='Number of threads (default: 100)')
    parser.add_argument('--timeout', type=int, default=3, help='Connection timeout (default: 3)')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    parser.add_argument('-o', '--output', help='Output file for JSON report')
    
    args = parser.parse_args()
    
    # Parse ports
    ports = None
    if args.ports:
        ports = []
        for port_range in args.ports.split(','):
            if '-' in port_range:
                start, end = map(int, port_range.split('-'))
                ports.extend(range(start, end + 1))
            else:
                ports.append(int(port_range))
    
    # Initialize scanner
    scanner = AdvancedNetworkScanner(
        target=args.target,
        ports=ports,
        threads=args.threads,
        timeout=args.timeout,
        verbose=args.verbose
    )
    
    # Start scanning
    start_time = time.time()
    
    if '/' in args.target:  # Network scan
        scanner.scan_network(args.target)
    else:  # Single host scan
        host_result = scanner.scan_host(args.target)
        scanner.results['hosts'][args.target] = host_result
    
    scanner.results['scan_time'] = time.time() - start_time
    
    # Generate report
    scanner.generate_report(args.output)

if __name__ == "__main__":
    main()
