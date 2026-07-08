# OSINT Recon Toolkit

A small collection of **Python reconnaissance utilities** for the early, passive phase of
a security assessment — mapping a target's external footprint using only public data
sources. The flagship tool, `domain_explorer`, resolves a domain and queries **Shodan's
InternetDB** to enumerate exposed services and known software (CPEs) **without ever
sending a packet to the target**.

> ⚠️ For authorized security assessments and OSINT research only. These tools query
> third-party data sources; they do not scan or interact with the target directly.

---

## Tools

### 🔎 `domain_explorer.py` — domain → attack surface
Resolves a domain to its IP, then pulls Shodan InternetDB data for that IP: **CPEs**
(software/versions, useful for CVE mapping) and **hostnames**. Passive — the intel comes
from Shodan's existing scans, not from you.

```bash
python3 domain_explorer.py -d example.com
```
```
IP Address: 93.184.216.34
CPEs:
  cpe:/a:nginx:nginx
Hostnames:
  example.com
```

### 🌐 `ip_lookup.py` — DNS resolution
Converts a domain name to an IPv4 address with graceful failure handling (`socket`).

### 🛰️ `shodan_internetdb.py` — passive service enumeration
Queries the free **Shodan InternetDB** API for a given IP to list exposed hostnames and
services — the fastest way to see what an IP is advertising to the internet.

### 🕸️ `web_scraper.py` — content harvesting
A `requests` + `BeautifulSoup` scraper that parses structured content from a web page and
writes it to CSV — the core technique behind footprinting and data collection.

## Setup

```bash
pip install -r requirements.txt
```

## The recon workflow these support

1. **Resolve** the target domain to infrastructure (`ip_lookup`)
2. **Enumerate** what that infrastructure exposes, passively (`shodan_internetdb`, `domain_explorer`)
3. **Map CPEs → CVEs** to prioritize where to look next
4. **Harvest** public content for additional context (`web_scraper`)

## What it demonstrates

`Python` · OSINT · passive reconnaissance · attack-surface mapping · **Shodan InternetDB**
API · DNS resolution (`socket`) · `requests` · `BeautifulSoup` · CPE/CVE awareness ·
`argparse`

---

*Part of my B.S. in Cybersecurity coursework at Purdue University Indianapolis.*
