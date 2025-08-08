#!/usr/bin/env python3
"""
Pentest Toolkit Update Script
Version 1.0.0
Cross-platform update script for the pentest toolkit
"""

import os
import sys
import shutil
import subprocess
import json
import datetime
import argparse
from pathlib import Path
from typing import Optional, List, Dict, Any

# Colors for output
class Colors:
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    BLUE = '\033[0;34m'
    PURPLE = '\033[0;35m'
    CYAN = '\033[0;36m'
    NC = '\033[0m'  # No Color

class UpdateScript:
    def __init__(self):
        self.script_dir = Path(__file__).parent.absolute()
        self.backup_dir: Optional[Path] = None
        self.force_update = False
        
    def print_banner(self):
        """Print the toolkit banner"""
        banner = """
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
║     ╚═╝    ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚═╝   ╚═╝                             ║
║                                                                              ║
║  Update Script - Version 1.0.0                                              ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
        print(f"{Colors.CYAN}{banner}{Colors.NC}")
        print(f"{Colors.BLUE}🔄 Pentest Toolkit Update Script{Colors.NC}")
        print(f"{Colors.YELLOW}This script will update your toolkit to the latest version{Colors.NC}")
        print()

    def print_status(self, message: str):
        """Print a status message"""
        print(f"{Colors.GREEN}[+]{Colors.NC} {message}")

    def print_warning(self, message: str):
        """Print a warning message"""
        print(f"{Colors.YELLOW}[!]{Colors.NC} {message}")

    def print_error(self, message: str):
        """Print an error message"""
        print(f"{Colors.RED}[-]{Colors.NC} {message}")

    def print_info(self, message: str):
        """Print an info message"""
        print(f"{Colors.BLUE}[*]{Colors.NC} {message}")

    def run_command(self, command: List[str], capture_output: bool = True) -> subprocess.CompletedProcess:
        """Run a command and return the result"""
        try:
            if capture_output:
                return subprocess.run(command, capture_output=True, text=True, check=True)
            else:
                return subprocess.run(command, check=True)
        except subprocess.CalledProcessError as e:
            raise e

    def check_python_version(self):
        """Check if Python version is compatible"""
        self.print_info("Checking Python version...")
        
        version = sys.version_info
        if version.major < 3 or (version.major == 3 and version.minor < 8):
            self.print_error(f"Python 3.8+ is required. Current version: {version.major}.{version.minor}")
            sys.exit(1)
        
        self.print_status(f"Python {version.major}.{version.minor} - Compatible")

    def create_backup(self):
        """Create a backup of the current installation"""
        self.print_info("Creating backup of current installation...")
        
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        self.backup_dir = self.script_dir / f"backup_{timestamp}"
        self.backup_dir.mkdir(exist_ok=True)
        
        # Files and directories to backup
        backup_items = ['config', 'reports', 'logs', 'requirements.txt']
        
        for item in backup_items:
            item_path = self.script_dir / item
            if item_path.exists():
                if item_path.is_dir():
                    shutil.copytree(item_path, self.backup_dir / item, dirs_exist_ok=True)
                else:
                    shutil.copy2(item_path, self.backup_dir / item)
        
        self.print_status(f"Backup created: {self.backup_dir.name}")

    def restore_backup(self):
        """Restore from backup"""
        if self.backup_dir and self.backup_dir.exists():
            self.print_warning("Restoring from backup...")
            for item in self.backup_dir.iterdir():
                if item.is_dir():
                    shutil.copytree(item, self.script_dir / item.name, dirs_exist_ok=True)
                else:
                    shutil.copy2(item, self.script_dir / item.name)
            self.print_status("Backup restored")

    def check_git_repo(self) -> bool:
        """Check if this is a git repository"""
        self.print_info("Checking if this is a git repository...")
        
        git_dir = self.script_dir / ".git"
        if not git_dir.exists():
            self.print_warning("Not a git repository. Skipping git update.")
            return False
        
        try:
            self.run_command(['git', '--version'])
        except (subprocess.CalledProcessError, FileNotFoundError):
            self.print_warning("Git is not installed. Skipping git update.")
            return False
        
        self.print_status("Git repository detected")
        return True

    def update_from_git(self):
        """Update from git repository"""
        self.print_info("Updating from git repository...")
        
        try:
            # Check for uncommitted changes
            result = self.run_command(['git', 'status', '--porcelain'])
            if result.stdout.strip():
                self.print_warning("You have uncommitted changes. Stashing them...")
                self.run_command(['git', 'stash', 'push', '-m', f'Auto-stash before update {datetime.datetime.now()}'])
            
            # Fetch latest changes
            self.print_info("Fetching latest changes...")
            self.run_command(['git', 'fetch', 'origin'])
            
            # Check if we're behind
            local_commit = self.run_command(['git', 'rev-parse', 'HEAD']).stdout.strip()
            
            try:
                remote_commit = self.run_command(['git', 'rev-parse', 'origin/main']).stdout.strip()
            except subprocess.CalledProcessError:
                try:
                    remote_commit = self.run_command(['git', 'rev-parse', 'origin/master']).stdout.strip()
                except subprocess.CalledProcessError:
                    self.print_warning("Could not determine remote branch")
                    return
            
            if local_commit == remote_commit:
                self.print_status("Already up to date with remote repository")
                return
            
            # Pull latest changes
            self.print_info("Pulling latest changes...")
            try:
                self.run_command(['git', 'pull', 'origin', 'main'])
            except subprocess.CalledProcessError:
                self.run_command(['git', 'pull', 'origin', 'master'])
            
            self.print_status("Git repository updated successfully")
            
        except subprocess.CalledProcessError as e:
            self.print_error(f"Git update failed: {e}")
            raise

    def update_dependencies(self):
        """Update Python dependencies"""
        self.print_info("Updating Python dependencies...")
        
        requirements_file = self.script_dir / "requirements.txt"
        if not requirements_file.exists():
            self.print_warning("requirements.txt not found. Skipping dependency update.")
            return
        
        try:
            # Upgrade pip
            self.print_info("Upgrading pip...")
            self.run_command([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pip'])
            
            # Install/upgrade dependencies
            self.print_info("Installing/updating dependencies from requirements.txt...")
            self.run_command([sys.executable, '-m', 'pip', 'install', '-r', str(requirements_file), '--upgrade'])
            
            self.print_status("Dependencies updated successfully")
            
        except subprocess.CalledProcessError as e:
            self.print_error(f"Dependency update failed: {e}")
            raise

    def verify_installation(self) -> bool:
        """Verify the installation"""
        self.print_info("Verifying installation...")
        
        try:
            # Test core imports
            self.run_command([sys.executable, '-c', 
                'import sys; sys.path.append("."); from core.toolkit_core import PentestToolkit; print("Core modules imported successfully")'])
            self.print_status("Core modules imported successfully")
            
            # Test main script
            self.run_command([sys.executable, 'main.py', '--version'], capture_output=True)
            self.print_status("Main script working correctly")
            
            # Test module listing
            self.run_command([sys.executable, 'main.py', 'list'], capture_output=True)
            self.print_status("Module listing working correctly")
            
            self.print_status("Installation verification completed")
            return True
            
        except subprocess.CalledProcessError as e:
            self.print_error(f"Installation verification failed: {e}")
            return False

    def show_summary(self):
        """Show update summary"""
        print()
        print(f"{Colors.CYAN}============================================================{Colors.NC}")
        print(f"{Colors.GREEN}🎉 Update completed successfully!{Colors.NC}")
        print(f"{Colors.CYAN}============================================================{Colors.NC}")
        print()
        
        # Show current version info
        setup_file = self.script_dir / "setup.py"
        if setup_file.exists():
            try:
                with open(setup_file, 'r') as f:
                    content = f.read()
                    import re
                    version_match = re.search(r'version="([^"]*)"', content)
                    if version_match:
                        print(f"{Colors.BLUE}Current Version:{Colors.NC} {version_match.group(1)}")
            except:
                pass
        
        # Show available modules
        print()
        print(f"{Colors.BLUE}Available Modules:{Colors.NC}")
        try:
            result = self.run_command([sys.executable, 'main.py', 'list'], capture_output=True)
            lines = result.stdout.split('\n')
            for line in lines:
                if '•' in line or '🔧' in line:
                    print(f"  {line.strip()}")
        except:
            print("  (Run 'python3 main.py list' to see all modules)")
        
        print()
        print(f"{Colors.YELLOW}📖 Next Steps:{Colors.NC}")
        print("1. Test the toolkit: python3 main.py list")
        print("2. Run a module: python3 main.py [module] --help")
        print("3. Check for new features in README.md")
        print()
        print(f"{Colors.YELLOW}⚠️  Remember:{Colors.NC}")
        print("   - This tool is for educational purposes only")
        print("   - Only test systems you own or have permission to test")
        print("   - Use responsibly and ethically")
        print()
        print(f"{Colors.GREEN}🚀 Happy testing!{Colors.NC}")

    def show_changelog(self):
        """Show recent changelog"""
        changelog_file = self.script_dir / "CHANGELOG.md"
        if changelog_file.exists():
            print()
            print(f"{Colors.CYAN}📋 Recent Changes:{Colors.NC}")
            print(f"{Colors.CYAN}============================================================{Colors.NC}")
            try:
                with open(changelog_file, 'r') as f:
                    lines = f.readlines()[:20]
                    for line in lines:
                        if line.startswith(('##', '###', '-')):
                            print(line.rstrip())
            except:
                print("No recent changes documented")
            print(f"{Colors.CYAN}============================================================{Colors.NC}")

    def create_backup_only(self):
        """Create backup only"""
        self.create_backup()
        self.print_status("Backup created successfully")

    def restore_latest_backup(self):
        """Restore from latest backup"""
        backup_dirs = list(self.script_dir.glob("backup_*"))
        if not backup_dirs:
            self.print_error("No backup found to restore")
            sys.exit(1)
        
        latest_backup = max(backup_dirs, key=lambda x: x.stat().st_mtime)
        self.print_info(f"Restoring from {latest_backup.name}...")
        
        for item in latest_backup.iterdir():
            if item.is_dir():
                shutil.copytree(item, self.script_dir / item.name, dirs_exist_ok=True)
            else:
                shutil.copy2(item, self.script_dir / item.name)
        
        self.print_status(f"Restored from {latest_backup.name}")

    def main(self):
        """Main update function"""
        self.print_banner()
        
        # Change to script directory
        os.chdir(self.script_dir)
        
        # Create backup
        self.create_backup()
        
        # Check Python version
        self.check_python_version()
        
        # Check and update git repository
        if self.check_git_repo():
            self.update_from_git()
        
        # Update dependencies
        self.update_dependencies()
        
        # Verify installation
        if not self.verify_installation():
            self.print_error("Installation verification failed. Restoring backup...")
            self.restore_backup()
            sys.exit(1)
        
        # Show summary
        self.show_summary()
        self.show_changelog()
        
        self.print_status("Update completed successfully!")

def main():
    parser = argparse.ArgumentParser(description="Pentest Toolkit Update Script")
    parser.add_argument('--force', '-f', action='store_true', help='Force update even if already up to date')
    parser.add_argument('--backup', '-b', action='store_true', help='Create backup only (don\'t update)')
    parser.add_argument('--restore', '-r', action='store_true', help='Restore from latest backup')
    
    args = parser.parse_args()
    
    updater = UpdateScript()
    
    if args.backup:
        updater.create_backup_only()
        return
    
    if args.restore:
        updater.restore_latest_backup()
        return
    
    updater.main()

if __name__ == "__main__":
    main()
