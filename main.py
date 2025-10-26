import os, socket, requests

def find_subdomains(domain):
    subdomains = ["www", "mail", "ftp", "dev"]
    print(f"
[+] Scanning subdomains for {domain}:")
    for sub in subdomains:
        subdomain = f"{sub}.{domain}"
        try:
            socket.gethostbyname(subdomain)
            print(f" [+] Found: {subdomain}")
        except socket.gaierror:
            pass

def scan_ports(target):
    print(f"
[+] Scanning open ports on {target}:")
    for port in [21, 22, 80, 443, 8080]:
        sock = socket.socket()
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        if result == 0:
            print(f" [+] Port {port} is open")
        sock.close()

def check_xss(url):
    payload = '<script>alert(1)</script>'
    test_url = f"{url}?q={payload}"
    try:
        res = requests.get(test_url, timeout=5)
        if payload in res.text:
            print(f" [!] XSS vulnerability found in {url}")
    except:
        pass

if __name__ == "__main__":
    domain = input("Enter target domain: ")
    target_ip = socket.gethostbyname(domain)
    find_subdomains(domain)
    scan_ports(target_ip)
    print("
Testing for XSS...")
    check_xss(f"http://{domain}")
