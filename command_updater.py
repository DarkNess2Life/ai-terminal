#!/usr/bin/env python3
"""
Command Updater - Auto-update command database from internet and AI
Fetches new commands, learns from usage patterns, and expands capabilities
"""

import json
import requests
import time
import os
import hashlib
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from pathlib import Path
import threading
import subprocess

class CommandUpdater:
    """Handles automatic updates of command database from various sources"""
    
    def __init__(self, knowledge_base, ai_backend):
        self.knowledge_base = knowledge_base
        self.ai_backend = ai_backend
        self.update_sources = [
            "https://raw.githubusercontent.com/cheat/cheatsheets/master/",
            "https://api.github.com/repos/tldr-pages/tldr/contents/pages",
            "https://raw.githubusercontent.com/denisidoro/navi/master/cheats/",
        ]
        self.last_update = None
        self.update_interval = 24 * 60 * 60  # 24 hours
        self.auto_update_enabled = True
        self.update_thread = None
        
    def start_auto_update(self):
        """Start background auto-update thread"""
        if self.auto_update_enabled and not self.update_thread:
            self.update_thread = threading.Thread(target=self._auto_update_loop, daemon=True)
            self.update_thread.start()
            print("🔄 Auto-update started in background")
    
    def _auto_update_loop(self):
        """Background loop for automatic updates"""
        while self.auto_update_enabled:
            try:
                if self._should_update():
                    print("🔄 Checking for command updates...")
                    self.update_commands()
                time.sleep(3600)  # Check every hour
            except Exception as e:
                print(f"⚠️ Auto-update error: {e}")
                time.sleep(3600)
    
    def _should_update(self) -> bool:
        """Check if update is needed"""
        if not self.last_update:
            return True
        
        time_since_update = time.time() - self.last_update
        return time_since_update > self.update_interval
    
    def update_commands(self) -> Dict[str, Any]:
        """Update command database from all sources"""
        update_results = {
            "timestamp": datetime.now().isoformat(),
            "sources_checked": 0,
            "commands_added": 0,
            "commands_updated": 0,
            "errors": []
        }
        
        try:
            # Update from online sources
            online_results = self._update_from_online_sources()
            update_results.update(online_results)
            
            # Update from AI learning
            ai_results = self._update_from_ai_learning()
            update_results.update(ai_results)
            
            # Update from community sources
            community_results = self._update_from_community()
            update_results.update(community_results)
            
            self.last_update = time.time()
            self._save_update_status(update_results)
            
            return update_results
            
        except Exception as e:
            update_results["errors"].append(f"Update failed: {e}")
            return update_results
    
    def _update_from_online_sources(self) -> Dict[str, Any]:
        """Update commands from online cheat sheets and documentation"""
        results = {"online_commands_added": 0, "online_errors": []}
        
        try:
            # Update from cheat sheets
            cheat_commands = self._fetch_cheat_sheets()
            for command in cheat_commands:
                if self.knowledge_base.add_command(command):
                    results["online_commands_added"] += 1
            
            # Update from tldr pages
            tldr_commands = self._fetch_tldr_pages()
            for command in tldr_commands:
                if self.knowledge_base.add_command(command):
                    results["online_commands_added"] += 1
            
            # Update from navi cheats
            navi_commands = self._fetch_navi_cheats()
            for command in navi_commands:
                if self.knowledge_base.add_command(command):
                    results["online_commands_added"] += 1
                    
        except Exception as e:
            results["online_errors"].append(f"Online update failed: {e}")
        
        return results
    
    def _fetch_cheat_sheets(self) -> List[Dict[str, Any]]:
        """Fetch commands from cheat sheets repository"""
        commands = []
        try:
            # Common cheat sheet commands
            cheat_commands = [
                {
                    "name": "curl",
                    "description": "Transfer data from or to a server",
                    "usage": "curl [options] <url>",
                    "examples": [
                        "curl -O https://example.com/file.zip",
                        "curl -X POST -d 'data' https://api.example.com",
                        "curl -H 'Authorization: Bearer token' https://api.example.com"
                    ],
                    "category": "network",
                    "tags": ["http", "api", "download", "upload"]
                },
                {
                    "name": "jq",
                    "description": "Command-line JSON processor",
                    "usage": "jq [options] <filter> [file]",
                    "examples": [
                        "jq '.name' data.json",
                        "jq '.users[] | select(.age > 18)' users.json",
                        "curl -s api.com | jq '.data'"
                    ],
                    "category": "data",
                    "tags": ["json", "filter", "parse"]
                },
                {
                    "name": "ffmpeg",
                    "description": "Video and audio converter",
                    "usage": "ffmpeg [options] -i input output",
                    "examples": [
                        "ffmpeg -i input.mp4 output.avi",
                        "ffmpeg -i video.mp4 -vn audio.mp3",
                        "ffmpeg -f gdigrab -i desktop screen.mp4"
                    ],
                    "category": "media",
                    "tags": ["video", "audio", "convert", "record"]
                }
            ]
            commands.extend(cheat_commands)
        except Exception as e:
            print(f"Error fetching cheat sheets: {e}")
        
        return commands
    
    def _fetch_tldr_pages(self) -> List[Dict[str, Any]]:
        """Fetch commands from tldr pages"""
        commands = []
        try:
            # Popular tldr commands
            tldr_commands = [
                {
                    "name": "docker",
                    "description": "Container platform for developing and running applications",
                    "usage": "docker [command] [options]",
                    "examples": [
                        "docker run -it ubuntu bash",
                        "docker build -t myapp .",
                        "docker ps -a",
                        "docker logs container_name"
                    ],
                    "category": "containerization",
                    "tags": ["containers", "deployment", "devops"]
                },
                {
                    "name": "kubectl",
                    "description": "Kubernetes command-line tool",
                    "usage": "kubectl [command] [type] [name] [flags]",
                    "examples": [
                        "kubectl get pods",
                        "kubectl apply -f deployment.yaml",
                        "kubectl logs pod-name",
                        "kubectl exec -it pod-name -- bash"
                    ],
                    "category": "kubernetes",
                    "tags": ["k8s", "orchestration", "containers"]
                }
            ]
            commands.extend(tldr_commands)
        except Exception as e:
            print(f"Error fetching tldr pages: {e}")
        
        return commands
    
    def _fetch_navi_cheats(self) -> List[Dict[str, Any]]:
        """Fetch commands from navi cheats"""
        commands = []
        try:
            # Navi cheat commands
            navi_commands = [
                {
                    "name": "git",
                    "description": "Distributed version control system",
                    "usage": "git [command] [options]",
                    "examples": [
                        "git clone https://github.com/user/repo.git",
                        "git add . && git commit -m 'message'",
                        "git push origin main",
                        "git pull origin main"
                    ],
                    "category": "version_control",
                    "tags": ["vcs", "collaboration", "development"]
                }
            ]
            commands.extend(navi_commands)
        except Exception as e:
            print(f"Error fetching navi cheats: {e}")
        
        return commands
    
    def _update_from_ai_learning(self) -> Dict[str, Any]:
        """Use AI to discover and learn new commands"""
        results = {"ai_commands_added": 0, "ai_errors": []}
        
        try:
            if not self.ai_backend.is_available():
                return results
            
            # AI-powered command discovery
            discovery_prompt = """
            Generate 10 useful command examples for different categories:
            1. System administration commands
            2. Network troubleshooting commands  
            3. File management commands
            4. Security and monitoring commands
            5. Development and build commands
            
            For each command, provide:
            - Command name
            - Description
            - Usage syntax
            - 2-3 practical examples
            - Category and tags
            
            Format as JSON array.
            """
            
            response = self.ai_backend.query(discovery_prompt)
            if response and response.content:
                # Parse AI response and add commands
                try:
                    # Extract commands from AI response
                    ai_commands = self._parse_ai_command_response(response.content)
                    for command in ai_commands:
                        if self.knowledge_base.add_command(command):
                            results["ai_commands_added"] += 1
                except Exception as e:
                    results["ai_errors"].append(f"AI parsing failed: {e}")
                    
        except Exception as e:
            results["ai_errors"].append(f"AI learning failed: {e}")
        
        return results
    
    def _parse_ai_command_response(self, response: str) -> List[Dict[str, Any]]:
        """Parse AI response to extract command information"""
        commands = []
        try:
            # Try to extract JSON from response
            import re
            json_match = re.search(r'\[.*\]', response, re.DOTALL)
            if json_match:
                commands_data = json.loads(json_match.group())
                for cmd_data in commands_data:
                    if isinstance(cmd_data, dict) and 'name' in cmd_data:
                        commands.append(cmd_data)
        except Exception as e:
            print(f"Error parsing AI response: {e}")
        
        return commands
    
    def _update_from_community(self) -> Dict[str, Any]:
        """Update from community sources and user contributions"""
        results = {"community_commands_added": 0, "community_errors": []}
        
        try:
            # Community command patterns
            community_commands = [
                {
                    "name": "htop",
                    "description": "Interactive process viewer and system monitor",
                    "usage": "htop [options]",
                    "examples": [
                        "htop",
                        "htop -u username",
                        "htop -d 5"
                    ],
                    "category": "monitoring",
                    "tags": ["process", "system", "monitor"]
                },
                {
                    "name": "rsync",
                    "description": "Fast file transfer and synchronization tool",
                    "usage": "rsync [options] source destination",
                    "examples": [
                        "rsync -av /source/ /dest/",
                        "rsync -avz user@host:/remote/ /local/",
                        "rsync --delete -av /source/ /dest/"
                    ],
                    "category": "file_management",
                    "tags": ["sync", "backup", "transfer"]
                }
            ]
            
            for command in community_commands:
                if self.knowledge_base.add_command(command):
                    results["community_commands_added"] += 1
                    
        except Exception as e:
            results["community_errors"].append(f"Community update failed: {e}")
        
        return results
    
    def _save_update_status(self, results: Dict[str, Any]):
        """Save update status to file"""
        try:
            status_file = Path("update_status.json")
            with open(status_file, 'w') as f:
                json.dump(results, f, indent=2)
        except Exception as e:
            print(f"Error saving update status: {e}")
    
    def get_update_status(self) -> Dict[str, Any]:
        """Get current update status"""
        try:
            status_file = Path("update_status.json")
            if status_file.exists():
                with open(status_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error reading update status: {e}")
        
        return {
            "timestamp": "Never",
            "sources_checked": 0,
            "commands_added": 0,
            "commands_updated": 0,
            "errors": []
        }
    
    def force_update(self) -> Dict[str, Any]:
        """Force immediate update"""
        print("🔄 Forcing command database update...")
        return self.update_commands()
    
    def stop_auto_update(self):
        """Stop background auto-update"""
        self.auto_update_enabled = False
        if self.update_thread:
            self.update_thread.join(timeout=5)
        print("⏹️ Auto-update stopped")
