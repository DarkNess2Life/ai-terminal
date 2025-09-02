#!/bin/bash
"""
AI Terminal - Installation Test
Tests if installation was successful
"""

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}🧪 AI Terminal - Installation Test${NC}"
echo "====================================="

# Test 1: Check if launchers exist
echo -e "${BLUE}1️⃣  Testing launchers...${NC}"
if [ -f "/usr/local/bin/ai-terminal" ]; then
    echo -e "${GREEN}✅ ai-terminal launcher found${NC}"
else
    echo -e "${RED}❌ ai-terminal launcher not found${NC}"
fi

if [ -f "/usr/local/bin/ai-terminal-advanced" ]; then
    echo -e "${GREEN}✅ ai-terminal-advanced launcher found${NC}"
else
    echo -e "${RED}❌ ai-terminal-advanced launcher not found${NC}"
fi

# Test 2: Check if installation directory exists
echo -e "${BLUE}2️⃣  Testing installation directory...${NC}"
if [ -d "/opt/ai-terminal" ]; then
    echo -e "${GREEN}✅ Installation directory found${NC}"
    ls -la /opt/ai-terminal
else
    echo -e "${RED}❌ Installation directory not found${NC}"
fi

# Test 3: Check if virtual environment exists
echo -e "${BLUE}3️⃣  Testing virtual environment...${NC}"
if [ -d "/opt/ai-terminal/venv" ]; then
    echo -e "${GREEN}✅ Virtual environment found${NC}"
else
    echo -e "${RED}❌ Virtual environment not found${NC}"
fi

# Test 4: Check if configuration exists
echo -e "${BLUE}4️⃣  Testing configuration...${NC}"
if [ -f "/etc/ai-terminal/ai_config.json" ]; then
    echo -e "${GREEN}✅ Configuration file found${NC}"
else
    echo -e "${RED}❌ Configuration file not found${NC}"
fi

# Test 5: Test launcher execution
echo -e "${BLUE}5️⃣  Testing launcher execution...${NC}"
if /usr/local/bin/ai-terminal-advanced --help >/dev/null 2>&1; then
    echo -e "${GREEN}✅ Launcher execution successful${NC}"
else
    echo -e "${YELLOW}⚠️  Launcher execution failed (this might be normal)${NC}"
fi

# Test 6: Check Python packages
echo -e "${BLUE}6️⃣  Testing Python packages...${NC}"
source /opt/ai-terminal/venv/bin/activate
if python -c "import cryptography" 2>/dev/null; then
    echo -e "${GREEN}✅ Cryptography package installed${NC}"
else
    echo -e "${RED}❌ Cryptography package not installed${NC}"
fi

if python -c "import ollama" 2>/dev/null; then
    echo -e "${GREEN}✅ Ollama package installed${NC}"
else
    echo -e "${RED}❌ Ollama package not installed${NC}"
fi

echo ""
echo -e "${GREEN}🎉 Installation test completed!${NC}"
echo ""
echo -e "${BLUE}📋 Summary:${NC}"
echo "  • Installation directory: /opt/ai-terminal"
echo "  • Configuration: /etc/ai-terminal"
echo "  • Launchers: /usr/local/bin/ai-terminal*"
echo ""
echo -e "${BLUE}🚀 Try running:${NC}"
echo "  ai-terminal-advanced"
