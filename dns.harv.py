import dns.resolver
import socket
import whois
import requests

# Small subdomain wordlist
subdomains = [
    "www", "mail", "ftp", "test", "dev",
    "api", "blog", "admin", "portal", "vpn"
]


def get_dns_records(domain):
    print(f"\n[+] DNS Records for: {domain}\n")

    record_types = ["A", "MX", "NS", "TXT", "CNAME"]

    for record in record_types:
        try:
            answers = dns.resolver.resolve(domain, record)
            print(f"--- {record} Records ---")
            for data in answers:
                print(data.to_text())
            print()
        except Exception:
            print(f"No {record} records found.\n")


def get_ip_info(domain):
    try:
        ip = socket.gethostbyname(domain)
        print(f"[+] IP Address: {ip}")

        try:
            host = socket.gethostbyaddr(ip)
            print(f"[+] Reverse Hostname: {host[0]}")
        except Exception:
            print("[-] Reverse lookup failed")

    except Exception as e:
        print(f"[-] Could not resolve domain: {e}")



def get_whois_info(domain):
    print("\n[+] WHOIS Information\n")

    try:
        info = whois.whois(domain)

        print("Domain Name:", info.domain_name)
        print("Registrar:", info.registrar)
        print("Creation Date:", info.creation_date)
        print("Expiration Date:", info.expiration_date)
        print("Name Servers:", info.name_servers)

    except Exception as e:
        print(f"WHOIS lookup failed: {e}")



def find_subdomains(domain):
    print("\n[+] Subdomain Discovery\n")

    for sub in subdomains:
        subdomain = f"{sub}.{domain}"

        try:
            ip = socket.gethostbyname(subdomain)
            print(f"[FOUND] {subdomain} --> {ip}")
        except socket.gaierror:
            pass



def http_headers(domain):
    print("\n[+] HTTP Headers\n")

    try:
        url = f"https://{domain}"
        response = requests.get(url, timeout=5)

        for key, value in response.headers.items():
            print(f"{key}: {value}")

    except Exception as e:
        print(f"Could not fetch headers: {e}")



def main():
    domain = input("Enter domain: ").strip()

    get_ip_info(domain)
    get_dns_records(domain)
    get_whois_info(domain)
    find_subdomains(domain)
    http_headers(domain)


if __name__ == "__main__":
    main()
