#!/usr/bin/env python3
"""
Installation script for cryptography package
Helps resolve common installation issues on Windows
"""

import subprocess
import sys
import os

def install_cryptography():
    """Install cryptography package with proper dependencies"""
    print("🔧 Installing cryptography package...")
    
    try:
        # First, try to upgrade pip
        print("📦 Upgrading pip...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        
        # Install wheel and setuptools (required for cryptography)
        print("🔧 Installing build dependencies...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "wheel", "setuptools"])
        
        # Install cryptography
        print("🔐 Installing cryptography...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "cryptography>=41.0.0"])
        
        # Test the installation
        print("🧪 Testing cryptography installation...")
        import cryptography
        from cryptography.fernet import Fernet
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        
        print("✅ Cryptography installed successfully!")
        print(f"📦 Version: {cryptography.__version__}")
        
        # Test basic functionality
        key = Fernet.generate_key()
        f = Fernet(key)
        test_data = b"test message"
        encrypted = f.encrypt(test_data)
        decrypted = f.decrypt(encrypted)
        
        if decrypted == test_data:
            print("✅ Encryption/decryption test passed!")
        else:
            print("❌ Encryption/decryption test failed!")
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Installation failed: {e}")
        print("\n🔧 Trying alternative installation methods...")
        
        try:
            # Try installing with --no-cache-dir
            print("🔄 Installing with --no-cache-dir...")
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", 
                "--no-cache-dir", "cryptography>=41.0.0"
            ])
            print("✅ Installation completed with --no-cache-dir")
        except subprocess.CalledProcessError as e2:
            print(f"❌ Alternative installation also failed: {e2}")
            print("\n💡 Manual installation required:")
            print("1. Open Command Prompt as Administrator")
            print("2. Run: pip install cryptography>=41.0.0")
            print("3. If that fails, try: pip install --upgrade pip wheel setuptools")
            print("4. Then: pip install cryptography>=41.0.0")
            
    except ImportError as e:
        print(f"❌ Import test failed: {e}")
        print("💡 The package may need to be reinstalled")

if __name__ == "__main__":
    install_cryptography()
