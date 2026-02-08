import logging
import socket
from datetime import datetime
import ipaddress

# Set up logging configuration
logging.basicConfig(filename='ip_log.txt', level=logging.INFO, format='%(asctime)s - %(ip)s - %(message)s')

def get_ip_address():
    """Get the IP address of the local machine"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip_address = s.getsockname()[0]
    s.close()
    return ip_address

def is_private_ip(ip_address):
    """Check if an IP address is private"""
    try:
        ipaddress.ip_network(f"{ip_address}/32")
        return True
    except ValueError:
        return False

def get_private_ip():
    """Get the private IP address of the local machine"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip_address = s.getsockname()[0]
    s.close()
    net = ipaddress.ip_network(f"{ip_address}/32")
    private_ips = [str(ip) for ip in net]
    return private_ips[0] if is_private_ip(ip_address) else None

def log_request(ip_address, message):
    """Log a request with the IP address and timestamp"""
    logging.info(f"{datetime.now()} - {ip_address} - {message}")

# Example usage:
if __name__ == "__main__":
    private_ip = get_private_ip()
    if private_ip:
        print(f"Private IP address: {private_ip}")
    else:
        print("No private IP address found")

    while True:
        ip_address = get_ip_address()
        log_request(ip_address, "Request received")

