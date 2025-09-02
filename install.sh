#!/bin/bash
"""
AI Terminal - Linux Installation
System-wide installation like other Linux applications
"""

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}🤖 AI Terminal - Linux Installation${NC}"
echo "=========================================="

# Check if running as root
if [[ $EUID -ne 0 ]]; then
    echo -e "${RED}❌ This script must be run as root (use sudo)${NC}"
    echo "Run: sudo ./install.sh"
    exit 1
fi

echo -e "${GREEN}✅ Installing system-wide${NC}"

# Install system dependencies
echo -e "${BLUE}📦 Installing system dependencies...${NC}"

if command -v apt-get >/dev/null 2>&1; then
    # Debian/Ubuntu
    apt-get update
    apt-get install -y python3 python3-pip python3-venv python3-dev build-essential
elif command -v dnf >/dev/null 2>&1; then
    # Fedora/RHEL 8+
    dnf install -y python3 python3-pip python3-venv python3-devel gcc
elif command -v yum >/dev/null 2>&1; then
    # RHEL/CentOS 7
    yum install -y python3 python3-pip python3-venv python3-devel gcc
else
    echo -e "${RED}❌ Unsupported package manager${NC}"
    exit 1
fi

# Create directories
echo -e "${BLUE}📁 Creating directories...${NC}"
mkdir -p /opt/ai-terminal
mkdir -p /etc/ai-terminal
mkdir -p /usr/local/bin

# Create virtual environment
echo -e "${BLUE}🐍 Setting up Python environment...${NC}"
python3 -m venv /opt/ai-terminal/venv
source /opt/ai-terminal/venv/bin/activate

# Upgrade pip and install dependencies
pip install --upgrade pip setuptools wheel

# Install cryptography first (fixes the import issue)
echo -e "${BLUE}🔐 Installing cryptography...${NC}"
pip install cryptography>=41.0.0

# Install other requirements
echo -e "${BLUE}📦 Installing Python packages...${NC}"
pip install ollama chromadb rich prompt-toolkit pygments click requests python-dotenv psutil pyperclip

# Copy application files
echo -e "${BLUE}📋 Copying application files...${NC}"
cp ai_terminal.py run_advanced.py ai_backend_advanced.py /opt/ai-terminal/
cp security_core.py performance_core.py knowledge_base.py /opt/ai-terminal/
cp command_updater.py requirements.txt /opt/ai-terminal/

# Create launcher scripts
echo -e "${BLUE}🚀 Creating launchers...${NC}"

cat > /usr/local/bin/ai-terminal << 'EOF'
#!/bin/bash
source /opt/ai-terminal/venv/bin/activate
cd /opt/ai-terminal
python3 ai_terminal.py "$@"
EOF

cat > /usr/local/bin/ai-terminal-advanced << 'EOF'
#!/bin/bash
source /opt/ai-terminal/venv/bin/activate
cd /opt/ai-terminal
python3 run_advanced.py "$@"
EOF

chmod +x /usr/local/bin/ai-terminal
chmod +x /usr/local/bin/ai-terminal-advanced

# Create configuration
echo -e "${BLUE}⚙️  Creating configuration...${NC}"
cat > /etc/ai-terminal/ai_config.json << 'EOF'
{
  "provider": "ollama",
  "security_level": "maximum",
  "encryption_enabled": true,
  "rate_limiting": true,
  "anti_tampering": true,
  "providers": {
    "ollama": {
      "enabled": true,
      "base_url": "http://localhost:11434",
      "models": ["llama3", "codellama", "mistral"],
      "timeout": 30,
      "max_tokens": 2048
    },
    "openai": {
      "enabled": false,
      "api_key": "",
      "base_url": "https://api.openai.com/v1",
      "models": ["gpt-4", "gpt-3.5-turbo"],
      "timeout": 60,
      "max_tokens": 4096
    },
    "anthropic": {
      "enabled": false,
      "api_key": "",
      "base_url": "https://api.anthropic.com",
      "models": ["claude-3-opus", "claude-3-sonnet"],
      "timeout": 60,
      "max_tokens": 4096
    }
  }
}
EOF

# Test installation
echo -e "${BLUE}🧪 Testing installation...${NC}"
if /usr/local/bin/ai-terminal-advanced --help >/dev/null 2>&1; then
    echo -e "${GREEN}✅ Installation test passed!${NC}"
else
    echo -e "${YELLOW}⚠️  Installation test failed, but installation completed${NC}"
fi

echo ""
echo -e "${GREEN}🎉 AI Terminal installed successfully!${NC}"
echo ""
echo -e "${BLUE}📋 Installation Summary:${NC}"
echo "  • Installation directory: /opt/ai-terminal"
echo "  • Configuration: /etc/ai-terminal"
echo "  • Launchers: /usr/local/bin/ai-terminal*"
echo ""
echo -e "${BLUE}🚀 Launch commands:${NC}"
echo "  • ai-terminal"
echo "  • ai-terminal-advanced"
echo ""
echo -e "${BLUE}🎯 Next steps:${NC}"
echo "  1. Set up AI provider (Ollama recommended)"
echo "  2. Start using AI Terminal!"
echo ""
echo -e "${GREEN}🚀 Enjoy your AI-powered terminal!${NC}"
