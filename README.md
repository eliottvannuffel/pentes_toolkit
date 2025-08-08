# 🔧 Pentest Toolkit

A comprehensive penetration testing framework with modular architecture designed for security researchers, penetration testers, and ethical hackers.

## 🚀 Features

### **Current Modules:**
- **HTTP/1.1 Desync Exploitation Framework** (v2.0) - Advanced HTTP desync attacks
- **HTTP/1.1 Scanner** - Web scanner with auto-discovery capabilities
- **Vulnerable Test Server** - Intentionally vulnerable server for testing
- **Advanced Network Scanner** - Comprehensive network reconnaissance and vulnerability assessment
- **Advanced Web Vulnerability Scanner** - OWASP Top 10 vulnerability detection and testing
- **Advanced Reconnaissance** - OSINT and information gathering
- **Advanced Exploitation Framework** - Sophisticated attack techniques and exploit development
- **Advanced Report Generator** - Professional penetration testing reports in multiple formats
- **SharePoint Exploitation Framework** - Exploits for CVE-2025-53770 (RCE) and CVE-2025-53771 (Path Traversal)
- **SharePoint Vulnerability Scanner** - Comprehensive SharePoint security assessment and vulnerability detection
- **macOS Sploitlight Exploitation Framework** - CVE-2025-31199 Spotlight Plugin TCC Bypass

### **Framework Features:**
- **Modular Architecture** - Easy to add new tools and modules
- **Unified Interface** - Single launcher for all tools
- **Interactive Menu** - User-friendly command-line interface
- **Configuration Management** - Centralized configuration system
- **Report Generation** - JSON and CSV output formats
- **Concurrent Execution** - Multi-threaded operations for performance
- **🎨 Cool Animations** - Matrix effects, loading spinners, and cyber-themed visual effects
- **🌈 Colorful Interface** - Rich terminal colors and emojis for better UX
- **🎭 Visual Effects** - Typewriter effects, progress bars, and celebration animations

## ⚠️ WARNING

**This tool is for educational and authorized testing purposes only. Only use against systems you own or have explicit permission to test. The authors are not responsible for any misuse of this tool.**

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Quick Install
```bash
# Clone or download the toolkit
cd pentest_toolkit

# Install dependencies
pip install -r requirements.txt

# Make the launcher executable
chmod +x main.py
```

### Manual Installation
```bash
# Install individual dependencies
pip install requests>=2.31.0
pip install scapy>=2.5.0
pip install colorama>=0.4.6
pip install beautifulsoup4>=4.12.0
pip install dnspython>=2.4.0
pip install python-whois>=0.8.0
pip install cryptography>=41.0.0
```

## 🎯 Quick Start

### Interactive Mode
```bash
# Launch interactive menu
python3 main.py
```

### Command Line Mode
```bash
# List all available modules
python3 main.py list

# Show module information
python3 main.py info

# Run HTTP desync framework
python3 main.py http-desync --help

# Run HTTP scanner
python3 main.py scanner --help

# Run vulnerable server
python3 main.py server --help

# Run network scanner
python3 main.py network-scanner --help

# Run web vulnerability scanner
python3 main.py web-scanner --help

# Run reconnaissance
python3 main.py reconnaissance --help

# Run exploitation framework
python3 main.py exploit-framework --help

# Run report generator
python3 main.py report-generator --help

# Run SharePoint vulnerability scanner
python3 main.py sharepoint-scanner -t https://sharepoint.company.com

# Run SharePoint exploitation framework
python3 main.py sharepoint-exploit -t https://sharepoint.company.com

# Check macOS Sploitlight vulnerability
python3 main.py macos-sploitlight --check

# 🎬 Demo all animations
python3 demo_animations.py
```

## 🎨 Animation Features

The Pentest Toolkit comes with a variety of cool animations and visual effects to enhance the user experience:

### **Available Animations:**
- **🚀 Loading Animations** - Spinning cursors and progress indicators
- **🔮 Matrix Effects** - Cyber-themed falling characters and glitch effects
- **🎭 Typewriter Effects** - Character-by-character text display
- **📊 Progress Bars** - Animated progress tracking with color gradients
- **💥 Explosion Effects** - Visual feedback for successful operations
- **🎉 Celebration Animations** - Success celebrations and achievements
- **🕵️ Stealth Mode** - Stealth activation effects
- **🚨 Cyber Breach** - Security breach visualizations
- **🔍 Scan Effects** - Network scanning visualizations

### **Demo Animations:**
```bash
# Run the animation demo to see all effects
python3 demo_animations.py
```

### **Enhanced Banner:**
The main banner now includes:
- Animated loading sequence
- Matrix-style security protocol activation
- Multi-colored cyber art
- Animated warning messages
- Category-specific emojis for modules

## 🔧 Module Usage

### HTTP/1.1 Desync Exploitation Framework

**Advanced HTTP desync attack framework with multiple techniques:**

```bash
# Run all advanced attacks
python3 main.py http-desync -t example.com --ssl --workers 8

# Run specific attack with verbose output
python3 main.py http-desync -t example.com --ssl --attack header-injection --verbose

# Generate comprehensive report
python3 main.py http-desync -t example.com --ssl --attack all --workers 5
```

**Available Attacks:**
- Advanced 0.CL Desync (5 variations)
- Advanced Expect Header Desync (5 variations)
- Advanced Transfer-Encoding Desync (5 variations)
- Advanced Content-Length Desync (5 variations)
- Advanced Response Queue Poisoning (5 variations)
- Advanced Early Response Gadget (5 variations)
- Header Injection Attacks (5 variations)
- Protocol Confusion Attacks (5 variations)

### HTTP/1.1 Scanner

**Web scanner for HTTP/1.1 detection with auto-discovery:**

```bash
# Scan single website
python3 main.py scanner -u example.com

# Scan multiple websites from file
python3 main.py scanner -f urls.txt -o results.csv

# Auto-discover and scan websites
python3 main.py scanner --auto-discover --discovery-method search --keywords api web

# Web crawling discovery
python3 main.py scanner --auto-discover --discovery-method crawl --start-url https://example.com
```

**Discovery Methods:**
- **Search-based** - Find URLs using keywords
- **DNS-based** - Discover through DNS resolution
- **Web crawling** - Follow links from starting URL
- **Combined** - Use multiple discovery methods

### Vulnerable Test Server

**Intentionally vulnerable HTTP server for testing:**

```bash
# Start server on default port (8080)
python3 main.py server

# Start server on custom port
python3 main.py server --port 9090

# Start with debug mode
python3 main.py server --debug
```

### SharePoint Vulnerability Scanner

**Comprehensive SharePoint security assessment and vulnerability detection:**

```bash
# Scan SharePoint server for vulnerabilities
python3 main.py sharepoint-scanner -t https://sharepoint.company.com

# Scan with verbose output
python3 main.py sharepoint-scanner -t https://sharepoint.company.com -v

# Generate JSON report
python3 main.py sharepoint-scanner -t https://sharepoint.company.com -o report.json
```

**Features:**
- **Version Detection** - Identify SharePoint version and EOL status
- **CVE-2025-53770 Detection** - Remote Code Execution vulnerability
- **CVE-2025-53771 Detection** - Path Traversal vulnerability
- **Misconfiguration Checks** - Anonymous access, debug mode, error disclosure
- **Security Headers Analysis** - Missing security headers detection
- **Comprehensive Reporting** - Detailed vulnerability and recommendation reports

### SharePoint Exploitation Framework

**Exploits for Microsoft SharePoint vulnerabilities:**

```bash
# Test for CVE-2025-53770 (RCE)
python3 main.py sharepoint-exploit -t https://sharepoint.company.com

# Test with verbose output
python3 main.py sharepoint-exploit -t https://sharepoint.company.com -v

# Check-only mode (no exploitation)
python3 main.py sharepoint-exploit -t https://sharepoint.company.com --check-only
```

**Vulnerabilities Covered:**
- **CVE-2025-53770** - Remote Code Execution via Deserialization
  - Severity: Critical
  - Active Exploitation: Yes
  - Affected Versions: SharePoint 2016, 2019, Subscription
  
- **CVE-2025-53771** - Path Traversal and Identity Spoofing
  - Severity: High
  - Active Exploitation: No
  - Affected Versions: SharePoint 2016, 2019, Subscription

**⚠️ Important Notes:**
- These vulnerabilities are actively being exploited in the wild
- SharePoint 2010 and 2013 are End of Life and won't receive patches
- Immediate patching is recommended for affected versions
- Educational Use: Tools are for authorized testing only

### macOS Sploitlight Exploitation Framework

**CVE-2025-31199 - Spotlight Plugin TCC Bypass for macOS:**

```bash
# Check if system is vulnerable to CVE-2025-31199
python3 main.py macos-sploitlight --check

# Run complete exploitation
python3 main.py macos-sploitlight --exploit

# Target specific directory
python3 main.py macos-sploitlight --target ~/Downloads

# Verbose exploitation
python3 main.py macos-sploitlight --exploit --verbose
```

**Vulnerability Details:**
- **CVE-2025-31199** - Spotlight Plugin TCC Bypass
  - Severity: Critical
  - Active Exploitation: Yes
  - Affected Versions: macOS Sequoia < 15.4
  - Patched: macOS Sequoia 15.4+ (March 31, 2025)

**Technical Capabilities:**
- **TCC Bypass** - Bypasses Apple's Transparency, Consent, and Control framework
- **Protected Directory Access** - Accesses Downloads, Pictures, Desktop, Documents
- **Apple Intelligence Cache Exfiltration** - Extracts Photos.sqlite, Intelligence.sqlite, Siri data
- **Unified Log Extraction** - Retrieves data from macOS unified logging system
- **Malicious Importer Creation** - Generates and deploys malicious Spotlight importers

**Protected Data at Risk:**
- Geolocation trails and photo metadata
- Face recognition and person identification data
- Apple Intelligence cache files and AI-generated summaries
- iCloud-synced device metadata
- Clipboard histories and sensitive documents

**⚠️ Critical Security Note:**
- This vulnerability allows complete bypass of macOS privacy protections
- Affects all macOS Sequoia versions before 15.4
- Can expose highly sensitive personal and business data
- Immediate patching to macOS Sequoia 15.4+ is critical
- Educational Use: Only for authorized testing on owned systems

### Advanced Network Scanner

**Comprehensive network reconnaissance and vulnerability assessment:**

```bash
# Scan single host
python3 main.py network-scanner -t 192.168.1.1

# Scan network range
python3 main.py network-scanner -t 192.168.1.0/24 --threads 100

# Scan specific ports
python3 main.py network-scanner -t example.com --ports 22,80,443,8080

# Generate detailed report
python3 main.py network-scanner -t 10.0.0.0/16 --output report.json
```

### Advanced Web Vulnerability Scanner

**OWASP Top 10 vulnerability detection and testing:**

```bash
# Scan web application
python3 main.py web-scanner -u https://example.com

# Multi-threaded scanning
python3 main.py web-scanner -u https://example.com --threads 20

# Generate vulnerability report
python3 main.py web-scanner -u https://example.com --output vuln_report.json
```

### Advanced Reconnaissance

**OSINT and information gathering:**

```bash
# Domain reconnaissance
python3 main.py reconnaissance -d example.com

# Subdomain enumeration
python3 main.py reconnaissance -d example.com --threads 100

# Technology detection
python3 main.py reconnaissance -d example.com --verbose
```

### Advanced Exploitation Framework

**Sophisticated attack techniques and exploit development:**

```bash
# Buffer overflow exploitation
python3 main.py exploit-framework -t 192.168.1.100 -p 80 --exploit buffer_overflow

# Web shell deployment
python3 main.py exploit-framework -t example.com --exploit web_shell --shell-type php

# Privilege escalation
python3 main.py exploit-framework -t 192.168.1.100 --exploit privilege_escalation --platform linux
```

### Advanced Report Generator

**Professional penetration testing reports in multiple formats:**

```bash
# Generate HTML report
python3 main.py report-generator -p "Web Security Test" -c "Acme Corp" --html report.html

# Generate all formats
python3 main.py report-generator -p "Network Penetration Test" --all-formats

# Generate JSON report
python3 main.py report-generator -p "API Security Assessment" --json report.json
```

## 📁 Project Structure

```
pentest_toolkit/
├── main.py                 # Main launcher
├── requirements.txt        # Dependencies
├── README.md              # This file
├── core/                  # Core framework
│   ├── __init__.py
│   └── toolkit_core.py    # Main toolkit class
├── utils/                 # Utility modules
│   ├── __init__.py
│   ├── banner.py          # Banner display
│   └── config_loader.py   # Configuration management
├── modules/               # Tool modules
│   ├── __init__.py
│   ├── http_desync/       # HTTP desync exploitation
│   │   ├── __init__.py
│   │   └── desync_framework.py
│   ├── scanners/          # Scanning tools
│   │   ├── __init__.py
│   │   └── http_scanner.py
│   ├── network/           # Network security tools
│   │   ├── __init__.py
│   │   └── advanced_network_scanner.py
│   ├── web/               # Web security tools
│   │   ├── __init__.py
│   │   └── advanced_web_scanner.py
│   ├── recon/             # Reconnaissance tools
│   │   ├── __init__.py
│   │   └── advanced_reconnaissance.py
│   ├── exploitation/      # Exploitation tools
│   │   ├── __init__.py
│   │   ├── advanced_exploit_framework.py
│   │   └── vulnerable_server.py
│   └── reporting/         # Reporting tools
│       ├── __init__.py
│       └── advanced_report_generator.py
├── config/                # Configuration files
├── reports/               # Generated reports
└── tests/                 # Test files
```

## ⚙️ Configuration

The toolkit uses a centralized configuration system. Create a `config/config.json` file to customize settings:

```json
{
  "general": {
    "verbose": false,
    "timeout": 10,
    "max_workers": 5,
    "output_dir": "reports"
  },
  "http_desync": {
    "default_timeout": 10,
    "max_workers": 5,
    "save_reports": true,
    "report_format": "json"
  },
  "scanner": {
    "default_timeout": 10,
    "max_concurrent": 10,
    "respect_robots": true,
    "user_agent": "Pentest-Toolkit/1.0"
  },
  "server": {
    "default_port": 8080,
    "host": "localhost",
    "debug": false
  }
}
```

## 🔄 Adding New Modules

The toolkit is designed to be easily extensible. To add a new module:

1. **Create module directory:**
   ```bash
   mkdir -p modules/your_module
   touch modules/your_module/__init__.py
   touch modules/your_module/your_tool.py
   ```

2. **Register module in `core/toolkit_core.py`:**
   ```python
   'your-module': {
       'name': 'Your Module Name',
       'description': 'Description of your module',
       'version': '1.0',
       'category': 'Category',
       'file': 'modules/your_module/your_tool.py'
   }
   ```

3. **Add module handler in main.py:**
   ```python
   elif module == 'your-module':
       toolkit.run_your_module(sys.argv[1:])
   ```

## 📊 Output and Reports

### Report Formats
- **JSON** - Structured data for programmatic analysis
- **CSV** - Spreadsheet-compatible format
- **HTML** - Professional web-based reports
- **Markdown** - Documentation-friendly format
- **Console** - Human-readable output with colors

### Report Locations
- Generated reports are saved in the `reports/` directory
- Timestamped filenames for easy tracking
- Configurable output directory

## 🛡️ Security Considerations

### Ethical Usage
- Only test systems you own or have explicit permission to test
- Respect rate limits and robots.txt files
- Use responsibly and ethically

### Legal Compliance
- Ensure compliance with local laws and regulations
- Obtain proper authorization before testing
- Document all testing activities

## 🤝 Contributing

### Guidelines
1. Follow the existing code structure
2. Add proper documentation
3. Include error handling
4. Test thoroughly
5. Follow security best practices

### Module Development
- Use the modular architecture
- Implement proper configuration support
- Add comprehensive help and documentation
- Include example usage

## 📝 License

This project is for educational purposes. Use responsibly and in accordance with applicable laws and regulations.

## 🆘 Support

### Common Issues
1. **Import errors** - Ensure all dependencies are installed
2. **Permission errors** - Check file permissions and sudo requirements
3. **Network issues** - Verify firewall and network connectivity

### Getting Help
- Check the module help: `python3 main.py [module] --help`
- Review the configuration options
- Check the logs for detailed error messages

## 🔮 Future Roadmap

### Planned Modules
- **API Security Tester** - REST API security testing
- **Social Engineering Tools** - Phishing and reconnaissance
- **Cloud Security Scanner** - AWS, Azure, GCP testing
- **Mobile App Security** - Android/iOS application testing
- **IoT Device Scanner** - Internet of Things security testing
- **Wireless Security Tester** - WiFi and Bluetooth security
- **Container Security Scanner** - Docker and Kubernetes security
- **Threat Intelligence Platform** - IOC analysis and threat hunting

### Framework Improvements
- **GUI Interface** - Graphical user interface
- **Plugin System** - Third-party module support
- **Cloud Integration** - AWS, Azure, GCP testing
- **Automation Framework** - Automated testing workflows
- **Collaboration Features** - Team-based testing support

---

**Remember: With great power comes great responsibility. Use this toolkit ethically and legally!** 🛡️
