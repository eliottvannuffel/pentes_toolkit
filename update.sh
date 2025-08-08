#!/bin/bash

# Pentest Toolkit Update Script
# Version 1.0.0
# Updates the toolkit to the latest version

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Banner
echo -e "${CYAN}"
cat << "EOF"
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
EOF
echo -e "${NC}"

echo -e "${BLUE}🔄 Pentest Toolkit Update Script${NC}"
echo -e "${YELLOW}This script will update your toolkit to the latest version${NC}"
echo ""

# Function to print status messages
print_status() {
    echo -e "${GREEN}[+]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

print_error() {
    echo -e "${RED}[-]${NC} $1"
}

print_info() {
    echo -e "${BLUE}[*]${NC} $1"
}

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to backup current installation
backup_installation() {
    print_info "Creating backup of current installation..."
    
    BACKUP_DIR="backup_$(date +%Y%m%d_%H%M%S)"
    mkdir -p "$BACKUP_DIR"
    
    # Copy important files
    cp -r config "$BACKUP_DIR/" 2>/dev/null || true
    cp -r reports "$BACKUP_DIR/" 2>/dev/null || true
    cp -r logs "$BACKUP_DIR/" 2>/dev/null || true
    cp requirements.txt "$BACKUP_DIR/" 2>/dev/null || true
    
    print_status "Backup created: $BACKUP_DIR"
}

# Function to restore backup
restore_backup() {
    if [ -d "$BACKUP_DIR" ]; then
        print_warning "Restoring from backup..."
        cp -r "$BACKUP_DIR"/* . 2>/dev/null || true
        print_status "Backup restored"
    fi
}

# Function to check Python version
check_python() {
    print_info "Checking Python version..."
    
    if ! command_exists python3; then
        print_error "Python 3 is not installed. Please install Python 3.8+ first."
        exit 1
    fi
    
    PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
    PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
    PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)
    
    if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 8 ]); then
        print_error "Python 3.8+ is required. Current version: $PYTHON_VERSION"
        exit 1
    fi
    
    print_status "Python $PYTHON_VERSION - Compatible"
}

# Function to check if we're in a git repository
check_git_repo() {
    print_info "Checking if this is a git repository..."
    
    if [ ! -d ".git" ]; then
        print_warning "Not a git repository. Skipping git update."
        return 1
    fi
    
    if ! command_exists git; then
        print_warning "Git is not installed. Skipping git update."
        return 1
    fi
    
    print_status "Git repository detected"
    return 0
}

# Function to update from git
update_from_git() {
    print_info "Updating from git repository..."
    
    # Check if there are uncommitted changes
    if [ -n "$(git status --porcelain)" ]; then
        print_warning "You have uncommitted changes. Stashing them..."
        git stash push -m "Auto-stash before update $(date)"
    fi
    
    # Fetch latest changes
    print_info "Fetching latest changes..."
    git fetch origin
    
    # Check if we're behind
    LOCAL_COMMIT=$(git rev-parse HEAD)
    REMOTE_COMMIT=$(git rev-parse origin/main 2>/dev/null || git rev-parse origin/master 2>/dev/null)
    
    if [ "$LOCAL_COMMIT" = "$REMOTE_COMMIT" ]; then
        print_status "Already up to date with remote repository"
        return 0
    fi
    
    # Pull latest changes
    print_info "Pulling latest changes..."
    git pull origin main 2>/dev/null || git pull origin master 2>/dev/null
    
    print_status "Git repository updated successfully"
}

# Function to update dependencies
update_dependencies() {
    print_info "Updating Python dependencies..."
    
    if [ -f "requirements.txt" ]; then
        print_info "Installing/updating dependencies from requirements.txt..."
        python3 -m pip install --upgrade pip
        python3 -m pip install -r requirements.txt --upgrade
        print_status "Dependencies updated successfully"
    else
        print_warning "requirements.txt not found. Skipping dependency update."
    fi
}

# Function to verify installation
verify_installation() {
    print_info "Verifying installation..."
    
    # Test core imports
    if python3 -c "import sys; sys.path.append('.'); from core.toolkit_core import PentestToolkit; print('Core modules imported successfully')" 2>/dev/null; then
        print_status "Core modules imported successfully"
    else
        print_error "Failed to import core modules"
        return 1
    fi
    
    # Test main script
    if python3 main.py --version >/dev/null 2>&1; then
        print_status "Main script working correctly"
    else
        print_error "Main script test failed"
        return 1
    fi
    
    # Test module listing
    if python3 main.py list >/dev/null 2>&1; then
        print_status "Module listing working correctly"
    else
        print_error "Module listing test failed"
        return 1
    fi
    
    print_status "Installation verification completed"
    return 0
}

# Function to show update summary
show_summary() {
    echo ""
    echo -e "${CYAN}============================================================${NC}"
    echo -e "${GREEN}🎉 Update completed successfully!${NC}"
    echo -e "${CYAN}============================================================${NC}"
    echo ""
    
    # Show current version info
    if [ -f "setup.py" ]; then
        VERSION=$(grep -o 'version="[^"]*"' setup.py | cut -d'"' -f2)
        echo -e "${BLUE}Current Version:${NC} $VERSION"
    fi
    
    # Show available modules
    echo ""
    echo -e "${BLUE}Available Modules:${NC}"
    python3 main.py list 2>/dev/null | grep -E "^  •|^🔧" || echo "  (Run 'python3 main.py list' to see all modules)"
    
    echo ""
    echo -e "${YELLOW}📖 Next Steps:${NC}"
    echo "1. Test the toolkit: python3 main.py list"
    echo "2. Run a module: python3 main.py [module] --help"
    echo "3. Check for new features in README.md"
    echo ""
    echo -e "${YELLOW}⚠️  Remember:${NC}"
    echo "   - This tool is for educational purposes only"
    echo "   - Only test systems you own or have permission to test"
    echo "   - Use responsibly and ethically"
    echo ""
    echo -e "${GREEN}🚀 Happy testing!${NC}"
}

# Function to show changelog
show_changelog() {
    if [ -f "CHANGELOG.md" ]; then
        echo ""
        echo -e "${CYAN}📋 Recent Changes:${NC}"
        echo -e "${CYAN}============================================================${NC}"
        head -20 CHANGELOG.md | grep -E "^##|^###|^-" || echo "No recent changes documented"
        echo -e "${CYAN}============================================================${NC}"
    fi
}

# Main update function
main() {
    echo -e "${YELLOW}Starting Pentest Toolkit update...${NC}"
    echo ""
    
    # Store current directory
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    cd "$SCRIPT_DIR"
    
    # Create backup
    backup_installation
    
    # Check Python
    check_python
    
    # Check and update git repository
    if check_git_repo; then
        update_from_git
    fi
    
    # Update dependencies
    update_dependencies
    
    # Verify installation
    if ! verify_installation; then
        print_error "Installation verification failed. Restoring backup..."
        restore_backup
        exit 1
    fi
    
    # Show summary
    show_summary
    show_changelog
    
    print_status "Update completed successfully!"
}

# Handle command line arguments
case "${1:-}" in
    --help|-h)
        echo "Usage: $0 [OPTIONS]"
        echo ""
        echo "Options:"
        echo "  --help, -h     Show this help message"
        echo "  --force, -f    Force update even if already up to date"
        echo "  --backup, -b   Create backup only (don't update)"
        echo "  --restore, -r  Restore from latest backup"
        echo ""
        echo "Examples:"
        echo "  $0              # Normal update"
        echo "  $0 --force      # Force update"
        echo "  $0 --backup     # Create backup only"
        exit 0
        ;;
    --force|-f)
        FORCE_UPDATE=true
        ;;
    --backup|-b)
        backup_installation
        print_status "Backup created successfully"
        exit 0
        ;;
    --restore|-r)
        LATEST_BACKUP=$(ls -td backup_* 2>/dev/null | head -1)
        if [ -n "$LATEST_BACKUP" ]; then
            print_info "Restoring from $LATEST_BACKUP..."
            cp -r "$LATEST_BACKUP"/* . 2>/dev/null || true
            print_status "Restored from $LATEST_BACKUP"
        else
            print_error "No backup found to restore"
            exit 1
        fi
        exit 0
        ;;
    *)
        main
        ;;
esac
