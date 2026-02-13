#!/usr/bin/env python3
"""
Simple Port Scanner

Usage:
  # Scan ports 1-1024 on example.com
  ./port_scanner.py example.com --start 1 --end 1024

Options:
  --start N    Start port (default: 1)
  --end N      End port (default: 1024)
  --timeout S  Connection timeout in seconds (default: 1.0)

Features:
  - Attempts TCP connections on each port in the specified range
  - Reports open ports, and optionally closed ones
  - Uses Python standard library only

"""
import argparse
import socket
import sys
from datetime import datetime

def scan_port(host: str, port: int, timeout: float) -> bool:
    """Return True if port is open, False otherwise."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        try:
            sock.connect((host, port))
            return True
        except (socket.timeout, ConnectionRefusedError, OSError):
            return False


def main():
    parser = argparse.ArgumentParser(description='Simple Port Scanner')
    parser.add_argument('host', help='Target host to scan (hostname or IP)')
    parser.add_argument('--start', type=int, default=1,
                        help='Starting port number (default: 1)')
    parser.add_argument('--end', type=int, default=1024,
                        help='Ending port number (default: 1024)')
    parser.add_argument('--timeout', type=float, default=1.0,
                        help='Connection timeout in seconds (default: 1.0)')
    args = parser.parse_args()

    host = args.host
    start_port = args.start
    end_port = args.end
    timeout = args.timeout

    print(f"Scanning {host} ports {start_port}-{end_port} with timeout {timeout}s")
    open_ports = []
    closed_ports = []
    start_time = datetime.now()

    for port in range(start_port, end_port + 1):
        sys.stdout.write(f"Scanning port {port}... ")
        sys.stdout.flush()
        if scan_port(host, port, timeout):
            print("Open")
            open_ports.append(port)
        else:
            print("Closed")
            closed_ports.append(port)

    duration = datetime.now() - start_time
    print(f"\nScan completed in {duration}")
    if open_ports:
        print("Open ports:")
        for p in open_ports:
            print(f"  - {p}")
    else:
        print("No open ports found.")

if __name__ == '__main__':
    main()
