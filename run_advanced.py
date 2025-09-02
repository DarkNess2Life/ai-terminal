#!/usr/bin/env python3
"""
Advanced AI Terminal Launcher
Enhanced security, performance monitoring, and anti-reverse engineering
"""

import sys
import os
import time
import logging
import signal
import threading
from pathlib import Path
from typing import Optional, Dict, Any

# Setup advanced logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('ai_terminal_advanced.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

class AdvancedLauncher:
    """Advanced launcher with security and performance features"""
    
    def __init__(self):
        self.security_manager = None
        self.performance_optimizer = None
        self.ai_backend = None
        self.terminal = None
        self.monitoring_active = False
        self.security_violations = []
        self.performance_metrics = {}
        self._setup_signal_handlers()
        self._initialize_advanced_systems()
    
    def _setup_signal_handlers(self):
        """Setup signal handlers for graceful shutdown"""
        def signal_handler(signum, frame):
            logger.info(f"Received signal {signum}, shutting down gracefully...")
            self._graceful_shutdown()
            sys.exit(0)
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        # Platform-specific signals
        if hasattr(signal, 'SIGUSR1'):
            signal.signal(signal.SIGUSR1, signal_handler)
        if hasattr(signal, 'SIGUSR2'):
            signal.signal(signal.SIGUSR2, signal_handler)
    
    def _initialize_advanced_systems(self):
        """Initialize advanced security and performance systems"""
        try:
            logger.info("[SECURITY] Initializing advanced security systems...")
            
            # Import and initialize security manager
            try:
                from security_core import security_manager
                self.security_manager = security_manager
                logger.info("[SUCCESS] Security manager initialized")
            except ImportError as e:
                logger.warning(f"[WARNING] Security manager not available: {e}")
            
            # Import and initialize performance optimizer
            try:
                from performance_core import performance_optimizer
                self.performance_optimizer = performance_optimizer
                logger.info("[SUCCESS] Performance optimizer initialized")
            except ImportError as e:
                logger.warning(f"[WARNING] Performance optimizer not available: {e}")
            
            # Import and initialize advanced AI backend
            try:
                from ai_backend_advanced import advanced_ai_backend
                self.ai_backend = advanced_ai_backend
                logger.info("[SUCCESS] Advanced AI backend initialized")
            except ImportError as e:
                logger.warning(f"[WARNING] Advanced AI backend not available: {e}")
            
            logger.info("[SUCCESS] Advanced systems initialization completed")
            
        except Exception as e:
            logger.error(f"[ERROR] Advanced systems initialization failed: {e}")
            raise
    
    def _check_system_requirements(self) -> bool:
        """Check system requirements and compatibility"""
        try:
            logger.info("[CHECK] Checking system requirements...")
            
            # Check Python version
            if sys.version_info < (3, 8):
                logger.error("[ERROR] Python 3.8 or higher is required")
                return False
            
            # Check virtual environment
            venv_path = Path(".venv")
            if not venv_path.exists():
                logger.error("[ERROR] Virtual environment not found")
                logger.info("[INFO] Run 'python setup_advanced.py' to create virtual environment")
                return False
            
            # Check dependencies
            if not self._check_dependencies():
                logger.error("[ERROR] Required dependencies not available")
                return False
            
            # Check system resources
            if not self._check_system_resources():
                logger.error("[ERROR] Insufficient system resources")
                return False
            
            logger.info("[SUCCESS] System requirements check passed")
            return True
            
        except Exception as e:
            logger.error(f"[ERROR] System requirements check failed: {e}")
            return False
    
    def _check_dependencies(self) -> bool:
        """Check if required dependencies are available"""
        try:
            required_modules = [
                'rich', 'prompt_toolkit', 'ollama', 'chromadb', 'requests'
            ]
            
            missing_modules = []
            for module in required_modules:
                try:
                    __import__(module)
                except ImportError:
                    missing_modules.append(module)
            
            if missing_modules:
                logger.warning(f"[WARNING] Missing modules: {missing_modules}")
                logger.info("[INFO] Run 'pip install -r requirements.txt' to install dependencies")
                return False
            
            return True
            
        except Exception as e:
            logger.error(f"[ERROR] Dependency check failed: {e}")
            return False
    
    def _check_system_resources(self) -> bool:
        """Check system resource availability"""
        try:
            import psutil
            
            # Check memory
            memory = psutil.virtual_memory()
            if memory.available < 500 * 1024 * 1024:  # 500MB
                logger.warning("[WARNING] Low memory available")
                return False
            
            # Check disk space
            disk = psutil.disk_usage('.')
            if disk.free < 1 * 1024 * 1024 * 1024:  # 1GB
                logger.warning("[WARNING] Low disk space available")
                return False
            
            # Check CPU cores
            if psutil.cpu_count() < 2:
                logger.warning("[WARNING] Limited CPU cores available")
            
            return True
            
        except Exception as e:
            logger.error(f"[ERROR] System resource check failed: {e}")
            return False
    
    def _start_monitoring(self):
        """Start continuous monitoring"""
        if self.monitoring_active:
            return
        
        self.monitoring_active = True
        
        def monitoring_loop():
            while self.monitoring_active:
                try:
                    # Collect security metrics
                    if self.security_manager:
                        security_status = self.security_manager.get_security_status()
                        self._log_security_status(security_status)
                    
                    # Collect performance metrics
                    if self.performance_optimizer:
                        performance_status = self.performance_optimizer.get_optimization_report()
                        self._log_performance_status(performance_status)
                    
                    # Collect AI backend metrics
                    if self.ai_backend:
                        backend_status = self.ai_backend.get_performance_status()
                        self._log_backend_status(backend_status)
                    
                    time.sleep(60)  # Monitor every minute
                    
                except Exception as e:
                    logger.error(f"[ERROR] Monitoring error: {e}")
                    time.sleep(300)  # Wait 5 minutes on error
        
        monitor_thread = threading.Thread(target=monitoring_loop, daemon=True)
        monitor_thread.start()
        logger.info("[METRICS] Monitoring started")
    
    def _log_security_status(self, status: Dict[str, Any]):
        """Log security status"""
        try:
            logger.info(f"[SECURITY] Security Status: {status.get('security_level', 'unknown')}")
            
            if status.get('anti_debug_active'):
                logger.debug("[PROTECTION] Anti-debug protection active")
            
            if status.get('anti_vm_active'):
                logger.debug("[PROTECTION] Anti-VM protection active")
                
        except Exception as e:
            logger.error(f"[ERROR] Security status logging failed: {e}")
    
    def _log_performance_status(self, status: Dict[str, Any]):
        """Log performance status"""
        try:
            metrics = status.get('performance_metrics', {}).get('current_metrics', {})
            
            if metrics:
                cpu_usage = metrics.get('cpu_usage', 0)
                memory_usage = metrics.get('memory_usage', 0)
                
                logger.info(f"[METRICS] Performance: CPU {cpu_usage:.1f}%, Memory {memory_usage:.1f}%")
                
                # Alert on high usage
                if cpu_usage > 80:
                    logger.warning("[WARNING] High CPU usage detected")
                
                if memory_usage > 90:
                    logger.warning("[WARNING] High memory usage detected")
                    
        except Exception as e:
            logger.error(f"[ERROR] Performance status logging failed: {e}")
    
    def _log_backend_status(self, status: Dict[str, Any]):
        """Log AI backend status"""
        try:
            request_count = status.get('request_count', 0)
            providers_count = status.get('providers_count', 0)
            
            logger.info(f"AI Backend: {request_count} requests, {providers_count} providers")
            
        except Exception as e:
            logger.error(f"[ERROR] Backend status logging failed: {e}")
    
    def _launch_terminal(self):
        """Launch the AI terminal"""
        try:
            logger.info("[LAUNCH] Launching AI Terminal...")
            
            # Import and launch terminal
            from ai_terminal import AITerminal
            
            # Start monitoring before launch
            self._start_monitoring()
            
            # Create and run terminal instance
            terminal = AITerminal()
            terminal.run()
            
        except ImportError as e:
            logger.error(f"[ERROR] Failed to import AI terminal: {e}")
            logger.info("[INFO] Make sure ai_terminal.py is available")
            return False
        except Exception as e:
            logger.error(f"[ERROR] Terminal launch failed: {e}")
            return False
        
        return True
    
    def _graceful_shutdown(self):
        """Perform graceful shutdown"""
        try:
            logger.info("[SHUTDOWN] Performing graceful shutdown...")
            
            # Stop monitoring
            self.monitoring_active = False
            
            # Shutdown performance optimizer
            if self.performance_optimizer:
                try:
                    self.performance_optimizer.task_manager.shutdown()
                    logger.info("[SUCCESS] Performance optimizer shutdown")
                except:
                    pass
            
            # Clear sensitive data
            if self.security_manager:
                try:
                    self.security_manager.memory_protector.clear_secure_data()
                    logger.info("[SUCCESS] Sensitive data cleared")
                except:
                    pass
            
            # Save final metrics
            self._save_final_metrics()
            
            logger.info("[SUCCESS] Graceful shutdown completed")
            
        except Exception as e:
            logger.error(f"[ERROR] Graceful shutdown failed: {e}")
    
    def _save_final_metrics(self):
        """Save final metrics and status"""
        try:
            final_metrics = {
                'shutdown_time': time.time(),
                'security_violations': self.security_violations,
                'performance_metrics': self.performance_metrics,
                'session_duration': time.time() - getattr(self, '_start_time', time.time())
            }
            
            with open('session_metrics.json', 'w') as f:
                import json
                json.dump(final_metrics, f, indent=2)
            
            logger.info("[SUCCESS] Final metrics saved")
            
        except Exception as e:
            logger.error(f"[ERROR] Failed to save final metrics: {e}")
    
    def run(self) -> bool:
        """Main launcher execution"""
        try:
            self._start_time = time.time()
            
            logger.info("[LAUNCH] Advanced AI Terminal Launcher")
            logger.info("=" * 50)
            
            # Check system requirements
            if not self._check_system_requirements():
                return False
            
            # Launch terminal
            if not self._launch_terminal():
                return False
            
            return True
            
        except KeyboardInterrupt:
            logger.info("[INFO] Interrupted by user")
            return True
        except Exception as e:
            logger.error(f"[ERROR] Launcher execution failed: {e}")
            return False
        finally:
            self._graceful_shutdown()

def main():
    """Main entry point"""
    try:
        # Create and run launcher
        launcher = AdvancedLauncher()
        success = launcher.run()
        
        if success:
            logger.info("[SUCCESS] AI Terminal completed successfully")
            sys.exit(0)
        else:
            logger.error("[ERROR] AI Terminal failed")
            sys.exit(1)
            
    except Exception as e:
        logger.error(f"[ERROR] Critical launcher error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
