# Use the Shodan internetdb API (via the requests module) to look up information about an IP address
import requests

x=1

if x==1: ip = "17.253.144.10"
elif x==2: ip = "frank"
elif x==3: ip = "205.251.242.103"
elif x==4: ip = "" #Check the public ip you are currenlty on

try:
    response_API = requests.get(f'https://internetdb.shodan.io/{ip}', timeout=1.0)
    response_API.raise_for_status()

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")

else:
    print(response_API)
    data = response_API.json()
    print('hostnames:',data['hostnames'])
