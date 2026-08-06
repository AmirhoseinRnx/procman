#!/usr/bin/env python3
"""
Main script to collect process information and export to CSV.

This script uses the process_collector and csv_exporter modules to gather
comprehensive information about all running processes and save them to
a CSV file at ./output/pc.csv
"""

from process_collector import get_all_processes
from csv_exporter import export_processes_to_csv
import os


def main():
    """Main function to collect and export process information."""
    # Define output path
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output', 'pc.csv')
    
    print("Collecting process information...")
    
    # Get all running processes with their information
    processes = get_all_processes()
    
    if not processes:
        print("No processes collected. Exiting.")
        return
    
    print(f"Collected information for {len(processes)} processes.")
    
    # Export to CSV
    export_processes_to_csv(processes, output_path)
    
    print("\nProcess information collection complete!")
    print(f"Output file: {output_path}")


if __name__ == '__main__':
    main()
