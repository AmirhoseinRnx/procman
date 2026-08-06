"""
Process Information Collector Module

This module provides functionality to gather comprehensive information
about running processes on the system.
"""

import psutil
from datetime import datetime
from typing import Dict, Any, Optional, List


def get_process_info(proc: psutil.Process) -> Optional[Dict[str, Any]]:
    """
    Extract comprehensive information about a single process.
    
    Args:
        proc: A psutil Process object
        
    Returns:
        A dictionary containing process information, or None if access is denied
    """
    try:
        with proc.oneshot():
            info = {
                'pid': proc.pid,
                'name': proc.name(),
                'status': proc.status(),
                'username': proc.username(),
                'path': proc.exe() if proc.exe() else 'N/A',
                'cmdline': ' '.join(proc.cmdline()) if proc.cmdline() else 'N/A',
                'cwd': proc.cwd() if proc.cwd() else 'N/A',
                'creation_time': datetime.fromtimestamp(proc.create_time()).strftime('%Y-%m-%d %H:%M:%S'),
                'parent_pid': proc.ppid(),
                'parent_name': _get_parent_name(proc),
                'num_threads': proc.num_threads(),
                'memory_rss': proc.memory_info().rss,
                'memory_vms': proc.memory_info().vms,
                'memory_percent': proc.memory_percent(),
                'cpu_percent': proc.cpu_percent(interval=0.1),
                'cpu_times_user': proc.cpu_times().user,
                'cpu_times_system': proc.cpu_times().system,
                'nice': proc.nice(),
                'ionice_class': _get_ionice_class(proc),
                'ionice_value': _get_ionice_value(proc),
                'num_fds': _get_num_fds(proc),
                'connections_count': _get_connections_count(proc),
                'gids_uid': proc.uids().real,
                'gids_euid': proc.uids().effective,
                'gids_suid': proc.uids().saved,
                'uids_gid': proc.gids().real,
                'uids_egid': proc.gids().effective,
                'uids_sgid': proc.gids().saved,
                'is_running': proc.is_running(),
            }
            return info
    except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
        return None


def _get_parent_name(proc: psutil.Process) -> str:
    """Get the name of the parent process."""
    try:
        return proc.parent().name() if proc.parent() else 'N/A'
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return 'N/A'


def _get_ionice_class(proc: psutil.Process) -> Optional[int]:
    """Get the I/O nice class (Linux only)."""
    try:
        ionice = proc.ionice()
        return ionice.ioclass if ionice else None
    except (AttributeError, psutil.NoSuchProcess, psutil.AccessDenied):
        return None


def _get_ionice_value(proc: psutil.Process) -> Optional[int]:
    """Get the I/O nice value (Linux only)."""
    try:
        ionice = proc.ionice()
        return ionice.value if hasattr(ionice, 'value') and ionice else None
    except (AttributeError, psutil.NoSuchProcess, psutil.AccessDenied):
        return None


def _get_num_fds(proc: psutil.Process) -> Optional[int]:
    """Get the number of file descriptors (Unix only)."""
    try:
        return proc.num_fds() if hasattr(proc, 'num_fds') else None
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return None


def _get_connections_count(proc: psutil.Process) -> int:
    """Get the count of network connections."""
    try:
        return len(proc.connections())
    except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError):
        return 0


def get_all_processes() -> List[Dict[str, Any]]:
    """
    Get information about all running processes.
    
    Returns:
        A list of dictionaries, each containing information about a process
    """
    processes = []
    for proc in psutil.process_iter(['pid']):
        try:
            process_info = get_process_info(proc)
            if process_info:
                processes.append(process_info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return processes


def get_process_by_pid(pid: int) -> Optional[Dict[str, Any]]:
    """
    Get detailed information about a specific process by PID.
    
    Args:
        pid: The process ID to look up
        
    Returns:
        A dictionary containing process information, or None if not found
    """
    try:
        proc = psutil.Process(pid)
        return get_process_info(proc)
    except psutil.NoSuchProcess:
        return None
