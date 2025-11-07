#!/usr/bin/env python3
"""
Create a test memory dump for the Memory Forensics Toolkit.
This script creates a simple memory dump with some test data.
"""
import os
import struct
import random
import string
from datetime import datetime

def generate_random_string(length=10):
    """Generate a random string of fixed length."""
    letters = string.ascii_letters + string.digits
    return ''.join(random.choice(letters) for _ in range(length))

def create_test_dump(filename, size_mb=10):
    """
    Create a test memory dump file with some sample data.
    
    Args:
        filename: Output filename
        size_mb: Size of the dump in MB
    """
    print(f"Creating test memory dump: {filename} ({size_mb}MB)")
    
    # Create some process-like structures
    processes = [
        {"pid": 4, "name": "System", "path": "System"},
        {"pid": 356, "name": "smss.exe", "path": "C:\\Windows\\System32\\smss.exe"},
        {"pid": 512, "name": "csrss.exe", "path": "C:\\Windows\\System32\\csrss.exe"},
        {"pid": 600, "name": "wininit.exe", "path": "C:\\Windows\\System32\\wininit.exe"},
        {"pid": 688, "name": "services.exe", "path": "C:\\Windows\\System32\\services.exe"},
        {"pid": 696, "name": "lsass.exe", "path": "C:\\Windows\\System32\\lsass.exe"},
        {"pid": 704, "name": "svchost.exe", path: "C:\\Windows\\System32\\svchost.exe"},
        {"pid": 1234, "name": "malware.exe", "path": "C:\\Users\\User\\AppData\\Local\\Temp\\malware.exe"}
    ]
    
    # Create some network connections
    connections = [
        {"pid": 704, "local": "192.168.1.100:1234", "remote": "1.1.1.1:80", "state": "ESTABLISHED"},
        {"pid": 1234, "local": "192.168.1.100:5678", "remote": "45.67.89.1:443", "state": "ESTABLISHED"}
    ]
    
    # Create some registry-like data
    registry_entries = [
        {"key": "HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Run", "name": "Malware", "data": "C:\\malware.exe"},
        {"key": "HKLM\\SYSTEM\\CurrentControlSet\\Services\\MalwareSvc", "name": "ImagePath", "data": "C:\\Windows\\system32\\malware.sys"}
    ]
    
    with open(filename, 'wb') as f:
        # Write a simple header
        f.write(b'DUMP')
        f.write(struct.pack('I', 0x12345678))  # Dump version
        f.write(struct.pack('Q', int(datetime.now().timestamp())))  # Timestamp
        
        # Write process information
        f.write(b'PROC')
        f.write(struct.pack('I', len(processes)))
        for proc in processes:
            f.write(struct.pack('I', proc['pid']))
            f.write(proc['name'].ljust(16, '\x00').encode('utf-8')[:16])
            f.write(proc['path'].ljust(256, '\x00').encode('utf-8')[:256])
        
        # Write network information
        f.write(b'NETW')
        f.write(struct.pack('I', len(connections)))
        for conn in connections:
            f.write(struct.pack('I', conn['pid']))
            f.write(conn['local'].ljust(64, '\x00').encode('utf-8')[:64])
            f.write(conn['remote'].ljust(64, '\x00').encode('utf-8')[:64])
            f.write(conn['state'].ljust(16, '\x00').encode('utf-8')[:16])
        
        # Write registry information
        f.write(b'REGS')
        f.write(struct.pack('I', len(registry_entries)))
        for entry in registry_entries:
            f.write(entry['key'].ljust(256, '\x00').encode('utf-8')[:256])
            f.write(entry['name'].ljust(64, '\x00').encode('utf-8')[:64])
            f.write(entry['data'].ljust(512, '\x00').encode('utf-8')[:512])
        
        # Fill the rest with random data to reach the desired size
        bytes_written = f.tell()
        chunk_size = 1024 * 1024  # 1MB chunks
        remaining = (size_mb * 1024 * 1024) - bytes_written
        
        print(f"Writing {remaining // (1024*1024)}MB of random data...")
        while remaining > 0:
            chunk = min(chunk_size, remaining)
            f.write(os.urandom(chunk))
            remaining -= chunk
    
    print(f"Test memory dump created: {filename}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        output_file = sys.argv[1]
    else:
        output_file = "test_memory.dmp"
    
    size_mb = 10  # Default 10MB test file
    if len(sys.argv) > 2:
        try:
            size_mb = int(sys.argv[2])
        except ValueError:
            print(f"Invalid size: {sys.argv[2]}. Using default size of 10MB.")
    
    create_test_dump(output_file, size_mb)
