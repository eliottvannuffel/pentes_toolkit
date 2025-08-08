#!/usr/bin/env python3
"""
Pentest Toolkit Core
Main toolkit class that manages all modules and provides unified interface
"""

import sys
import subprocess
import importlib
from pathlib import Path
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

class PentestToolkit:
    """Main pentesting toolkit class"""
    
    def __init__(self, config=None, verbose=False):
        self.config = config or {}
        self.verbose = verbose
        self.modules = {
            'http-desync': {
                'name': 'HTTP/1.1 Desync Exploitation Framework',
                'description': 'Advanced HTTP desync attack framework with v1 and v2 capabilities',
                'version': '2.0',
                'category': 'Web Exploitation',
                'file': 'modules/http_desync/desync_framework.py'
            },
            'scanner': {
                'name': 'HTTP/1.1 Scanner',
                'description': 'Web scanner for HTTP/1.1 detection with auto-discovery',
                'version': '1.0',
                'category': 'Reconnaissance',
                'file': 'modules/scanners/http_scanner.py'
            },
            'server': {
                'name': 'Vulnerable Test Server',
                'description': 'Intentionally vulnerable HTTP server for testing',
                'version': '1.0',
                'category': 'Testing',
                'file': 'modules/exploits/vulnerable_server.py'
            },
            'network-scanner': {
                'name': 'Advanced Network Scanner',
                'description': 'Comprehensive network reconnaissance and vulnerability assessment',
                'version': '1.0',
                'category': 'Network Security',
                'file': 'modules/network/advanced_network_scanner.py'
            },
            'web-scanner': {
                'name': 'Advanced Web Vulnerability Scanner',
                'description': 'OWASP Top 10 vulnerability detection and testing',
                'version': '1.0',
                'category': 'Web Security',
                'file': 'modules/web/advanced_web_scanner.py'
            },
            'reconnaissance': {
                'name': 'Advanced Reconnaissance',
                'description': 'Comprehensive OSINT and information gathering',
                'version': '1.0',
                'category': 'Reconnaissance',
                'file': 'modules/recon/advanced_reconnaissance.py'
            },
            'exploit-framework': {
                'name': 'Advanced Exploitation Framework',
                'description': 'Sophisticated attack techniques and exploit development',
                'version': '1.0',
                'category': 'Exploitation',
                'file': 'modules/exploitation/advanced_exploit_framework.py'
            },
            'report-generator': {
                'name': 'Advanced Report Generator',
                'description': 'Professional penetration testing reports in multiple formats',
                'version': '1.0',
                'category': 'Reporting',
                'file': 'modules/reporting/advanced_report_generator.py'
            },
            'sharepoint-exploit': {
                'name': 'SharePoint Exploitation Framework',
                'description': 'Exploits for CVE-2025-53770 (RCE) and CVE-2025-53771 (Path Traversal)',
                'version': '1.0',
                'category': 'Web Exploitation',
                'file': 'modules/exploitation/sharepoint_exploit_framework.py'
            },
            'sharepoint-scanner': {
                'name': 'SharePoint Vulnerability Scanner',
                'description': 'Comprehensive SharePoint security assessment and vulnerability detection',
                'version': '1.0',
                'category': 'Web Security',
                'file': 'modules/scanners/sharepoint_vulnerability_scanner.py'
            },
            'macos-sploitlight': {
                'name': 'macOS Sploitlight Exploitation Framework',
                'description': 'CVE-2025-31199 - Spotlight Plugin TCC Bypass for macOS',
                'version': '1.0',
                'category': 'macOS Exploitation',
                'file': 'modules/exploitation/macos_sploitlight_exploit.py'
            },
            'android-exploits': {
                'name': 'Android Mobile Exploitation Framework',
                'description': 'Real Android exploits including Dirty COW, BlueBorne, Broadpwn, and app vulnerabilities',
                'version': '1.0',
                'category': 'Mobile Exploitation',
                'file': 'modules/exploitation/android_mobile_exploits.py'
            },
            'ios-exploits': {
                'name': 'iOS Mobile Exploitation Framework',
                'description': 'Real iOS exploits including checkm8, checkra1n, unc0ver, and app vulnerabilities',
                'version': '1.0',
                'category': 'Mobile Exploitation',
                'file': 'modules/exploitation/ios_mobile_exploits.py'
            }
        }
    
    def show_interactive_menu(self):
        """Show interactive menu for module selection"""
        import time
        
        print(f"\n{Fore.CYAN}🔧 Pentest Toolkit - Interactive Menu{Style.RESET_ALL}")
        print("=" * 50)
        
        while True:
            print(f"\n{Fore.YELLOW}Available Modules:{Style.RESET_ALL}")
            for i, (module_id, module_info) in enumerate(self.modules.items(), 1):
                # Add animated emojis based on category
                emoji = self._get_category_emoji(module_info['category'])
                print(f"  {i}. {emoji} {module_info['name']} ({module_id})")
                print(f"     {Fore.LIGHTBLACK_EX}{module_info['description']}{Style.RESET_ALL}")
                time.sleep(0.05)  # Small delay for animation effect
            
            print(f"\n{Fore.GREEN}Other Options:{Style.RESET_ALL}")
            print(f"  {len(self.modules) + 1}. 📋 List all modules")
            print(f"  {len(self.modules) + 2}. ℹ️  Show module information")
            print(f"  {len(self.modules) + 3}. 🚪 Exit")
            
            try:
                choice = input(f"\n{Fore.CYAN}🎯 Select module (1-{len(self.modules) + 3}): {Style.RESET_ALL}")
                choice = int(choice)
                
                if choice == len(self.modules) + 1:
                    self.list_modules()
                elif choice == len(self.modules) + 2:
                    self.show_module_info()
                elif choice == len(self.modules) + 3:
                    print(f"{Fore.GREEN}👋 Goodbye!{Style.RESET_ALL}")
                    break
                elif 1 <= choice <= len(self.modules):
                    module_id = list(self.modules.keys())[choice - 1]
                    self.run_module_interactive(module_id)
                else:
                    print(f"{Fore.RED}❌ Invalid choice. Please try again.{Style.RESET_ALL}")
                    
            except (ValueError, KeyboardInterrupt):
                print(f"\n{Fore.GREEN}👋 Goodbye!{Style.RESET_ALL}")
                break
    
    def list_modules(self):
        """List all available modules"""
        import time
        
        print(f"\n{Fore.CYAN}📋 Available Modules{Style.RESET_ALL}")
        print("=" * 60)
        
        for module_id, module_info in self.modules.items():
            emoji = self._get_category_emoji(module_info['category'])
            print(f"\n{Fore.YELLOW}{emoji} {module_info['name']} ({module_id}){Style.RESET_ALL}")
            print(f"   {Fore.CYAN}Version:{Style.RESET_ALL} {module_info['version']}")
            print(f"   {Fore.GREEN}Category:{Style.RESET_ALL} {module_info['category']}")
            print(f"   {Fore.LIGHTBLACK_EX}Description:{Style.RESET_ALL} {module_info['description']}")
            print(f"   {Fore.BLUE}Usage:{Style.RESET_ALL} python3 main.py {module_id} --help")
            time.sleep(0.1)  # Small delay for animation effect
    
    def show_module_info(self):
        """Show detailed module information"""
        print(f"\n{Fore.CYAN}ℹ️  Module Information{Style.RESET_ALL}")
        print("=" * 60)
        
        for module_id, module_info in self.modules.items():
            print(f"\n{Fore.YELLOW}🔧 {module_info['name']}{Style.RESET_ALL}")
            print(f"   ID: {module_id}")
            print(f"   Version: {module_info['version']}")
            print(f"   Category: {module_info['category']}")
            print(f"   Description: {module_info['description']}")
            print(f"   File: {module_info['file']}")
    
    def run_module_interactive(self, module_id):
        """Run a module in interactive mode"""
        if module_id not in self.modules:
            print(f"{Fore.RED}❌ Unknown module: {module_id}{Style.RESET_ALL}")
            return
        
        module_info = self.modules[module_id]
        print(f"\n{Fore.GREEN}🚀 Running {module_info['name']}{Style.RESET_ALL}")
        print(f"Category: {module_info['category']}")
        print(f"Version: {module_info['version']}")
        
        # Get module arguments
        args = input(f"{Fore.CYAN}Enter arguments (or press Enter for help): {Style.RESET_ALL}")
        
        if args.strip() == '':
            args = ['--help']
        else:
            args = args.split()
        
        # Run the module
        self.run_module(module_id, args)
    
    def _get_category_emoji(self, category):
        """Get emoji for module category"""
        emoji_map = {
            'Web Exploitation': '🔧',
            'Reconnaissance': '🔍',
            'Testing': '🛡️',
            'Network Security': '🌐',
            'Web Security': '🔐',
            'Exploitation': '⚡',
            'Reporting': '📊'
        }
        return emoji_map.get(category, '🔧')
    
    def run_module(self, module_id, args):
        """Run a specific module with arguments"""
        import time
        
        if module_id not in self.modules:
            print(f"{Fore.RED}❌ Unknown module: {module_id}{Style.RESET_ALL}")
            return
        
        module_info = self.modules[module_id]
        module_file = module_info['file']
        
        # Show animated module startup
        print(f"\n{Fore.CYAN}🚀 Launching {module_info['name']}...{Style.RESET_ALL}")
        
        # Animated loading effect
        frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        for i in range(10):
            frame = frames[i % len(frames)]
            print(f"\r{Fore.YELLOW}{frame} Initializing module... {Style.RESET_ALL}", end="", flush=True)
            time.sleep(0.1)
        
        print(f"\r{Fore.GREEN}✅ Module ready!{Style.RESET_ALL}")
        
        # Construct the command
        cmd = [sys.executable, module_file] + args
        
        if self.verbose:
            print(f"{Fore.BLUE}🔧 Running: {' '.join(cmd)}{Style.RESET_ALL}")
        
        try:
            # Run the module
            result = subprocess.run(cmd, cwd=Path(__file__).parent.parent)
            return result.returncode
        except Exception as e:
            print(f"{Fore.RED}❌ Error running module: {str(e)}{Style.RESET_ALL}")
            return 1
    
    def run_http_desync(self, args):
        """Run HTTP desync exploitation framework"""
        return self.run_module('http-desync', args)
    
    def run_scanner(self, args):
        """Run HTTP scanner"""
        return self.run_module('scanner', args)
    
    def run_vulnerable_server(self, args):
        """Run vulnerable test server"""
        return self.run_module('server', args)
    
    def get_module_help(self, module_id):
        """Get help for a specific module"""
        if module_id not in self.modules:
            print(f"{Fore.RED}❌ Unknown module: {module_id}{Style.RESET_ALL}")
            return
        
        return self.run_module(module_id, ['--help'])
    
    def check_module_status(self, module_id):
        """Check if a module is available and working"""
        if module_id not in self.modules:
            return False, f"Module {module_id} not found"
        
        module_info = self.modules[module_id]
        module_file = Path(__file__).parent.parent / module_info['file']
        
        if not module_file.exists():
            return False, f"Module file not found: {module_file}"
        
        return True, "Module available"
    
    def get_toolkit_info(self):
        """Get toolkit information"""
        return {
            'name': 'Pentest Toolkit',
            'version': '1.0.0',
            'description': 'Comprehensive penetration testing framework',
            'modules_count': len(self.modules),
            'modules': list(self.modules.keys())
        }
