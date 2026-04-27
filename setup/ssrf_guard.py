import sys
import socket
from urllib.parse import urlparse
import ipaddress

def is_private_ip(hostname):
    try:
        ip = socket.gethostbyname(hostname)
        ip_obj = ipaddress.ip_address(ip)
        return ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local
    except:
        return True # Block if cannot resolve

def check_url(url):
    parsed = urlparse(url)
    if not parsed.hostname:
        return False
    
    # Block cloud metadata service
    if parsed.hostname == '169.254.169.254':
        return False

    if is_private_ip(parsed.hostname):
        return False
    
    return True

if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(1)
    
    url = sys.argv[1]
    if check_url(url):
        sys.exit(0)
    else:
        print(f'SSRF Blocked: {url}')
        sys.exit(1)
