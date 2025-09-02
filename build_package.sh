#!/bin/bash
# AI Terminal - Package Builder
# Creates distributable Linux packages

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# Configuration
PACKAGE_NAME="ai-terminal"
VERSION="1.0.0"
ARCH="all"
MAINTAINER="AI Terminal Team <support@aiterminal.com>"

echo -e "${BLUE}🤖 AI Terminal - Package Builder${NC}"
echo "====================================="

# Create build directory
BUILD_DIR="build"
if [ -d "$BUILD_DIR" ]; then
    rm -rf "$BUILD_DIR"
fi
mkdir -p "$BUILD_DIR"

print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Create source tarball
echo -e "${BLUE}📦 Creating source tarball...${NC}"
TARBALL_NAME="${PACKAGE_NAME}-${VERSION}.tar.gz"
tar -czf "$BUILD_DIR/$TARBALL_NAME" \
    --exclude='.git' \
    --exclude='.venv' \
    --exclude='__pycache__' \
    --exclude='*.pyc' \
    --exclude='build' \
    --exclude='*.deb' \
    --exclude='*.rpm' \
    --exclude='*.tar.gz' \
    .

print_status "Created source tarball: $TARBALL_NAME"

# Build Debian package
build_debian() {
    echo -e "${BLUE}📦 Building Debian package...${NC}"
    
    if ! command -v dpkg-deb >/dev/null 2>&1; then
        print_error "dpkg-deb not found. Install dpkg-dev package."
        return 1
    fi
    
    # Create Debian package structure
    DEBIAN_DIR="$BUILD_DIR/debian"
    PACKAGE_DIR="$DEBIAN_DIR/${PACKAGE_NAME}_${VERSION}"
    
    mkdir -p "$PACKAGE_DIR/DEBIAN"
    mkdir -p "$PACKAGE_DIR/opt/ai-terminal"
    mkdir -p "$PACKAGE_DIR/etc/ai-terminal"
    mkdir -p "$PACKAGE_DIR/usr/local/bin"
    mkdir -p "$PACKAGE_DIR/usr/share/applications"
    mkdir -p "$PACKAGE_DIR/usr/share/icons/hicolor/256x256/apps"
    mkdir -p "$PACKAGE_DIR/usr/share/doc/ai-terminal"
    
    # Copy application files
    cp run_advanced.py ai_backend_advanced.py "$PACKAGE_DIR/opt/ai-terminal/"
    cp security_core.py performance_core.py knowledge_base.py "$PACKAGE_DIR/opt/ai-terminal/"
    cp command_updater.py requirements.txt "$PACKAGE_DIR/opt/ai-terminal/"
    
    # Create desktop file
    cat > "$PACKAGE_DIR/usr/share/applications/ai-terminal.desktop" << 'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=AI Terminal
Name[en]=AI Terminal
Comment=Advanced AI-powered terminal with natural language command translation
Comment[en]=Advanced AI-powered terminal with natural language command translation
GenericName=Terminal
GenericName[en]=Terminal
Keywords=terminal;ai;artificial intelligence;command line;linux;automation;
Keywords[en]=terminal;ai;artificial intelligence;command line;linux;automation;
Exec=ai-terminal-advanced
Icon=ai-terminal
Terminal=true
StartupNotify=true
Categories=System;TerminalEmulator;Development;
MimeType=text/plain;
StartupWMClass=ai-terminal
EOF
    
    # Create launcher scripts
    cat > "$PACKAGE_DIR/usr/local/bin/ai-terminal" << 'EOF'
#!/bin/bash
source /opt/ai-terminal/venv/bin/activate
cd /opt/ai-terminal
python3 ai_terminal.py "$@"
EOF

    cat > "$PACKAGE_DIR/usr/local/bin/ai-terminal-advanced" << 'EOF'
#!/bin/bash
source /opt/ai-terminal/venv/bin/activate
cd /opt/ai-terminal
python3 run_advanced.py "$@"
EOF
    
    # Create Debian control file
    cat > "$PACKAGE_DIR/DEBIAN/control" << EOF
Package: $PACKAGE_NAME
Version: $VERSION
Section: utils
Priority: optional
Architecture: $ARCH
Depends: python3 (>= 3.8), python3-pip, python3-venv, python3-dev, build-essential, libffi-dev, libssl-dev, libjpeg-dev, zlib1g-dev
Recommends: ollama
Maintainer: $MAINTAINER
Description: Advanced AI-powered terminal with natural language command translation
 AI Terminal is an intelligent command-line interface that translates
 natural language into shell commands. It features advanced security,
 performance monitoring, and AI-powered command suggestions.
 .
 Features:
  * Natural language to command translation
  * Advanced security and anti-reverse engineering
  * Performance monitoring and optimization
  * Multiple AI provider support (Ollama, OpenAI, Anthropic)
  * Command history and explanations
  * System administration and pentesting modes
  * Desktop integration with Pi (π) icon
  * Virtual environment isolation
 .
 This package provides a complete AI Terminal installation with
 desktop integration and system-wide availability.
EOF
    
    # Create postinst script
    cat > "$PACKAGE_DIR/DEBIAN/postinst" << 'EOF'
#!/bin/bash
set -e

# Create virtual environment
if [ ! -d "/opt/ai-terminal/venv" ]; then
    python3 -m venv /opt/ai-terminal/venv
fi

# Activate virtual environment and install dependencies
source /opt/ai-terminal/venv/bin/activate
pip install --upgrade pip setuptools wheel

# Install cryptography first
pip install cryptography>=41.0.0

# Install requirements
if [ -f /opt/ai-terminal/requirements.txt ]; then
    pip install -r /opt/ai-terminal/requirements.txt
else
    pip install ollama chromadb rich prompt-toolkit pygments click requests python-dotenv psutil pyperclip
fi

# Update desktop database
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database /usr/share/applications
fi

# Set permissions
chmod 755 /opt/ai-terminal/*.py
chmod 755 /usr/local/bin/ai-terminal
chmod 755 /usr/local/bin/ai-terminal-advanced

echo "AI Terminal installed successfully!"
echo "Launch with: ai-terminal-advanced"
echo "Or find it in your application menu"
EOF
    
    chmod 755 "$PACKAGE_DIR/DEBIAN/postinst"
    
    # Set permissions
    chmod 755 "$PACKAGE_DIR/opt/ai-terminal"/*.py
    chmod 644 "$PACKAGE_DIR/opt/ai-terminal"/requirements.txt
    chmod 755 "$PACKAGE_DIR/usr/local/bin/ai-terminal"
    chmod 755 "$PACKAGE_DIR/usr/local/bin/ai-terminal-advanced"
    chmod 644 "$PACKAGE_DIR/usr/share/applications/ai-terminal.desktop"
    
    # Build Debian package
    cd "$DEBIAN_DIR"
    dpkg-deb --build "${PACKAGE_NAME}_${VERSION}"
    cd ../..
    
    # Move package to build directory
    mv "$DEBIAN_DIR/${PACKAGE_NAME}_${VERSION}.deb" "$BUILD_DIR/"
    
    print_status "Created Debian package: ${PACKAGE_NAME}_${VERSION}.deb"
}

# Build RPM package
build_rpm() {
    echo -e "${BLUE}📦 Building RPM package...${NC}"
    
    if ! command -v rpmbuild >/dev/null 2>&1; then
        print_error "rpmbuild not found. Install rpm-build package."
        return 1
    fi
    
    # Create RPM build directory
    RPM_BUILD_DIR="$BUILD_DIR/rpmbuild"
    mkdir -p "$RPM_BUILD_DIR"/{BUILD,RPMS,SOURCES,SPECS}
    
    # Copy source tarball
    cp "$BUILD_DIR/$TARBALL_NAME" "$RPM_BUILD_DIR/SOURCES/"
    
    # Create spec file
    cat > "$RPM_BUILD_DIR/SPECS/ai-terminal.spec" << EOF
Name:           $PACKAGE_NAME
Version:        $VERSION
Release:         1%{?dist}
Summary:        Advanced AI-powered terminal with natural language command translation

License:        MIT
URL:            https://github.com/aiterminal/ai-terminal
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

Requires:       python3 >= 3.8
Requires:       python3-pip
Requires:       python3-venv
Requires:       python3-devel
Requires:       gcc
Requires:       libffi-devel
Requires:       openssl-devel
Recommends:     ollama

%description
AI Terminal is an intelligent command-line interface that translates
natural language into shell commands. It features advanced security,
performance monitoring, and AI-powered command suggestions.

Features:
 * Natural language to command translation
 * Advanced security and anti-reverse engineering
 * Performance monitoring and optimization
 * Multiple AI provider support (Ollama, OpenAI, Anthropic)
 * Command history and explanations
 * System administration and pentesting modes
 * Desktop integration with Pi (π) icon

This package provides a complete AI Terminal installation with
desktop integration and system-wide availability.

%prep
%setup -q

%build
# Nothing to build for Python application

%install
# Create directory structure
mkdir -p %{buildroot}/opt/ai-terminal
mkdir -p %{buildroot}/etc/ai-terminal
mkdir -p %{buildroot}/usr/local/bin
mkdir -p %{buildroot}/usr/share/applications
mkdir -p %{buildroot}/usr/share/doc/ai-terminal

# Copy application files
cp run_advanced.py ai_backend_advanced.py %{buildroot}/opt/ai-terminal/
cp security_core.py performance_core.py knowledge_base.py %{buildroot}/opt/ai-terminal/
cp command_updater.py requirements.txt %{buildroot}/opt/ai-terminal/

# Create desktop file
cat > %{buildroot}/usr/share/applications/ai-terminal.desktop << 'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=AI Terminal
Name[en]=AI Terminal
Comment=Advanced AI-powered terminal with natural language command translation
Comment[en]=Advanced AI-powered terminal with natural language command translation
GenericName=Terminal
GenericName[en]=Terminal
Keywords=terminal;ai;artificial intelligence;command line;linux;automation;
Keywords[en]=terminal;ai;artificial intelligence;command line;linux;automation;
Exec=ai-terminal-advanced
Icon=ai-terminal
Terminal=true
StartupNotify=true
Categories=System;TerminalEmulator;Development;
MimeType=text/plain;
StartupWMClass=ai-terminal
EOF

# Create launcher scripts
cat > %{buildroot}/usr/local/bin/ai-terminal << 'EOF'
#!/bin/bash
source /opt/ai-terminal/venv/bin/activate
cd /opt/ai-terminal
python3 ai_terminal.py "\$@"
EOF

cat > %{buildroot}/usr/local/bin/ai-terminal-advanced << 'EOF'
#!/bin/bash
source /opt/ai-terminal/venv/bin/activate
cd /opt/ai-terminal
python3 run_advanced.py "\$@"
EOF

# Set permissions
chmod 755 %{buildroot}/opt/ai-terminal/*.py
chmod 644 %{buildroot}/opt/ai-terminal/requirements.txt
chmod 755 %{buildroot}/usr/local/bin/ai-terminal
chmod 755 %{buildroot}/usr/local/bin/ai-terminal-advanced
chmod 644 %{buildroot}/usr/share/applications/ai-terminal.desktop

%files
%license LICENSE
%doc README.md README_LINUX.md
/opt/ai-terminal/*
/usr/local/bin/ai-terminal
/usr/local/bin/ai-terminal-advanced
/usr/share/applications/ai-terminal.desktop

%post
# Create virtual environment
python3 -m venv /opt/ai-terminal/venv

# Activate virtual environment and install dependencies
source /opt/ai-terminal/venv/bin/activate
pip install --upgrade pip setuptools wheel

# Install cryptography first
pip install cryptography>=41.0.0

# Install other requirements
if [ -f /opt/ai-terminal/requirements.txt ]; then
    pip install -r /opt/ai-terminal/requirements.txt
else
    pip install ollama chromadb rich prompt-toolkit pygments click requests python-dotenv psutil pyperclip
fi

# Update desktop database
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database /usr/share/applications
fi

echo "AI Terminal installed successfully!"
echo "Launch with: ai-terminal-advanced"
echo "Or find it in your application menu"

%preun
# Nothing to do before uninstall

%postun
# Clean up desktop database
if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database /usr/share/applications
fi

# Remove virtual environment
if [ -d /opt/ai-terminal/venv ]; then
    rm -rf /opt/ai-terminal/venv
fi

%changelog
* $(date '+%a %b %d %Y') AI Terminal Team <support@aiterminal.com> - $VERSION-1
- Initial release
- Advanced AI-powered terminal
- Natural language command translation
- Security and performance features
- Desktop integration with Pi icon
- Virtual environment isolation
EOF
    
    # Build RPM
    rpmbuild --define "_topdir $(pwd)/$RPM_BUILD_DIR" -bb "$RPM_BUILD_DIR/SPECS/ai-terminal.spec"
    
    # Find and copy RPM file
    RPM_FILE=$(find "$RPM_BUILD_DIR/RPMS" -name "*.rpm" | head -1)
    if [ -n "$RPM_FILE" ]; then
        cp "$RPM_FILE" "$BUILD_DIR/"
        print_status "Created RPM package: $(basename "$RPM_FILE")"
    else
        print_error "RPM build failed"
        return 1
    fi
}

# Create AppImage
create_appimage() {
    echo -e "${BLUE}📦 Creating AppImage...${NC}"
    
    if ! command -v appimagetool >/dev/null 2>&1; then
        print_warning "appimagetool not found. Skipping AppImage creation."
        print_warning "Install AppImage tools to create AppImage packages."
        return 1
    fi
    
    # Create AppDir structure
    APPDIR="$BUILD_DIR/AppDir"
    mkdir -p "$APPDIR/usr/bin"
    mkdir -p "$APPDIR/usr/share/applications"
    mkdir -p "$APPDIR/usr/share/icons/hicolor/256x256/apps"
    mkdir -p "$APPDIR/opt/ai-terminal"
    
    # Copy files
    cp run_advanced.py ai_backend_advanced.py "$APPDIR/opt/ai-terminal/"
    cp security_core.py performance_core.py knowledge_base.py "$APPDIR/opt/ai-terminal/"
    cp command_updater.py requirements.txt "$APPDIR/opt/ai-terminal/"
    
    # Create launcher
    cat > "$APPDIR/usr/bin/ai-terminal-advanced" << 'EOF'
#!/bin/bash
cd /opt/ai-terminal
python3 run_advanced.py "$@"
EOF
    
    chmod +x "$APPDIR/usr/bin/ai-terminal-advanced"
    
    # Create desktop file
    cat > "$APPDIR/usr/share/applications/ai-terminal.desktop" << 'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=AI Terminal
Name[en]=AI Terminal
Comment=Advanced AI-powered terminal with natural language command translation
Comment[en]=Advanced AI-powered terminal with natural language command translation
GenericName=Terminal
GenericName[en]=Terminal
Keywords=terminal;ai;artificial intelligence;command line;linux;automation;
Keywords[en]=terminal;ai;artificial intelligence;command line;linux;automation;
Exec=ai-terminal-advanced
Icon=ai-terminal
Terminal=true
StartupNotify=true
Categories=System;TerminalEmulator;Development;
MimeType=text/plain;
StartupWMClass=ai-terminal
EOF
    
    # Create AppRun
    cat > "$APPDIR/AppRun" << 'EOF'
#!/bin/bash
HERE="$(dirname "$(readlink -f "${0}")")"
export PATH="${HERE}"/usr/bin/:"${PATH}"
export LD_LIBRARY_PATH="${HERE}"/usr/lib/:"${LD_LIBRARY_PATH}"
exec "${HERE}"/usr/bin/ai-terminal-advanced "$@"
EOF
    
    chmod +x "$APPDIR/AppRun"
    
    # Create AppImage
    appimagetool "$APPDIR" "$BUILD_DIR/AI_Terminal-${VERSION}-x86_64.AppImage"
    
    print_status "Created AppImage: AI_Terminal-${VERSION}-x86_64.AppImage"
}

# Create installation script
create_installer() {
    echo -e "${BLUE}📦 Creating installer script...${NC}"
    
    cat > "$BUILD_DIR/install_ai_terminal.sh" << 'EOF'
#!/bin/bash
"""
AI Terminal - Universal Linux Installer
Installs AI Terminal on any Linux distribution
"""

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}🤖 AI Terminal - Universal Linux Installer${NC}"
echo "================================================"

# Check if running as root
if [[ $EUID -ne 0 ]]; then
    echo -e "${RED}❌ This script must be run as root (use sudo)${NC}"
    echo "Run: sudo ./install_ai_terminal.sh"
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
cp run_advanced.py ai_backend_advanced.py /opt/ai-terminal/
cp security_core.py performance_core.py knowledge_base.py /opt/ai-terminal/
cp command_updater.py requirements.txt /opt/ai-terminal/

# Create launcher scripts
echo -e "${BLUE}🚀 Creating launchers...${NC}"

cat > /usr/local/bin/ai-terminal << 'EOF'
#!/bin/bash
source /opt/ai-terminal/venv/bin/activate
cd /opt/ai-terminal
python3 run_advanced.py "$@"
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
EOF
    
    chmod +x "$BUILD_DIR/install_ai_terminal.sh"
    print_status "Created installer script: install_ai_terminal.sh"
}

# Create README for packages
create_readme() {
    echo -e "${BLUE}📖 Creating package README...${NC}"
    
    cat > "$BUILD_DIR/README_PACKAGES.md" << 'EOF'
# AI Terminal - Linux Packages

This directory contains distributable Linux packages for AI Terminal.

## 📦 Available Packages

### Debian/Ubuntu (.deb)
- **ai-terminal_1.0.0.deb** - Debian package for Ubuntu/Debian systems
- **Installation**: `sudo dpkg -i ai-terminal_1.0.0.deb`
- **Dependencies**: Automatically handled via package manager

### RHEL/CentOS/Fedora (.rpm)
- **ai-terminal-1.0.0-1.noarch.rpm** - RPM package for RHEL/CentOS/Fedora
- **Installation**: `sudo rpm -i ai-terminal-1.0.0-1.noarch.rpm`
- **Dependencies**: Automatically handled via package manager

### Universal AppImage
- **AI_Terminal-1.0.0-x86_64.AppImage** - Universal Linux application
- **Installation**: `chmod +x AI_Terminal-1.0.0-x86_64.AppImage && ./AI_Terminal-1.0.0-x86_64.AppImage`
- **Dependencies**: Self-contained, no system dependencies

### Source Tarball
- **ai-terminal-1.0.0.tar.gz** - Source code and manual installation
- **Installation**: Extract and run `sudo ./install_ai_terminal.sh`

## 🚀 Quick Installation

### Debian/Ubuntu
```bash
sudo dpkg -i ai-terminal_1.0.0.deb
sudo apt --fix-broken install
```

### RHEL/CentOS/Fedora
```bash
sudo rpm -i ai-terminal-1.0.0-1.noarch.rpm
```

### Universal AppImage
```bash
chmod +x AI_Terminal-1.0.0-x86_64.AppImage
./AI_Terminal-1.0.0-x86_64.AppImage
```

### Manual Installation
```bash
tar -xzf ai-terminal-1.0.0.tar.gz
cd ai-terminal-1.0.0
sudo ./install_ai_terminal.sh
```

## 🎯 Usage

After installation, launch AI Terminal with:
```bash
ai-terminal-advanced
```

## 📋 Package Contents

### System Integration
- **Desktop integration** with application menu
- **Command-line launchers** in system PATH
- **Configuration management** in standard locations
- **Virtual environment** for clean dependency isolation

### Features
- **Natural language to command translation**
- **Advanced security and anti-reverse engineering**
- **Performance monitoring and optimization**
- **Multiple AI provider support** (Ollama, OpenAI, Anthropic)
- **Command history and explanations**
- **System administration and pentesting modes**

## 🔧 System Requirements

- **Linux** (Ubuntu 18.04+, Debian 10+, Fedora 30+, RHEL 8+, CentOS 8+)
- **Python 3.8+** (automatically installed)
- **2GB RAM** minimum, 4GB recommended
- **500MB free space**
- **Internet connection** for AI providers

## 🗑️ Uninstall

### Debian/Ubuntu
```bash
sudo apt remove ai-terminal
```

### RHEL/CentOS/Fedora
```bash
sudo rpm -e ai-terminal
```

### Manual
```bash
sudo rm -rf /opt/ai-terminal /etc/ai-terminal
sudo rm -f /usr/local/bin/ai-terminal*
```

## 🎯 Next Steps

1. **Set up AI provider** (Ollama recommended)
2. **Configure settings** if needed
3. **Start using AI Terminal!**

## 🤝 Support

- **Issues**: https://github.com/aiterminal/ai-terminal/issues
- **Documentation**: https://github.com/aiterminal/ai-terminal/wiki
- **Discussions**: https://github.com/aiterminal/ai-terminal/discussions

---

**AI Terminal Team** - Making terminal automation intelligent and secure! 🤖
EOF
    
    print_status "Created package README: README_PACKAGES.md"
}

# Main build function
main() {
    echo -e "${BLUE}🚀 Starting package build...${NC}"
    
    # Build Debian package
    build_debian
    
    # Build RPM package
    build_rpm
    
    # Create AppImage
    create_appimage
    
    # Create installer script
    create_installer
    
    # Create README
    create_readme
    
    # Summary
    echo ""
    echo -e "${BLUE}📦 Build Summary${NC}"
    echo "=================="
    
    if [ -f "$BUILD_DIR/${PACKAGE_NAME}_${VERSION}.deb" ]; then
        echo -e "${GREEN}✅ Debian package: ${PACKAGE_NAME}_${VERSION}.deb${NC}"
    fi
    
    if [ -f "$BUILD_DIR"/*.rpm ]; then
        RPM_FILE=$(ls "$BUILD_DIR"/*.rpm 2>/dev/null | head -1)
        if [ -n "$RPM_FILE" ]; then
            echo -e "${GREEN}✅ RPM package: $(basename "$RPM_FILE")${NC}"
        fi
    fi
    
    if [ -f "$BUILD_DIR"/*.AppImage ]; then
        APPIMAGE_FILE=$(ls "$BUILD_DIR"/*.AppImage 2>/dev/null | head -1)
        if [ -n "$APPIMAGE_FILE" ]; then
            echo -e "${GREEN}✅ AppImage: $(basename "$APPIMAGE_FILE")${NC}"
        fi
    fi
    
    echo -e "${GREEN}✅ Source tarball: $TARBALL_NAME${NC}"
    echo -e "${GREEN}✅ Installer script: install_ai_terminal.sh${NC}"
    echo -e "${GREEN}✅ Package documentation: README_PACKAGES.md${NC}"
    
    echo ""
    echo -e "${BLUE}🎯 Distribution Ready${NC}"
    echo "====================="
    echo "1. Upload packages to GitHub releases"
    echo "2. Submit to package repositories"
    echo "3. Distribute to users worldwide"
    echo ""
    echo -e "${GREEN}🚀 AI Terminal packages created successfully!${NC}"
}

# Run main function
main "$@"
