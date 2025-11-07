#!/usr/bin/env python3
"""
Parse and display the contents of a test memory dump.
"""
import os
import struct
import sys
from datetime import datetime

def parse_test_dump(filename):
    """Parse and display the contents of a test memory dump."""
    if not os.path.isfile(filename):
        print(f"Error: File not found: {filename}")
        return
    
    print(f"\nAnalyzing test memory dump: {filename}")
    print("=" * 80)
    
    with open(filename, 'rb') as f:
        # Read and validate header
        header = f.read(4)
        if header != b'DUMP':
            print("Error: Invalid file format. Expected 'DUMP' header.")
            return
        
        # Read version and timestamp
        version = struct.unpack('I', f.read(4))[0]
        timestamp = struct.unpack('Q', f.read(8))[0]
        print(f"Version: 0x{version:08X}")
        print(f"Created: {datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Read process information
        section = f.read(4)
        if section == b'PROC':
            num_processes = struct.unpack('I', f.read(4))[0]
            print(f"\nProcesses ({num_processes}):")
            print("-" * 80)
            print(f"{'PID':<8} {'Name':<16} Path")
            print("-" * 80)
            
            for _ in range(num_processes):
                pid = struct.unpack('I', f.read(4))[0]
                name = f.read(16).split(b'\x00')[0].decode('utf-8', errors='ignore')
                path = f.read(256).split(b'\x00')[0].decode('utf-8', errors='ignore')
                print(f"{pid:<8} {name:<16} {path}")
        
        # Read network information
        section = f.read(4)
        if section == b'NETW':
            num_connections = struct.unpack('I', f.read(4))[0]
            print(f"\nNetwork Connections ({num_connections}):")
            print("-" * 80)
            print(f"{'PID':<8} {'Local Address':<24} {'Remote Address':<24} State")
            print("-" * 80)
            
            for _ in range(num_connections):
                pid = struct.unpack('I', f.read(4))[0]
                local = f.read(64).split(b'\x00')[0].decode('utf-8', errors='ignore')
                remote = f.read(64).split(b'\x00')[0].decode('utf-8', errors='ignore')
                state = f.read(16).split(b'\x00')[0].decode('utf-8', errors='ignore')
                print(f"{pid:<8} {local:<24} {remote:<24} {state}")
        
        # Read registry information
        section = f.read(4)
        if section == b'REGS':
            num_entries = struct.unpack('I', f.read(4))[0]
            print(f"\nRegistry Entries ({num_entries}):")
            print("-" * 80)
            
            for _ in range(num_entries):
                key = f.read(256).split(b'\x00')[0].decode('utf-8', errors='ignore')
                name = f.read(64).split(b'\x00')[0].decode('utf-8', errors='ignore')
                data = f.read(512).split(b'\x00')[0].decode('utf-8', errors='ignore')
                print(f"Key: {key}\\{name}")
                print(f"Data: {data}")
                print()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <memory_dump_file>")
        sys.exit(1)
    
    parse_test_dump(sys.argv[1])
