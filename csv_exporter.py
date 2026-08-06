"""
CSV Exporter Module

This module provides functionality to export process information to CSV format.
"""

import csv
import os
from typing import List, Dict, Any


def export_processes_to_csv(processes: List[Dict[str, Any]], output_path: str) -> None:
    """
    Export a list of process information dictionaries to a CSV file.
    
    Args:
        processes: List of dictionaries containing process information
        output_path: Path to the output CSV file
    """
    if not processes:
        print("No processes to export.")
        return
    
    # Ensure output directory exists
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Get all unique field names from all processes
    fieldnames = set()
    for proc in processes:
        fieldnames.update(proc.keys())
    
    # Sort fieldnames for consistent output
    fieldnames = sorted(fieldnames)
    
    # Write to CSV
    with open(output_path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for proc in processes:
            # Convert any non-serializable values to strings
            row = {k: _sanitize_value(v) for k, v in proc.items()}
            writer.writerow(row)
    
    print(f"Successfully exported {len(processes)} processes to {output_path}")


def _sanitize_value(value: Any) -> Any:
    """
    Sanitize a value for CSV export.
    
    Args:
        value: The value to sanitize
        
    Returns:
        A CSV-safe value
    """
    if value is None:
        return ''
    elif isinstance(value, (int, float, str, bool)):
        return value
    else:
        return str(value)


def get_default_fieldnames() -> List[str]:
    """
    Get the default list of field names for process information.
    
    Returns:
        A list of field names
    """
    return [
        'pid',
        'name',
        'status',
        'username',
        'path',
        'cmdline',
        'cwd',
        'creation_time',
        'parent_pid',
        'parent_name',
        'num_threads',
        'memory_rss',
        'memory_vms',
        'memory_percent',
        'cpu_percent',
        'cpu_times_user',
        'cpu_times_system',
        'nice',
        'ionice_class',
        'ionice_value',
        'num_fds',
        'connections_count',
        'gids_uid',
        'gids_euid',
        'gids_suid',
        'uids_gid',
        'uids_egid',
        'uids_sgid',
        'is_running'
    ]
