#!/usr/bin/env python3
"""
Pentest Toolkit - Main Launcher
A comprehensive penetration testing toolkit with modular architecture

Current Modules:
- HTTP/1.1 Desync Exploitation Framework (v1 & v2)
- HTTP/1.1 Scanner with Auto-Discovery
- Vulnerable Test Server
- Advanced Network Scanner
- Advanced Web Vulnerability Scanner
- Advanced Reconnaissance
- Advanced Exploitation Framework
- Advanced Report Generator

Future Modules:
- API Security Tester
- Social Engineering Tools
- Cloud Security Scanner
- Mobile App Security
- IoT Device Scanner
- Wireless Security Tester
- Container Security Scanner
- Threat Intelligence Platform

WARNING: This tool is for educational and authorized testing purposes only.
"""

import sys
import os
import argparse
from pathlib import Path

# Add the toolkit directory to Python path
sys.path.insert(0, str(Path(__file__).parent))

from core.toolkit_core import PentestToolkit
from utils.banner import print_banner
from utils.config_loader import load_config

def main():
    """Main entry point for the pentesting toolkit"""
    
    # Print banner
    print_banner()
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Pentest Toolkit - Comprehensive Penetration Testing Framework",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Available Modules:
  http-desync         HTTP/1.1 Desync Exploitation Framework
  scanner             HTTP/1.1 Scanner with Auto-Discovery
  server              Vulnerable Test Server
  network-scanner     Advanced Network Scanner
  web-scanner         Advanced Web Vulnerability Scanner
  reconnaissance      Advanced Reconnaissance
  exploit-framework   Advanced Exploitation Framework
  report-generator    Advanced Report Generator
  sharepoint-exploit  SharePoint Exploitation Framework (CVE-2025-53770/53771)
  sharepoint-scanner  SharePoint Vulnerability Scanner
  macos-sploitlight  macOS Sploitlight Exploitation Framework (CVE-2025-31199)
  android-exploits    Android Mobile Exploitation Framework
  ios-exploits        iOS Mobile Exploitation Framework
  list                List all available modules
  info                Show detailed module information

Examples:
  python3 main.py http-desync --help
  python3 main.py scanner --help
  python3 main.py sharepoint-scanner -t https://sharepoint.company.com
  python3 main.py sharepoint-exploit -t https://sharepoint.company.com
  python3 main.py macos-sploitlight --check
  python3 main.py list
        """
    )
    
    parser.add_argument('module', nargs='?', help='Module to run')
    parser.add_argument('--config', help='Configuration file path')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    parser.add_argument('--version', action='version', version='Pentest Toolkit v1.0.0')
    
    args = parser.parse_args()
    module = args.module
    
    # Load configuration
    config = load_config(args.config)
    
    # Initialize toolkit
    toolkit = PentestToolkit(config, verbose=args.verbose)
    
    # Handle module selection
    if module is None:
        # Show interactive menu
        toolkit.show_interactive_menu()
    elif module == 'list':
        toolkit.list_modules()
    elif module == 'info':
        toolkit.show_module_info()
    elif module == 'http-desync':
        toolkit.run_http_desync(sys.argv[2:])
    elif module == 'scanner':
        toolkit.run_scanner(sys.argv[2:])
    elif module == 'server':
        toolkit.run_vulnerable_server(sys.argv[2:])
    elif module == 'network-scanner':
        toolkit.run_module('network-scanner', sys.argv[2:])
    elif module == 'web-scanner':
        toolkit.run_module('web-scanner', sys.argv[2:])
    elif module == 'reconnaissance':
        toolkit.run_module('reconnaissance', sys.argv[2:])
    elif module == 'exploit-framework':
        toolkit.run_module('exploit-framework', sys.argv[2:])
    elif module == 'report-generator':
        toolkit.run_module('report-generator', sys.argv[2:])
    elif module == 'sharepoint-exploit':
        toolkit.run_module('sharepoint-exploit', sys.argv[2:])
    elif module == 'sharepoint-scanner':
        toolkit.run_module('sharepoint-scanner', sys.argv[2:])
    elif module == 'macos-sploitlight':
        toolkit.run_module('macos-sploitlight', sys.argv[2:])
    elif module == 'android-exploits':
        toolkit.run_module('android-exploits', sys.argv[2:])
    elif module == 'ios-exploits':
        toolkit.run_module('ios-exploits', sys.argv[2:])
    else:
        print(f"❌ Unknown module: {module}")
        print("Use 'python3 main.py list' to see available modules")
        sys.exit(1)

if __name__ == "__main__":
    main()
