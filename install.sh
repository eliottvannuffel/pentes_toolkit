#!/bin/bash

# Pentest Toolkit Installation Script
# This script installs the toolkit globally and adds it to PATH

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔══════════════════════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║                                                                              ║${NC}"
echo -e "${BLUE}║  ██╗   ██╗██╗███╗   ███╗███████╗██████╗  ██████╗ ██████╗ ████████╗              ║${NC}"
echo -e "${BLUE}║  ██║   ██║██║████╗ ████║██╔════╝██╔══██╗██╔═══██╗██╔══██╗╚══██╔══╝              ║${NC}"
echo -e "${BLUE}║  ██║   ██║██║██╔████╔██║█████╗  ██████╔╝██║   ██║██████╔╝   ██║                 ║${NC}"
echo -e "${BLUE}║  ╚██╗ ██╔╝██║██║╚██╔╝██║██╔══╝  ██╔══██╗██║   ██║██╔═══╝    ██║                 ║${NC}"
echo -e "${BLUE}║   ╚████╔╝ ██║██║ ╚═╝ ██║███████╗██║  ██║╚██████╔╝██║        ██║                 ║${NC}"
echo -e "${BLUE}║    ╚═══╝  ╚═╝╚═╝     ╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝        ╚═╝                 ║${NC}"
echo -e "${BLUE}║                                                                              ║${NC}"
echo -e "${BLUE}║  ██████╗ ███████╗███╗   ██╗████████╗███████╗███████╗████████╗              ║${NC}"
echo -e "${BLUE}║  ██╔══██╗██╔════╝████╗  ██║╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝              ║${NC}"
echo -e "${BLUE}║  ██████╔╝█████╗  ██╔██╗ ██║   ██║   █████╗  ███████╗   ██║                 ║${NC}"
echo -e "${BLUE}║  ██╔═══╝ ██╔══╝  ██║╚██╗██║   ██║   ██╔══╝  ╚════██║   ██║                 ║${NC}"
echo -e "${BLUE}║  ██║     ███████╗██║ ╚████║   ██║   ███████╗███████║   ██║                 ║${NC}"
echo -e "${BLUE}║  ╚═╝     ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚══════╝   ╚═╝                 ║${NC}"
echo -e "${BLUE}║                                                                              ║${NC}"
echo -e "${BLUE}║  ███████╗ ██████╗  ██████╗ ██╗  ██╗██╗████████╗                          ║${NC}"
echo -e "${BLUE}║  ╚══██╔══╝██╔═══██╗██╔═══██╗██║ ██╔╝██║╚══██╔══╝                          ║${NC}"
echo -e "${BLUE}║     ██║   ██║   ██║██║   ██║█████╔╝ ██║   ██║                             ║${NC}"
echo -e "${BLUE}║     ██║   ██║   ██║██║   ██║██╔═██╗ ██║   ██║                             ║${NC}"
echo -e "${BLUE}║     ██║   ╚██████╔╝╚██████╔╝██║  ██╗██║   ██║                             ║${NC}"
echo -e "${BLUE}║     ╚═╝    ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝   ╚═╝                             ║${NC}"
echo -e "${BLUE}║                                                                              ║${NC}"
echo -e "${BLUE}║  Comprehensive Penetration Testing Framework                                ║${NC}"
echo -e "${BLUE}║  Global Installation Script                                                ║${NC}"
echo -e "${BLUE}║                                                                              ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════════════════════════════════════════╝${NC}"

echo -e "${YELLOW}⚠️  WARNING: This tool is for educational and authorized testing purposes only.${NC}"
echo -e "${YELLOW}⚠️  Only use against systems you own or have explicit permission to test.${NC}"
echo ""

# Get the current directory (where the script is located)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOOLKIT_DIR="$SCRIPT_DIR"

echo -e "${BLUE}[*] Installing Pentest Toolkit globally...${NC}"

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}[!] Error: Python 3 is not installed. Please install Python 3 first.${NC}"
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo -e "${RED}[!] Error: pip3 is not installed. Please install pip3 first.${NC}"
    exit 1
fi

echo -e "${GREEN}[+] Python 3 and pip3 found${NC}"

# Install Python dependencies
echo -e "${BLUE}[*] Installing Python dependencies...${NC}"
cd "$TOOLKIT_DIR"
pip3 install -r requirements.txt

echo -e "${GREEN}[+] Dependencies installed successfully${NC}"

# Create the global executable script
INSTALL_DIR="/usr/local/bin"
EXECUTABLE_NAME="pentest-toolkit"

echo -e "${BLUE}[*] Creating global executable...${NC}"

# Create the executable script
cat > "$INSTALL_DIR/$EXECUTABLE_NAME" << 'EOF'
#!/bin/bash

# Pentest Toolkit Global Launcher
# This script launches the pentest toolkit from anywhere

# Get the directory where the toolkit is installed
TOOLKIT_DIR="/usr/local/share/pentest-toolkit"

# Check if toolkit directory exists
if [ ! -d "$TOOLKIT_DIR" ]; then
    echo "Error: Pentest Toolkit not found at $TOOLKIT_DIR"
    echo "Please reinstall the toolkit."
    exit 1
fi

# Change to toolkit directory and run
cd "$TOOLKIT_DIR"
python3 main.py "$@"
EOF

# Make the executable script executable
chmod +x "$INSTALL_DIR/$EXECUTABLE_NAME"

echo -e "${GREEN}[+] Global executable created at $INSTALL_DIR/$EXECUTABLE_NAME${NC}"

# Copy toolkit to system directory
SYSTEM_DIR="/usr/local/share/pentest-toolkit"
echo -e "${BLUE}[*] Installing toolkit to system directory...${NC}"

# Create system directory
sudo mkdir -p "$SYSTEM_DIR"

# Copy all files to system directory
sudo cp -r "$TOOLKIT_DIR"/* "$SYSTEM_DIR/"

echo -e "${GREEN}[+] Toolkit installed to $SYSTEM_DIR${NC}"

# Create a symlink for easier access
echo -e "${BLUE}[*] Creating symlink...${NC}"
sudo ln -sf "$INSTALL_DIR/$EXECUTABLE_NAME" "/usr/local/bin/pentest"

echo -e "${GREEN}[+] Symlink created: pentest -> pentest-toolkit${NC}"

# Update the executable to point to the correct directory
sudo sed -i "s|TOOLKIT_DIR=\"/usr/local/share/pentest-toolkit\"|TOOLKIT_DIR=\"$SYSTEM_DIR\"|g" "$INSTALL_DIR/$EXECUTABLE_NAME"

echo ""
echo -e "${GREEN}╔══════════════════════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║                                                                              ║${NC}"
echo -e "${GREEN}║  🎉 PENTEST TOOLKIT INSTALLATION COMPLETE! 🎉                              ║${NC}"
echo -e "${GREEN}║                                                                              ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${GREEN}[+] Installation successful!${NC}"
echo ""
echo -e "${BLUE}📋 Usage Examples:${NC}"
echo -e "  ${YELLOW}pentest-toolkit --help${NC}                    # Show help"
echo -e "  ${YELLOW}pentest-toolkit list${NC}                      # List all modules"
echo -e "  ${YELLOW}pentest-toolkit http-desync --help${NC}        # HTTP desync framework"
echo -e "  ${YELLOW}pentest-toolkit exploit-framework --help${NC}  # Exploitation framework"
echo -e "  ${YELLOW}pentest-toolkit sharepoint-scanner -t https://example.com${NC}"
echo ""
echo -e "${BLUE}📋 Alternative Commands:${NC}"
echo -e "  ${YELLOW}pentest --help${NC}                           # Short command"
echo -e "  ${YELLOW}pentest list${NC}                             # List modules"
echo ""
echo -e "${BLUE}📋 Available Commands:${NC}"
echo -e "  ${YELLOW}pentest-toolkit${NC} or ${YELLOW}pentest${NC}  # Main launcher"
echo ""
echo -e "${GREEN}[+] The toolkit is now available globally from any directory!${NC}"
echo ""
echo -e "${YELLOW}⚠️  Remember: Only use for authorized testing!${NC}"
echo ""
