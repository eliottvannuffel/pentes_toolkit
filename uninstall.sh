#!/bin/bash

# Pentest Toolkit Uninstallation Script
# This script removes the toolkit from the system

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
echo -e "${BLUE}║  Comprehensive Penetration Testing Framework                                ║${NC}"
echo -e "${BLUE}║  Uninstallation Script                                                      ║${NC}"
echo -e "${BLUE}║                                                                              ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════════════════════════════════════════╝${NC}"

echo -e "${YELLOW}⚠️  WARNING: This will completely remove the Pentest Toolkit from your system.${NC}"
echo -e "${YELLOW}⚠️  All global commands will no longer work.${NC}"
echo ""

# Ask for confirmation
read -p "Are you sure you want to uninstall the Pentest Toolkit? (y/N): " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}[*] Uninstallation cancelled.${NC}"
    exit 0
fi

echo -e "${BLUE}[*] Starting uninstallation...${NC}"

# Remove global executables
INSTALL_DIR="/usr/local/bin"
EXECUTABLE_NAME="pentest-toolkit"

echo -e "${BLUE}[*] Removing global executables...${NC}"

if [ -f "$INSTALL_DIR/$EXECUTABLE_NAME" ]; then
    sudo rm -f "$INSTALL_DIR/$EXECUTABLE_NAME"
    echo -e "${GREEN}[+] Removed $INSTALL_DIR/$EXECUTABLE_NAME${NC}"
else
    echo -e "${YELLOW}[*] $INSTALL_DIR/$EXECUTABLE_NAME not found${NC}"
fi

if [ -L "/usr/local/bin/pentest" ]; then
    sudo rm -f "/usr/local/bin/pentest"
    echo -e "${GREEN}[+] Removed /usr/local/bin/pentest symlink${NC}"
else
    echo -e "${YELLOW}[*] /usr/local/bin/pentest symlink not found${NC}"
fi

# Remove system directory
SYSTEM_DIR="/usr/local/share/pentest-toolkit"

echo -e "${BLUE}[*] Removing system directory...${NC}"

if [ -d "$SYSTEM_DIR" ]; then
    sudo rm -rf "$SYSTEM_DIR"
    echo -e "${GREEN}[+] Removed $SYSTEM_DIR${NC}"
else
    echo -e "${YELLOW}[*] $SYSTEM_DIR not found${NC}"
fi

echo ""
echo -e "${GREEN}╔══════════════════════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║                                                                              ║${NC}"
echo -e "${GREEN}║  🗑️  PENTEST TOOLKIT UNINSTALLATION COMPLETE! 🗑️                          ║${NC}"
echo -e "${GREEN}║                                                                              ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${GREEN}[+] Uninstallation successful!${NC}"
echo ""
echo -e "${BLUE}📋 What was removed:${NC}"
echo -e "  ${YELLOW}• Global executable: /usr/local/bin/pentest-toolkit${NC}"
echo -e "  ${YELLOW}• Symlink: /usr/local/bin/pentest${NC}"
echo -e "  ${YELLOW}• System directory: /usr/local/share/pentest-toolkit${NC}"
echo ""
echo -e "${BLUE}📋 Note:${NC}"
echo -e "  ${YELLOW}• Python dependencies are still installed${NC}"
echo -e "  ${YELLOW}• To remove dependencies, run: pip3 uninstall -r requirements.txt${NC}"
echo ""
echo -e "${GREEN}[+] The toolkit has been completely removed from your system!${NC}"
echo ""
