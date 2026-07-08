import argparse
import socket
import requests

def get_ip(domain):
    try:
        ip = socket.gethostbyname(domain)
        return ip
    except:
        return None

def get_internetdb_info(ip):
    url = f"https://internetdb.shodan.io/{ip}"
    try:
        res = requests.get(url, timeout=1.0)
        res.raise_for_status()
        return res.json()
    except:
        return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--domain", required=True)
    args = parser.parse_args()

    ip = get_ip(args.domain)
    if ip is None:
        print("Could not get IP address.")
        return

    print("IP Address:", ip)

    data = get_internetdb_info(ip)
    if data is None:
        print("Could not get info from Shodan internatDB.")
        return

    print("\nCPEs:")
    for cpe in data.get("cpes", []):
        print(cpe)

    print("\nHostnames:")
    for name in data.get("hostnames", []):
        print(name)

if __name__ == "__main__":
    main()
