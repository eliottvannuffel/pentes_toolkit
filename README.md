# 🔧 Pentest Toolkit

A comprehensive penetration testing framework with a modular architecture for security researchers, penetration testers, and ethical hackers.

## 🚀 Features

### Current modules
- **HTTP/1.1 Desync Exploitation Framework (v2.0)**: Advanced HTTP request smuggling/desync techniques
- **HTTP/1.1 Scanner**: Web scanner with URL auto-discovery
- **Vulnerable Test Server**: Intentionally vulnerable HTTP server
- **Advanced Network Scanner**: Network reconnaissance and vulnerability assessment
- **Advanced Web Vulnerability Scanner**: OWASP Top 10 testing
- **Advanced Reconnaissance**: OSINT and information gathering
- **Advanced Exploitation Framework**: Offensive techniques and exploit development
- **Advanced Report Generator**: Professional reports (CSV/JSON/etc.)
- **SharePoint Exploitation Framework**: CVE-2025-53770 (RCE) and CVE-2025-53771 (Path Traversal)
- **SharePoint Vulnerability Scanner**: Comprehensive SharePoint checks
- **macOS Sploitlight Exploitation Framework**: CVE-2025-31199 Spotlight Plugin TCC bypass
- **Android/iOS Mobile Exploitation**: Mobile-focused exploitation modules

### Framework capabilities
- **Modular architecture**: Add tools quickly by registering them in `core/toolkit_core.py`
- **Unified interface**: Single launcher for all modules via `main.py`
- **Interactive menu**: TUI with an animated banner and highlights
- **Configuration management**: Centralized settings via `config/config.json`
- **Concurrent execution**: Multi-threaded operations where applicable
- **Colorful UX**: Animated banner, matrix effect, and spinners in `utils/banner.py`

## ⚠️ WARNING

Only use this toolkit for educational purposes and authorized testing on systems you own or explicitly have permission to test. The authors are not responsible for misuse.

## 📦 Installation

### Prerequisites
- Python 3.8+
- pip

### Local install (recommended for development)
```bash
cd pentest_toolkit
python3 -m pip install -r requirements.txt
chmod +x main.py
```

### Global install (optional)
Requires sudo to copy files to system locations and create a launcher.
```bash
cd pentest_toolkit
sudo bash install.sh

# After install
pentest-toolkit --help
pentest list
```

### Update / Uninstall
```bash
# Update (Python version)
python3 update.py

# Update (shell version)
bash update.sh

# Uninstall
sudo bash uninstall.sh
```

## 🎯 Quick start

### Interactive mode
```bash
python3 main.py
```

### Command line mode
```bash
# List all modules and show info
python3 main.py list
python3 main.py info

# HTTP desync framework
python3 main.py http-desync --help

# HTTP scanner
python3 main.py scanner --help

# Vulnerable server
python3 main.py server --help

# Network / Web / Recon
python3 main.py network-scanner --help
python3 main.py web-scanner --help
python3 main.py reconnaissance --help

# Exploitation / Reports
python3 main.py exploit-framework --help
python3 main.py report-generator --help

# SharePoint
python3 main.py sharepoint-scanner -t https://sharepoint.company.com
python3 main.py sharepoint-exploit -t https://sharepoint.company.com

# macOS Sploitlight
python3 main.py macos-sploitlight --check

# Mobile exploitation
python3 main.py android-exploits --help
python3 main.py ios-exploits --help
```

Note: The animated banner, matrix effect, and usage hints are shown automatically when launching `main.py`.

## 🔧 Module usage

### HTTP/1.1 Desync Exploitation Framework
```bash
python3 main.py http-desync -t example.com --ssl --workers 8
python3 main.py http-desync -t example.com --ssl --attack header-injection --verbose
```

### HTTP/1.1 Scanner (with discovery)
```bash
python3 main.py scanner -u example.com
python3 main.py scanner -f urls.txt -o results.csv
python3 main.py scanner --auto-discover --discovery-method search --keywords api web
python3 main.py scanner --auto-discover --discovery-method crawl --start-url https://example.com
```

### Vulnerable Test Server
```bash
python3 main.py server
python3 main.py server --port 9090 --debug
```

### SharePoint Scanner & Exploitation
```bash
python3 main.py sharepoint-scanner -t https://sharepoint.company.com -o report.json
python3 main.py sharepoint-exploit -t https://sharepoint.company.com --check-only
```

### Other modules
```bash
python3 main.py network-scanner --help
python3 main.py web-scanner --help
python3 main.py reconnaissance --help
python3 main.py exploit-framework --help
python3 main.py report-generator --help
python3 main.py macos-sploitlight --help
python3 main.py android-exploits --help
python3 main.py ios-exploits --help
```

## 📁 Project structure

```
pentest_toolkit/
├── main.py                  # Main launcher
├── requirements.txt         # Dependencies
├── README.md
├── install.sh               # Global install script
├── uninstall.sh             # Global uninstall script
├── update.py                # Python updater
├── update.sh                # Shell updater
├── config/
│   └── config.json          # Central configuration
├── core/
│   └── toolkit_core.py      # Module registry, menu, dispatch
├── utils/
│   ├── banner.py            # Banner/animations
│   └── config_loader.py     # Config load/merge/save helpers
├── modules/
│   ├── http_desync/
│   │   └── desync_framework.py
│   ├── scanners/
│   │   ├── http_scanner.py
│   │   └── sharepoint_vulnerability_scanner.py
│   ├── exploits/
│   │   └── vulnerable_server.py
│   ├── network/
│   │   └── advanced_network_scanner.py
│   ├── web/
│   │   └── advanced_web_scanner.py
│   ├── recon/
│   │   └── advanced_reconnaissance.py
│   ├── exploitation/
│   │   ├── advanced_exploit_framework.py
│   │   ├── advanced_server_vulnerabilities.py
│   │   ├── critical_web_vulnerabilities.py
│   │   ├── sharepoint_exploit_framework.py
│   │   ├── macos_sploitlight_exploit.py
│   │   ├── android_framework_exploit.py
│   │   ├── android_mobile_exploits.py
│   │   ├── ios_mobile_exploits.py
│   │   └── qualcomm_gpu_exploit.py
│   └── reporting/
│       └── advanced_report_generator.py
├── logs/                    # Runtime logs
└── modules/*/tests/         # Per-module tests
```

## ⚙️ Configuration

Configuration is centralized in `config/config.json`. Defaults are applied and merged with your overrides.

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

## 🔄 Adding new modules

1) Create your module under `modules/<your_module>/` and add an entry file.
2) Register it in `core/toolkit_core.py` by adding a new key to `self.modules` with the `file` path.
3) Optionally add a convenience handler in `main.py` (or use `toolkit.run_module('<id>', args)`).

Example registry entry:
```python
'your-module': {
    'name': 'Your Module Name',
    'description': 'Description of your module',
    'version': '1.0',
    'category': 'Category',
    'file': 'modules/your_module/your_tool.py'
}
```

## 📊 Output and reports
- Formats: **JSON**, **CSV**, and console output
- Location: Saved under the configured `output_dir` (default: `reports/`). The directory is created if missing.

## 🛡️ Security considerations
- Only test systems you own or have explicit permission to assess
- Respect target rate limits and robots.txt when scanning
- Ensure compliance with laws and organizational policies

## 🤝 Contributing
- Follow the existing structure and code style
- Add documentation and help output for new modules
- Include robust error handling and tests where possible

## 📝 License

This project is for educational purposes. Use responsibly and lawfully.

## 🆘 Support
- Run: `python3 main.py [module] --help`
- Review `config/config.json` for settings
- Check `logs/` for runtime diagnostics

## 🔮 Roadmap (high level)
- API security testing, cloud scanning, social engineering tooling
- Wireless/IoT testing, container/Kubernetes security
- GUI, plugin system, workflow automation

---

With great power comes great responsibility. Use this toolkit ethically and legally. 🛡️
