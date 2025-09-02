# 🤖 AI Terminal

A powerful AI-powered terminal that translates natural language into shell commands. Built for penetration testing, system administration, and development workflows.

## ✨ Features

- **Natural Language Interface**: Describe what you want to do in plain English
- **Multiple AI Backends**: Support for Ollama (offline), OpenAI, Anthropic, and Google Gemini
- **Specialized Modes**: Optimized prompts for pentesting, sysadmin, development, and general use
- **Knowledge Base**: Built-in command database with examples and documentation
- **Command Explanation**: Understand what any command does
- **Error Fixing**: AI-powered suggestions when commands fail
- **Rich UI**: Beautiful terminal interface with syntax highlighting
- **Offline Capable**: Works completely offline with Ollama

## 🚀 Quick Start

### Linux/Unix Users 🐧

**Optimized for:**
- Ubuntu, Debian, CentOS, RHEL
- Kali Linux, Parrot Security
- Arch Linux, Fedora
- macOS (Unix-based)

```bash
# Clone or download the project
cd ai-terminal

# Run the advanced setup script
python setup_advanced.py

# The setup will create a virtual environment automatically
```

### 2. Install AI Backend (Choose One)

#### Option A: Ollama (Recommended for Offline Use)
```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Pull a model (choose one)
ollama pull llama3        # Best general model
ollama pull codellama     # Better for coding
ollama pull mistral       # Faster, smaller model
```

#### Option B: OpenAI API
```bash
# Set your API key
export OPENAI_API_KEY="your-api-key-here"

# Or edit ai_config.json
{
  "provider": "openai",
  "openai": {
    "api_key": "your-api-key-here"
  }
}
```

### 3. Run the Terminal

```bash
python ai_terminal.py
```

## 🧹 Project Cleanup

To keep your project clean and remove temporary files:

```bash
# Run the cleanup script
python cleanup.py

# Or manually clean up
rm -rf __pycache__ .venv *.log *.tmp
```

## 📖 Usage Examples

### Basic Commands
```
🤖 AI-Terminal [general]> scan my network for open ports
👉 Suggested: nmap -sn 192.168.1.0/24
Run it? (y/n) y

🤖 AI-Terminal [general]> find large files in current directory
👉 Suggested: find . -type f -size +100M -exec ls -lh {} \;
Run it? (y/n) y
```

### Pentesting Mode
```
🤖 AI-Terminal [pentesting]> mode pentesting
✅ Switched to pentesting mode

🤖 AI-Terminal [pentesting]> brute force SSH login
👉 Suggested: hydra -l admin -P /usr/share/wordlists/rockyou.txt ssh://target.com
Run it? (y/n) y
```

### Command Explanation
```
🤖 AI-Terminal [general]> explain iptables -A INPUT -p tcp --dport 22 -j DROP
┌─ Explanation: iptables -A INPUT -p tcp --dport 22 -j DROP ─┐
│ This command adds a rule to the INPUT chain in iptables    │
│ that drops all incoming TCP traffic on port 22 (SSH).     │
│ -A INPUT: Append to INPUT chain                           │
│ -p tcp: Protocol is TCP                                   │
│ --dport 22: Destination port 22                           │
│ -j DROP: Jump to DROP action (block the packet)          │
└───────────────────────────────────────────────────────────┘
```

### Knowledge Base Search
```
🤖 AI-Terminal [general]> kb search network
┌─ Knowledge Base Search: network ─┐
│ nmap    │ Network mapper         │ pentesting │
│ hydra   │ Parallelized login     │ pentesting │
│ ping    │ Test network reach     │ general    │
└──────────────────────────────────┘
```

## 🎯 Terminal Modes

### Pentesting Mode
Optimized for security testing tools:
- `nmap`, `masscan` for network scanning
- `hydra`, `john` for password attacks
- `sqlmap` for SQL injection
- `nikto` for web vulnerability scanning
- `metasploit` for exploitation

### Sysadmin Mode
Focused on system administration:
- `systemctl` for service management
- `iptables`, `ufw` for firewall
- `docker`, `podman` for containers
- `rsync`, `tar` for backups
- `cron`, `at` for scheduling

### Development Mode
Tailored for development workflows:
- `git` for version control
- `python`, `node`, `npm` for development
- `make`, `cmake` for building
- `gcc`, `g++` for compilation
- Testing frameworks and linters

### General Mode
Standard Linux commands:
- File operations: `ls`, `find`, `grep`, `awk`, `sed`
- Process management: `ps`, `top`, `kill`
- Network: `ping`, `curl`, `wget`, `ssh`
- Text processing: `cat`, `less`, `head`, `tail`

## 🔧 Configuration

### AI Provider Configuration

Edit `ai_config.json` to configure your preferred AI provider:

```json
{
  "provider": "ollama",
  "ollama": {
    "model": "llama3",
    "base_url": "http://localhost:11434"
  },
  "openai": {
    "api_key": "your-openai-key",
    "model": "gpt-3.5-turbo"
  },
  "anthropic": {
    "api_key": "your-anthropic-key",
    "model": "claude-3-sonnet-20240229"
  },
  "gemini": {
    "api_key": "your-gemini-key",
    "model": "gemini-pro"
  }
}
```

### Terminal Configuration

Edit `ai_terminal_config.json` to set default mode:

```json
{
  "mode": "general"
}
```

## 🛠️ Built-in Commands

### Core Commands
- **Natural language input** - Describe what you want to do
- `explain <command>` - Explain what a command does
- `mode <pentesting|sysadmin|development|general>` - Switch modes

### Knowledge Base Commands
- `kb search <query>` - Search command database
- `kb list [category]` - List commands by category
- `kb info <command>` - Get detailed command info

### AI Provider Commands
- `ai status` - Show AI provider status
- `ai provider <name>` - Switch AI provider
- `ai test` - Test AI connection

### System Commands
- `history` - Show command history
- `help` - Show help information
- `exit` or `quit` - Exit terminal

## 🔒 Security Features

- **Command Safety**: Blocks dangerous commands like `rm -rf /`
- **Timeout Protection**: Commands timeout after 30 seconds
- **Offline Capable**: No data leaves your machine with Ollama
- **Local Knowledge Base**: Command documentation stored locally

## 📁 Project Structure

```
ai-terminal/
├── ai_terminal.py          # Main terminal application
├── ai_backend.py           # AI provider integrations
├── knowledge_base.py       # Command database and search
├── requirements.txt        # Python dependencies
├── setup.py               # Setup script
├── ai_config.json         # AI provider configuration
├── ai_terminal_config.json # Terminal configuration
└── ai_terminal_kb/        # Knowledge base storage
    ├── commands.json      # Command database
    └── chroma_db/         # Vector database
```

## 🚀 Advanced Usage

### Custom Knowledge Base

Add your own commands to the knowledge base:

```python
from knowledge_base import KnowledgeBase, CommandDoc

kb = KnowledgeBase()
custom_cmd = CommandDoc(
    command="my_tool",
    description="My custom tool for X",
    usage="my_tool [options] target",
    examples=["my_tool -v target.com", "my_tool --help"],
    category="custom",
    tags=["custom", "tool"]
)
kb.add_command_doc(custom_cmd)
```

### Batch Command Processing

Process multiple commands from a file:

```bash
# Create commands.txt
echo "scan network for open ports" > commands.txt
echo "show running processes" >> commands.txt

# Process with AI Terminal
python ai_terminal.py < commands.txt
```

### Integration with Scripts

Use AI Terminal in your scripts:

```python
from ai_terminal import AITerminal

terminal = AITerminal()
terminal.mode = TerminalMode.PENTESTING
command = terminal._query_ai("scan target.com for vulnerabilities")
print(f"Suggested command: {command}")
```

## 🐛 Troubleshooting

### Common Issues

1. **"AI backend not available"**
   - Check if Ollama is running: `ollama list`
   - Install a model: `ollama pull llama3`
   - Check API keys for cloud providers

2. **"Rich not available"**
   - Install rich: `pip install rich`
   - Terminal will fall back to basic interface

3. **"ChromaDB initialization failed"**
   - Install chromadb: `pip install chromadb`
   - Knowledge base will work without vector search

4. **Commands not found**
   - Check if tools are installed
   - Use `kb search <tool>` to find alternatives

### Performance Tips

- Use smaller models (mistral) for faster responses
- Enable command caching in knowledge base
- Use offline mode (Ollama) for better privacy
- Limit command history size

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add your improvements
4. Test thoroughly
5. Submit a pull request

### Adding New Commands

1. Edit `knowledge_base.py`
2. Add command to `_populate_builtin_commands()`
3. Include examples and proper categorization
4. Test with `kb info <command>`

## 📄 License

MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai/) for local AI models
- [Rich](https://rich.readthedocs.io/) for beautiful terminal UI
- [ChromaDB](https://www.trychroma.com/) for vector search
- The open-source community for inspiration

---

**Happy Hacking! 🚀**

*Remember: With great power comes great responsibility. Use this tool ethically and responsibly.*
