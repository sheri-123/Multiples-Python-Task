import socket
import requests
from getmac import get_mac_address

# Function to get the local (private) IP address
def get_local_ip():
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    return local_ip

# Function to get the public IP address
def get_public_ip():
    try:
        # Fetch public IP by requesting an external service
        public_ip = requests.get("https://api.ipify.org").text
        return public_ip
    except requests.RequestException:
        return "Unable to fetch public IP"

# Print local and public IP addresses
print("Local IP Address:", get_local_ip())
print("Public IP Address:", get_public_ip())
# Get MAC address for the default network interface
mac = get_mac_address()
print("MAC Address:", mac)