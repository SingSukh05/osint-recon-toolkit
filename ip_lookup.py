# Convert a domain name into an IP address
import socket

x=1

if x==1: domain = "amazon.com"
elif x==2: domain = "perfectlypreservedpeachesfromgeorgiabuythemnow.com"
elif x==3: domain = "google.com"
elif x==4: domain = "purdue.edu"

try:
    ip_address = socket.gethostbyname(domain)
except socket.gaierror as e:
    print("The domain could not be resolved.")
else:
    print(f"The IP address of {domain} is {ip_address}.")