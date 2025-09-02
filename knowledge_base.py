#!/usr/bin/env python3
"""
Knowledge Base for AI Terminal
Stores and retrieves command documentation, man pages, and tool information
"""

import os
import json
import subprocess
from pathlib import Path
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict
import hashlib

try:
    import chromadb
    from chromadb.config import Settings
    CHROMADB_AVAILABLE = True
except ImportError:
    CHROMADB_AVAILABLE = False

@dataclass
class CommandDoc:
    command: str
    description: str
    usage: str
    examples: List[str]
    category: str
    tags: List[str]
    man_page: Optional[str] = None

class KnowledgeBase:
    def __init__(self, db_path: str = "ai_terminal_kb"):
        self.db_path = Path(db_path)
        self.db_path.mkdir(exist_ok=True)
        
        self.chroma_client = None
        self.collection = None
        
        if CHROMADB_AVAILABLE:
            self._init_chromadb()
        
        self.commands_db = self._load_commands_db()
        self._populate_builtin_commands()

    def _init_chromadb(self):
        """Initialize ChromaDB for vector storage"""
        try:
            self.chroma_client = chromadb.PersistentClient(
                path=str(self.db_path / "chroma_db"),
                settings=Settings(anonymized_telemetry=False)
            )
            self.collection = self.chroma_client.get_or_create_collection(
                name="command_docs",
                metadata={"description": "Command documentation and examples"}
            )
        except Exception as e:
            print(f"Warning: ChromaDB initialization failed: {e}")

    def _load_commands_db(self) -> Dict[str, CommandDoc]:
        """Load commands database from JSON file"""
        db_file = self.db_path / "commands.json"
        if db_file.exists():
            try:
                with open(db_file, 'r') as f:
                    data = json.load(f)
                    return {k: CommandDoc(**v) for k, v in data.items()}
            except Exception as e:
                print(f"Error loading commands database: {e}")
        
        return {}

    def _save_commands_db(self):
        """Save commands database to JSON file"""
        db_file = self.db_path / "commands.json"
        try:
            data = {k: asdict(v) for k, v in self.commands_db.items()}
            with open(db_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Error saving commands database: {e}")

    def _populate_builtin_commands(self):
        """Populate with built-in command documentation"""
        # Linux system commands
        linux_commands = [
            CommandDoc(
                command="systemctl",
                description="Control systemd system and service manager",
                usage="systemctl [command] [unit]",
                examples=[
                    "systemctl start nginx",
                    "systemctl stop apache2",
                    "systemctl enable docker",
                    "systemctl status ssh"
                ],
                category="system",
                tags=["system", "service", "systemd", "linux"]
            ),
            CommandDoc(
                command="journalctl",
                description="Query the systemd journal",
                usage="journalctl [options]",
                examples=[
                    "journalctl -f",
                    "journalctl -u nginx",
                    "journalctl --since today",
                    "journalctl -p err"
                ],
                category="system",
                tags=["system", "logs", "journal", "linux"]
            ),
            CommandDoc(
                command="iptables",
                description="Linux firewall administration",
                usage="iptables [command] [chain] [options]",
                examples=[
                    "iptables -L",
                    "iptables -A INPUT -p tcp --dport 80 -j ACCEPT",
                    "iptables -D INPUT 1",
                    "iptables -F"
                ],
                category="security",
                tags=["firewall", "security", "network", "linux"]
            ),
            CommandDoc(
                command="ufw",
                description="Uncomplicated firewall",
                usage="ufw [command] [options]",
                examples=[
                    "ufw enable",
                    "ufw disable",
                    "ufw allow 22",
                    "ufw deny 80"
                ],
                category="security",
                tags=["firewall", "security", "ubuntu", "linux"]
            ),
            CommandDoc(
                command="docker",
                description="Container platform",
                usage="docker [command] [options]",
                examples=[
                    "docker ps",
                    "docker run nginx",
                    "docker build -t myapp .",
                    "docker-compose up"
                ],
                category="container",
                tags=["container", "docker", "devops", "linux"]
            ),
            CommandDoc(
                command="kubectl",
                description="Kubernetes command line tool",
                usage="kubectl [command] [type] [name] [flags]",
                examples=[
                    "kubectl get pods",
                    "kubectl apply -f deployment.yaml",
                    "kubectl logs pod-name",
                    "kubectl exec -it pod-name -- /bin/bash"
                ],
                category="container",
                tags=["kubernetes", "container", "orchestration", "linux"]
            ),
            CommandDoc(
                command="ansible",
                description="IT automation platform",
                usage="ansible [host-pattern] [options]",
                examples=[
                    "ansible all -m ping",
                    "ansible-playbook playbook.yml",
                    "ansible-inventory --list",
                    "ansible-doc module_name"
                ],
                category="automation",
                tags=["automation", "devops", "configuration", "linux"]
            ),
            CommandDoc(
                command="terraform",
                description="Infrastructure as code tool",
                usage="terraform [command] [options]",
                examples=[
                    "terraform init",
                    "terraform plan",
                    "terraform apply",
                    "terraform destroy"
                ],
                category="automation",
                tags=["iac", "infrastructure", "devops", "linux"]
            ),
            CommandDoc(
                command="ssh",
                description="Secure shell client",
                usage="ssh [options] [user@]hostname [command]",
                examples=[
                    "ssh user@server.com",
                    "ssh -p 2222 user@server.com",
                    "ssh -i key.pem user@server.com",
                    "ssh user@server.com 'ls -la'"
                ],
                category="network",
                tags=["ssh", "remote", "network", "linux"]
            ),
            CommandDoc(
                command="rsync",
                description="Fast file transfer utility",
                usage="rsync [options] source destination",
                examples=[
                    "rsync -av /source/ /dest/",
                    "rsync -avz -e ssh /local/ user@server:/remote/",
                    "rsync --delete /source/ /dest/",
                    "rsync -av --exclude='*.tmp' /source/ /dest/"
                ],
                category="file",
                tags=["sync", "backup", "transfer", "linux"]
            )
        ]
        
        for cmd, doc in linux_commands:
            if cmd not in self.commands_db:
                self.commands_db[cmd] = doc
        
        self._save_commands_db()

    def add_command_doc(self, command_doc: CommandDoc):
        """Add or update command documentation"""
        self.commands_db[command_doc.command] = command_doc
        self._save_commands_db()
        
        # Add to vector database if available
        if self.collection:
            try:
                # Create document text for vectorization
                doc_text = f"{command_doc.description}\n\nUsage: {command_doc.usage}\n\nExamples:\n"
                for example in command_doc.examples:
                    doc_text += f"- {example}\n"
                doc_text += f"\nCategory: {command_doc.category}\nTags: {', '.join(command_doc.tags)}"
                
                # Generate unique ID
                doc_id = hashlib.md5(f"{command_doc.command}_{command_doc.description}".encode()).hexdigest()
                
                self.collection.add(
                    documents=[doc_text],
                    metadatas=[{
                        "command": command_doc.command,
                        "category": command_doc.category,
                        "tags": command_doc.tags
                    }],
                    ids=[doc_id]
                )
            except Exception as e:
                print(f"Error adding to vector database: {e}")

    def get_command_doc(self, command: str) -> Optional[CommandDoc]:
        """Get documentation for a specific command"""
        return self.commands_db.get(command)

    def search_commands(self, query: str, category: Optional[str] = None) -> List[CommandDoc]:
        """Search for commands by query"""
        results = []
        query_lower = query.lower()
        
        for cmd, doc in self.commands_db.items():
            if category and doc.category != category:
                continue
            
            # Simple text matching
            if (query_lower in cmd.lower() or 
                query_lower in doc.description.lower() or
                any(query_lower in tag.lower() for tag in doc.tags)):
                results.append(doc)
        
        return results

    def search_vector(self, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """Search using vector similarity if ChromaDB is available"""
        if not self.collection:
            return []
        
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            return [
                {
                    "command": metadata["command"],
                    "category": metadata["category"],
                    "tags": metadata["tags"],
                    "distance": distance,
                    "document": document
                }
                for metadata, distance, document in zip(
                    results["metadatas"][0],
                    results["distances"][0],
                    results["documents"][0]
                )
            ]
        except Exception as e:
            print(f"Error in vector search: {e}")
            return []

    def extract_man_page(self, command: str) -> Optional[str]:
        """Extract man page for a command"""
        try:
            result = subprocess.run(
                ["man", command],
                capture_output=True,
                text=True,
                timeout=10
            )
            if result.returncode == 0:
                return result.stdout
        except (subprocess.TimeoutExpired, FileNotFoundError, subprocess.CalledProcessError):
            pass
        return None

    def get_help_text(self, command: str) -> Optional[str]:
        """Get help text for a command"""
        try:
            result = subprocess.run(
                [command, "--help"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout
        except (subprocess.TimeoutExpired, FileNotFoundError, subprocess.CalledProcessError):
            pass
        
        # Try -h flag
        try:
            result = subprocess.run(
                [command, "-h"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout
        except (subprocess.TimeoutExpired, FileNotFoundError, subprocess.CalledProcessError):
            pass
        
        return None

    def populate_from_system(self, commands: List[str]):
        """Populate knowledge base from system commands"""
        for command in commands:
            if command in self.commands_db:
                continue
            
            help_text = self.get_help_text(command)
            man_page = self.extract_man_page(command)
            
            if help_text or man_page:
                # Extract basic info from help/man
                description = "System command"
                if help_text:
                    lines = help_text.split('\n')
                    for line in lines[:5]:
                        if line.strip() and not line.startswith('Usage:') and not line.startswith('-'):
                            description = line.strip()
                            break
                
                doc = CommandDoc(
                    command=command,
                    description=description,
                    usage=f"{command} [options]",
                    examples=[],
                    category="system",
                    tags=["system", "utility"],
                    man_page=man_page
                )
                
                self.add_command_doc(doc)

    def get_category_commands(self, category: str) -> List[CommandDoc]:
        """Get all commands in a specific category"""
        return [doc for doc in self.commands_db.values() if doc.category == category]

    def get_all_categories(self) -> List[str]:
        """Get all available categories"""
        return list(set(doc.category for doc in self.commands_db.values()))

    def export_knowledge_base(self, output_file: str):
        """Export knowledge base to a file"""
        try:
            data = {
                "commands": {k: asdict(v) for k, v in self.commands_db.items()},
                "categories": self.get_all_categories(),
                "total_commands": len(self.commands_db)
            }
            
            with open(output_file, 'w') as f:
                json.dump(data, f, indent=2)
            
            print(f"Knowledge base exported to {output_file}")
        except Exception as e:
            print(f"Error exporting knowledge base: {e}")

def main():
    """Test the knowledge base"""
    kb = KnowledgeBase()
    
    print("Knowledge Base Test")
    print("==================")
    
    # Test search
    results = kb.search_commands("network")
    print(f"\nFound {len(results)} commands matching 'network':")
    for doc in results:
        print(f"- {doc.command}: {doc.description}")
    
    # Test category
    pentest_commands = kb.get_category_commands("pentesting")
    print(f"\nPentesting commands ({len(pentest_commands)}):")
    for doc in pentest_commands:
        print(f"- {doc.command}")
    
    # Test vector search if available
    if CHROMADB_AVAILABLE:
        vector_results = kb.search_vector("scan network ports", 3)
        print(f"\nVector search results:")
        for result in vector_results:
            print(f"- {result['command']} (distance: {result['distance']:.3f})")

if __name__ == "__main__":
    main()
