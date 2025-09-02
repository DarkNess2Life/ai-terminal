#!/usr/bin/env python3
"""
Advanced Performance Core for AI Terminal
High-performance optimizations, caching, and async operations
"""

import asyncio
import threading
import time
import functools
import weakref
import gc
import psutil
import os
import platform
import sys
from typing import Any, Callable, Dict, List, Optional, Union, TypeVar
from collections import OrderedDict, defaultdict
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import multiprocessing
import logging
import json
import pickle
from pathlib import Path

# Type variables for generic functions
T = TypeVar('T')
F = TypeVar('F', bound=Callable)

class PerformanceMonitor:
    """Advanced performance monitoring and optimization"""
    
    def __init__(self):
        self.metrics = defaultdict(list)
        self.performance_data = {}
        self.optimization_suggestions = []
        self._start_monitoring()
    
    def _start_monitoring(self):
        """Start performance monitoring"""
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
    
    def _monitor_loop(self):
        """Continuous performance monitoring loop"""
        while True:
            try:
                self._collect_metrics()
                self._analyze_performance()
                self._generate_optimizations()
                time.sleep(30)  # Monitor every 30 seconds
            except Exception as e:
                logging.error(f"Performance monitoring error: {e}")
                time.sleep(60)
    
    def _collect_metrics(self):
        """Collect system performance metrics"""
        try:
            # CPU usage
            cpu_percent = psutil.cpu_percent(interval=1)
            self.metrics['cpu_usage'].append(cpu_percent)
            
            # Memory usage
            memory = psutil.virtual_memory()
            self.metrics['memory_usage'].append(memory.percent)
            self.metrics['memory_available'].append(memory.available / (1024**3))  # GB
            
            # Disk I/O
            disk_io = psutil.disk_io_counters()
            if disk_io:
                self.metrics['disk_read_bytes'].append(disk_io.read_bytes)
                self.metrics['disk_write_bytes'].append(disk_io.write_bytes)
            
            # Network I/O
            network_io = psutil.net_io_counters()
            if network_io:
                self.metrics['network_bytes_sent'].append(network_io.bytes_sent)
                self.metrics['network_bytes_recv'].append(network_io.bytes_recv)
            
            # Process-specific metrics
            current_process = psutil.Process()
            self.metrics['process_cpu'].append(current_process.cpu_percent())
            self.metrics['process_memory'].append(current_process.memory_info().rss / (1024**2))  # MB
            
        except Exception as e:
            logging.error(f"Error collecting metrics: {e}")
    
    def _analyze_performance(self):
        """Analyze collected performance data"""
        try:
            # Calculate averages
            for metric_name, values in self.metrics.items():
                if values:
                    avg_value = sum(values[-100:]) / min(len(values), 100)  # Last 100 values
                    self.performance_data[metric_name] = {
                        'current': values[-1] if values else 0,
                        'average': avg_value,
                        'trend': self._calculate_trend(values[-10:]) if len(values) >= 10 else 'stable'
                    }
            
            # Detect performance issues
            self._detect_performance_issues()
            
        except Exception as e:
            logging.error(f"Error analyzing performance: {e}")
    
    def _calculate_trend(self, values: List[float]) -> str:
        """Calculate trend of values"""
        if len(values) < 2:
            return 'stable'
        
        # Simple linear regression
        x = list(range(len(values)))
        y = values
        
        n = len(x)
        sum_x = sum(x)
        sum_y = sum(y)
        sum_xy = sum(x[i] * y[i] for i in range(n))
        sum_x2 = sum(x[i] ** 2 for i in range(n))
        
        if n * sum_x2 - sum_x ** 2 == 0:
            return 'stable'
        
        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
        
        if slope > 0.1:
            return 'increasing'
        elif slope < -0.1:
            return 'decreasing'
        else:
            return 'stable'
    
    def _detect_performance_issues(self):
        """Detect performance issues and generate alerts"""
        issues = []
        
        # CPU usage issues
        if self.performance_data.get('cpu_usage', {}).get('current', 0) > 80:
            issues.append("High CPU usage detected")
        
        # Memory issues
        if self.performance_data.get('memory_usage', {}).get('current', 0) > 90:
            issues.append("High memory usage detected")
        
        # Process-specific issues
        if self.performance_data.get('process_cpu', {}).get('current', 0) > 50:
            issues.append("High process CPU usage")
        
        if self.performance_data.get('process_memory', {}).get('current', 0) > 500:  # 500MB
            issues.append("High process memory usage")
        
        # Store issues
        if issues:
            self.optimization_suggestions.extend(issues)
    
    def _generate_optimizations(self):
        """Generate optimization suggestions"""
        suggestions = []
        
        # Memory optimization
        if self.performance_data.get('memory_usage', {}).get('trend') == 'increasing':
            suggestions.append("Consider implementing memory pooling")
            suggestions.append("Review object lifecycle management")
        
        # CPU optimization
        if self.performance_data.get('cpu_usage', {}).get('current', 0) > 70:
            suggestions.append("Consider using async operations")
            suggestions.append("Implement task queuing")
        
        # I/O optimization
        if self.performance_data.get('disk_read_bytes', {}).get('trend') == 'increasing':
            suggestions.append("Implement read-ahead caching")
            suggestions.append("Consider using memory-mapped files")
        
        self.optimization_suggestions.extend(suggestions)
    
    def get_performance_report(self) -> Dict[str, Any]:
        """Get comprehensive performance report"""
        return {
            'current_metrics': {k: v.get('current', 0) for k, v in self.performance_data.items()},
            'trends': {k: v.get('trend', 'stable') for k, v in self.performance_data.items()},
            'optimization_suggestions': self.optimization_suggestions[-10:],  # Last 10 suggestions
            'system_info': {
                'cpu_count': multiprocessing.cpu_count(),
                'memory_total': psutil.virtual_memory().total / (1024**3),  # GB
                'platform': os.uname().sysname if hasattr(os, 'uname') else platform.system()  # pyright: ignore[reportUndefinedVariable]
            }
        }

class AdvancedCache:
    """Advanced caching system with multiple strategies"""
    
    def __init__(self, max_size: int = 1000, ttl: int = 3600):
        self.max_size = max_size
        self.ttl = ttl
        self.cache = OrderedDict()
        self.timestamps = {}
        self.access_counts = defaultdict(int)
        self._cleanup_thread = threading.Thread(target=self._cleanup_loop, daemon=True)
        self._cleanup_thread.start()
    
    def _cleanup_loop(self):
        """Periodic cache cleanup"""
        while True:
            try:
                self._cleanup_expired()
                self._cleanup_lru()
                time.sleep(60)  # Cleanup every minute
            except Exception as e:
                logging.error(f"Cache cleanup error: {e}")
                time.sleep(300)  # Wait 5 minutes on error
    
    def _cleanup_expired(self):
        """Remove expired cache entries"""
        current_time = time.time()
        expired_keys = [
            key for key, timestamp in self.timestamps.items()
            if current_time - timestamp > self.ttl
        ]
        
        for key in expired_keys:
            self._remove_key(key)
    
    def _cleanup_lru(self):
        """Remove least recently used entries if cache is full"""
        while len(self.cache) > self.max_size:
            # Remove least accessed entry
            least_used = min(self.access_counts.items(), key=lambda x: x[1])[0]
            self._remove_key(least_used)
    
    def _remove_key(self, key: str):
        """Remove a key from cache"""
        if key in self.cache:
            del self.cache[key]
        if key in self.timestamps:
            del self.timestamps[key]
        if key in self.access_counts:
            del self.access_counts[key]
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        if key in self.cache:
            # Update access count and move to end (most recently used)
            self.access_counts[key] += 1
            value = self.cache.pop(key)
            self.cache[key] = value
            return value
        return None
    
    def set(self, key: str, value: Any):
        """Set value in cache"""
        if key in self.cache:
            # Update existing entry
            self.cache.pop(key)
        
        self.cache[key] = value
        self.timestamps[key] = time.time()
        self.access_counts[key] = 0
        
        # Check if cleanup is needed
        if len(self.cache) > self.max_size:
            self._cleanup_lru()
    
    def clear(self):
        """Clear all cache entries"""
        self.cache.clear()
        self.timestamps.clear()
        self.access_counts.clear()
    
    def get_stats(self) -> Dict[str, Any]:
        """Get cache statistics"""
        return {
            'size': len(self.cache),
            'max_size': self.max_size,
            'hit_rate': self._calculate_hit_rate(),
            'memory_usage': sum(sys.getsizeof(v) for v in self.cache.values()),  # pyright: ignore[reportUndefinedVariable]
            'most_accessed': sorted(self.access_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        }
    
    def _calculate_hit_rate(self) -> float:
        """Calculate cache hit rate"""
        total_accesses = sum(self.access_counts.values())
        if total_accesses == 0:
            return 0.0
        
        hits = sum(count for count in self.access_counts.values() if count > 0)
        return hits / total_accesses

class AsyncTaskManager:
    """Advanced async task management system"""
    
    def __init__(self, max_workers: int = None):
        self.max_workers = max_workers or min(32, (os.cpu_count() or 1) + 4)
        self.thread_pool = ThreadPoolExecutor(max_workers=self.max_workers)
        self.process_pool = ProcessPoolExecutor(max_workers=max(1, self.max_workers // 2))
        self.tasks = {}
        self.task_results = {}
        self._task_counter = 0
    
    async def execute_async(self, func: Callable, *args, **kwargs) -> Any:
        """Execute function asynchronously"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(self.thread_pool, func, *args, **kwargs)
    
    def submit_task(self, func: Callable, *args, **kwargs) -> str:
        """Submit a task for execution"""
        task_id = f"task_{self._task_counter}"
        self._task_counter += 1
        
        future = self.thread_pool.submit(func, *args, **kwargs)
        self.tasks[task_id] = future
        
        # Add callback to store result
        future.add_done_callback(lambda f: self._store_result(task_id, f))
        
        return task_id
    
    def _store_result(self, task_id: str, future):
        """Store task result"""
        try:
            result = future.result()
            self.task_results[task_id] = {
                'status': 'completed',
                'result': result,
                'timestamp': time.time()
            }
        except Exception as e:
            self.task_results[task_id] = {
                'status': 'failed',
                'error': str(e),
                'timestamp': time.time()
            }
    
    def get_task_status(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get task status"""
        if task_id in self.tasks:
            future = self.tasks[task_id]
            if future.done():
                return self.task_results.get(task_id, {'status': 'unknown'})
            else:
                return {'status': 'running'}
        return None
    
    def cancel_task(self, task_id: str) -> bool:
        """Cancel a running task"""
        if task_id in self.tasks:
            future = self.tasks[task_id]
            if not future.done():
                cancelled = future.cancel()
                if cancelled:
                    del self.tasks[task_id]
                return cancelled
        return False
    
    def shutdown(self):
        """Shutdown task manager"""
        self.thread_pool.shutdown(wait=True)
        self.process_pool.shutdown(wait=True)

class PerformanceOptimizer:
    """Main performance optimization manager"""
    
    def __init__(self):
        self.monitor = PerformanceMonitor()
        self.cache = AdvancedCache()
        self.task_manager = AsyncTaskManager()
        self.optimizations = {}
        self._apply_optimizations()
    
    def _apply_optimizations(self):
        """Apply performance optimizations"""
        # Memory optimization
        gc.set_threshold(700, 10, 10)  # More aggressive garbage collection
        
        # Thread optimization
        threading.stack_size(2 * 1024 * 1024)  # 2MB stack size
        
        # Process optimization
        if hasattr(os, 'nice'):
            try:
                os.nice(10)  # Lower priority to avoid blocking system
            except:
                pass
    
    def optimize_function(self, func: F) -> F:
        """Apply optimizations to a function"""
        # Apply caching
        cached_func = self._apply_caching(func)
        
        # Apply async wrapper if appropriate
        if self._should_be_async(func):
            cached_func = self._apply_async_wrapper(cached_func)
        
        # Store optimization info
        self.optimizations[func.__name__] = {
            'cached': True,
            'async': self._should_be_async(func),
            'optimized_at': time.time()
        }
        
        return cached_func
    
    def _apply_caching(self, func: F) -> F:
        """Apply caching to function"""
        @functools.wraps(func)
        def cached_wrapper(*args, **kwargs):
            # Create cache key
            args_str = str(args) + str(sorted(kwargs.items()))
            cache_key = f"{func.__name__}:{hash(args_str)}"
            
            # Try to get from cache
            result = self.cache.get(cache_key)
            if result is not None:
                return result
            
            # Execute function and cache result
            result = func(*args, **kwargs)
            self.cache.set(cache_key, result)
            return result
        
        return cached_wrapper
    
    def _should_be_async(self, func: F) -> bool:
        """Determine if function should be async"""
        # Check function signature and docstring for I/O indicators
        func_str = str(func)
        io_indicators = ['http', 'file', 'network', 'database', 'api', 'request']
        return any(indicator in func_str.lower() for indicator in io_indicators)
    
    def _apply_async_wrapper(self, func: F) -> F:
        """Apply async wrapper to function"""
        @functools.wraps(func)
        def async_wrapper(*args, **kwargs):
            # Submit to task manager
            task_id = self.task_manager.submit_task(func, *args, **kwargs)
            
            # Wait for completion (simplified - in real implementation, return future)
            while True:
                status = self.task_manager.get_task_status(task_id)
                if status and status['status'] in ['completed', 'failed']:
                    if status['status'] == 'failed':
                        raise Exception(status.get('error', 'Task failed'))
                    return status['result']
                time.sleep(0.01)
        
        return async_wrapper
    
    def get_optimization_report(self) -> Dict[str, Any]:
        """Get optimization report"""
        return {
            'performance_metrics': self.monitor.get_performance_report(),
            'cache_stats': self.cache.get_stats(),
            'task_stats': {
                'active_tasks': len(self.task_manager.tasks),
                'completed_tasks': len(self.task_manager.task_results),
                'max_workers': self.task_manager.max_workers
            },
            'applied_optimizations': self.optimizations
        }

# Global performance optimizer instance
performance_optimizer = PerformanceOptimizer()

def optimize_performance(func: F) -> F:
    """Decorator for automatic performance optimization"""
    return performance_optimizer.optimize_function(func)

def async_execute(func: F) -> F:
    """Decorator for async execution"""
    return performance_optimizer.task_manager.execute_async(func)

# Performance monitoring decorator
def monitor_performance(func: F) -> F:
    """Decorator for performance monitoring"""
    @functools.wraps(func)
    def monitored_wrapper(*args, **kwargs):
        start_time = time.time()
        start_memory = psutil.Process().memory_info().rss
        
        try:
            result = func(*args, **kwargs)
            return result
        finally:
            end_time = time.time()
            end_memory = psutil.Process().memory_info().rss
            
            execution_time = end_time - start_time
            memory_delta = end_memory - start_memory
            
            # Log performance data
            logging.info(f"Function {func.__name__} executed in {execution_time:.4f}s, "
                        f"memory delta: {memory_delta / 1024:.2f}KB")
    
    return monitored_wrapper
