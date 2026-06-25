import socket
import uuid
import requests

def get_network_info():
    print("=" * 40)
    print("       NETWORK INFO TOOL")
    print("=" * 40)

    # Hostname
    hostname = socket.gethostname()
    print(f"Hostname:        {hostname}")

    # Local IP
    local_ip = socket.gethostbyname(hostname)
    print(f"Local IP:        {local_ip}")

    # MAC Address
    mac = ':'.join(['{:02x}'.format((uuid.getnode() >> ele) & 0xff)
                   for ele in range(0, 8*6, 8)][::-1])
    print(f"MAC Address:     {mac}")

    # Public IP
    try:
        public_ip = requests.get('https://api.ipify.org').text
        print(f"Public IP:       {public_ip}")
    except:
        print("Public IP:       Could not retrieve (no internet)")

    print("=" * 40)

if __name__ == "__main__":
    get_network_info()