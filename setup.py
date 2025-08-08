#!/usr/bin/env python3
"""
Pentest Toolkit Setup Script
Installs dependencies and configures the toolkit
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_banner():
    """Print setup banner"""
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║  ██████╗ ███████╗███╗   ██╗████████╗███████╗███████╗████████╗              ║
║  ██╔══██╗██╔════╝████╗  ██║╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝              ║
║  ██████╔╝█████╗  ██╔██╗ ██║   ██║   █████╗  ███████╗   ██║                 ║
║  ██╔═══╝ ██╔══╝  ██║╚██╗██║   ██║   ██╔══╝  ╚════██║   ██║                 ║
║  ██║     ███████╗██║ ╚████║   ██║   ███████╗███████║   ██║                 ║
║  ╚═╝     ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚══════╝   ╚═╝                 ║
║                                                                              ║
║  ████████╗ ██████╗  ██████╗ ██╗  ██╗██╗████████╗                          ║
║  ╚══██╔══╝██╔═══██╗██╔═══██╗██║ ██╔╝██║╚══██╔══╝                          ║
║     ██║   ██║   ██║██║   ██║█████╔╝ ██║   ██║                             ║
║     ██║   ██║   ██║██║   ██║██╔═██╗ ██║   ██║                             ║
║     ██║   ╚██████╔╝╚██████╔╝██║  ██╗██║   ██║                             ║
║     ╚═╝    ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝   ╚═╝                             ║
║                                                                              ║
║  Setup Script - Version 1.0.0                                               ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
""")

def check_python_version():
    """Check if Python version is compatible"""
    print("🔍 Checking Python version...")
    
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro} - Compatible")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    requirements_file = Path(__file__).parent / "requirements.txt"
    
    if not requirements_file.exists():
        print("❌ requirements.txt not found")
        return False
    
    try:
        # Install dependencies
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", str(requirements_file)
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Dependencies installed successfully")
            return True
        else:
            print(f"❌ Failed to install dependencies: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error installing dependencies: {str(e)}")
        return False

def make_executable():
    """Make main.py executable"""
    print("\n🔧 Making launcher executable...")
    
    main_file = Path(__file__).parent / "main.py"
    
    if not main_file.exists():
        print("❌ main.py not found")
        return False
    
    try:
        # Make executable
        os.chmod(main_file, 0o755)
        print("✅ Launcher made executable")
        return True
    except Exception as e:
        print(f"❌ Error making executable: {str(e)}")
        return False

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = [
        "config",
        "reports", 
        "tests",
        "logs"
    ]
    
    for directory in directories:
        dir_path = Path(__file__).parent / directory
        try:
            dir_path.mkdir(exist_ok=True)
            print(f"✅ Created directory: {directory}")
        except Exception as e:
            print(f"❌ Error creating {directory}: {str(e)}")

def create_sample_config():
    """Create sample configuration file"""
    print("\n⚙️ Creating sample configuration...")
    
    config_file = Path(__file__).parent / "config" / "config.json"
    
    if config_file.exists():
        print("✅ Configuration file already exists")
        return True
    
    sample_config = {
        "general": {
            "verbose": False,
            "timeout": 10,
            "max_workers": 5,
            "output_dir": "reports"
        },
        "http_desync": {
            "default_timeout": 10,
            "max_workers": 5,
            "save_reports": True,
            "report_format": "json"
        },
        "scanner": {
            "default_timeout": 10,
            "max_concurrent": 10,
            "respect_robots": True,
            "user_agent": "Pentest-Toolkit/1.0"
        },
        "server": {
            "default_port": 8080,
            "host": "localhost",
            "debug": False
        }
    }
    
    try:
        import json
        with open(config_file, 'w') as f:
            json.dump(sample_config, f, indent=2)
        print("✅ Sample configuration created")
        return True
    except Exception as e:
        print(f"❌ Error creating configuration: {str(e)}")
        return False

def test_installation():
    """Test the installation"""
    print("\n🧪 Testing installation...")
    
    try:
        # Test importing main modules
        sys.path.insert(0, str(Path(__file__).parent))
        
        from core.toolkit_core import PentestToolkit
        from utils.banner import print_banner
        from utils.config_loader import load_config
        
        print("✅ Core modules imported successfully")
        
        # Test toolkit initialization
        toolkit = PentestToolkit()
        info = toolkit.get_toolkit_info()
        print(f"✅ Toolkit initialized: {info['name']} v{info['version']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Installation test failed: {str(e)}")
        return False

def show_next_steps():
    """Show next steps after installation"""
    print("\n" + "="*60)
    print("🎉 Installation completed successfully!")
    print("="*60)
    
    print("\n📖 Next Steps:")
    print("1. Navigate to the toolkit directory:")
    print("   cd pentest_toolkit")
    
    print("\n2. Launch the toolkit:")
    print("   python3 main.py")
    
    print("\n3. Or run specific modules:")
    print("   python3 main.py list")
    print("   python3 main.py http-desync --help")
    print("   python3 main.py scanner --help")
    
    print("\n4. Read the documentation:")
    print("   cat README.md")
    
    print("\n⚠️  Remember:")
    print("   - This tool is for educational purposes only")
    print("   - Only test systems you own or have permission to test")
    print("   - Use responsibly and ethically")
    
    print("\n🚀 Happy testing!")

def main():
    """Main setup function"""
    print_banner()
    
    print("🔧 Pentest Toolkit Setup")
    print("This script will install dependencies and configure the toolkit")
    print()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed at dependency installation")
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Create sample configuration
    create_sample_config()
    
    # Make executable
    if not make_executable():
        print("\n⚠️  Warning: Could not make launcher executable")
    
    # Test installation
    if not test_installation():
        print("\n❌ Setup failed at installation test")
        sys.exit(1)
    
    # Show next steps
    show_next_steps()

if __name__ == "__main__":
    main()
