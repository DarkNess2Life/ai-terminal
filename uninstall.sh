#!/bin/bash
"""
AI Terminal - Uninstall
Removes AI Terminal completely
"""

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}🤖 AI Terminal - Uninstall${NC}"
echo "============================="

# Check if running as root
if [[ $EUID -ne 0 ]]; then
    echo -e "${RED}❌ This script must be run as root (use sudo)${NC}"
    echo "Run: sudo ./uninstall.sh"
    exit 1
fi

echo -e "${GREEN}✅ Uninstalling system-wide installation${NC}"

# Remove launchers
echo -e "${BLUE}🗑️  Removing launchers...${NC}"
rm -f /usr/local/bin/ai-terminal
rm -f /usr/local/bin/ai-terminal-advanced

# Remove installation directory
echo -e "${BLUE}🗑️  Removing installation directory...${NC}"
if [ -d "/opt/ai-terminal" ]; then
    rm -rf /opt/ai-terminal
fi

# Remove configuration
echo -e "${BLUE}🗑️  Removing configuration...${NC}"
if [ -d "/etc/ai-terminal" ]; then
    rm -rf /etc/ai-terminal
fi

echo ""
echo -e "${GREEN}✅ AI Terminal uninstalled successfully!${NC}"
echo ""
echo -e "${BLUE}📋 Removed:${NC}"
echo "  • Installation directory: /opt/ai-terminal"
echo "  • Configuration: /etc/ai-terminal"
echo "  • Launchers: /usr/local/bin/ai-terminal*"
echo ""
echo -e "${GREEN}🚀 AI Terminal has been completely removed!${NC}"
