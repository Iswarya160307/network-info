import socket

import uuid

import requests



def get\_network\_info():

&#x20;   print("=" \* 40)

&#x20;   print("       NETWORK INFO TOOL")

&#x20;   print("=" \* 40)



&#x20;   

&#x20;   hostname = socket.gethostname()

&#x20;   print(f"Hostname:        {hostname}")



&#x20;   

&#x20;   local\_ip = socket.gethostbyname(hostname)

&#x20;   print(f"Local IP:        {local\_ip}")



&#x20;   

&#x20;   mac = ':'.join(\['{:02x}'.format((uuid.getnode() >> ele) \& 0xff)

&#x20;                  for ele in range(0, 8\*6, 8)]\[::-1])

&#x20;   print(f"MAC Address:     {mac}")



&#x20;   

&#x20;   try:

&#x20;       public\_ip = requests.get('https://api.ipify.org').text

&#x20;       print(f"Public IP:       {public\_ip}")

&#x20;   except:

&#x20;       print("Public IP:       Could not retrieve (no internet)")



&#x20;   print("=" \* 40)



if \_\_name\_\_ == "\_\_main\_\_":

&#x20;   get\_network\_info()

