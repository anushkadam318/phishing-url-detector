
from urllib.parse import urlparse
import re
import ipaddress


def extract_url_features(url):
    """
    Extract numerical features directly from a URL.
    """

    parsed_url = urlparse(url)

    # Extract domain
    domain = parsed_url.hostname or ""

    # Check whether domain is an IP address
    try:
        ipaddress.ip_address(domain)
        is_domain_ip = 1
    except ValueError:
        is_domain_ip = 0

    # Count subdomains
    if is_domain_ip:
        subdomain_count = 0
    else:
        subdomain_count = max(0, len(domain.split(".")) - 2)

    features = {}

    # Basic URL features
    features["URLLength"] = len(url)
    features["DomainLength"] = len(domain)
    features["IsHTTPS"] = int(parsed_url.scheme.lower() == "https")
    features["IsDomainIP"] = is_domain_ip
    features["NoOfSubDomain"] = subdomain_count

    # Character-based features
    features["NoOfDigits"] = sum(char.isdigit() for char in url)
    features["NoOfLetters"] = sum(char.isalpha() for char in url)
    features["NoOfSpecialChars"] = len(re.findall(r"[^a-zA-Z0-9]", url))

    return features
