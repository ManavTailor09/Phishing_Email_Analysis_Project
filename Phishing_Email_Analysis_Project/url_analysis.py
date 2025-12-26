import re
from urllib.parse import urlparse

def extract_urls(text):
    return re.findall(r'https?://[^\s]+', text)

def is_ip_based(url):
    return bool(re.match(r'https?://\d+\.\d+\.\d+\.\d+', url))

def is_shortened(url):
    shorteners = ["bit.ly", "tinyurl", "goo.gl", "t.co"]
    return any(s in url for s in shorteners)

def analyze_urls(email_text):
    urls = extract_urls(email_text)

    print("\n========== URL ANALYSIS ==========")

    if not urls:
        print("No URLs found")
        return

    for url in urls:
        print("\nURL:", url)
        if is_ip_based(url):
            print("⚠ IP-based URL detected")
        if is_shortened(url):
            print("⚠ Shortened URL detected")
        else:
            print("Looks normal")

if __name__ == "__main__":
    with open("emails/sample.eml", "r", errors="ignore") as f:
        analyze_urls(f.read())
