# AI Terminal - Linux Installation

Professional Linux packages and installation for AI Terminal.

## 📦 Download Packages

### Debian/Ubuntu (.deb)
```bash
# Download and install
wget https://github.com/aiterminal/ai-terminal/releases/latest/download/ai-terminal_1.0.0.deb
sudo dpkg -i ai-terminal_1.0.0.deb
sudo apt --fix-broken install
```

### RHEL/CentOS/Fedora (.rpm)
```bash
# Download and install
wget https://github.com/aiterminal/ai-terminal/releases/latest/download/ai-terminal-1.0.0-1.noarch.rpm
sudo rpm -i ai-terminal-1.0.0-1.noarch.rpm
```

### Universal AppImage
```bash
# Download and run
wget https://github.com/aiterminal/ai-terminal/releases/latest/download/AI_Terminal-1.0.0-x86_64.AppImage
chmod +x AI_Terminal-1.0.0-x86_64.AppImage
./AI_Terminal-1.0.0-x86_64.AppImage
```

## 🚀 Manual Installation

If you prefer manual installation:
```bash
chmod +x install.sh
sudo ./install.sh
```

## 🎯 Usage

After installation, launch AI Terminal with:
```bash
ai-terminal-advanced
```

## 📋 What Gets Installed

### Files
- **ai_terminal.py** - Main application
- **run_advanced.py** - Advanced launcher
- **ai_backend_advanced.py** - AI backend (with cryptography fix)
- **security_core.py** - Security module
- **performance_core.py** - Performance module
- **knowledge_base.py** - Knowledge base
- **command_updater.py** - Command updater

### Directories
- **Installation**: `/opt/ai-terminal/`
- **Configuration**: `/etc/ai-terminal/`
- **Launchers**: `/usr/local/bin/`

### Python Environment
- **Virtual environment** with isolated dependencies
- **Cryptography** package (fixed import issue)
- **All required packages** automatically installed

## 🔧 System Requirements

- **Linux** (Ubuntu 18.04+, Debian 10+, Fedora 30+, RHEL 8+, CentOS 8+)
- **Python 3.8+** (automatically installed)
- **2GB RAM** minimum, 4GB recommended
- **500MB free space**
- **Internet connection** for AI providers

## 🗑️ Uninstall

### Package Installation
```bash
# Debian/Ubuntu
sudo apt remove ai-terminal

# RHEL/CentOS/Fedora
sudo rpm -e ai-terminal
```

### Manual Installation
```bash
chmod +x uninstall.sh
sudo ./uninstall.sh
```

## 🧪 Test Installation

To verify the installation:
```bash
chmod +x test_installation.sh
./test_installation.sh
```

## 🎯 Next Steps

1. **Set up AI provider** (Ollama recommended)
2. **Configure settings** if needed
3. **Start using AI Terminal!**

## 🔍 Troubleshooting

### Cryptography Issues
The installation automatically fixes cryptography import issues.

### Permission Issues
The script requires sudo privileges for system-wide installation.

## 🛠️ Build Packages

To build your own packages:
```bash
chmod +x build_package.sh
./build_package.sh
```

---

**AI Terminal Team** - Making terminal automation intelligent and secure! 🤖
