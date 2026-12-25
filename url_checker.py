from urllib.parse import urlparse

print("=" * 45)
print("       RK CYBER SECURITY")
print("       URL SAFETY CHECKER")
print("=" * 45)

url = input("Enter website URL: ").strip()

if "://" not in url:
    url = "https://" + url

try:
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https"):
        print("Invalid URL protocol.")

    elif not parsed.hostname:
        print("Invalid URL: Website name missing.")

    else:
        print("\nURL:", url)
        print("Domain:", parsed.hostname)

        if parsed.scheme == "https":
            print("HTTPS: Enabled")
        else:
            print("HTTPS: Not enabled")

        if parsed.scheme == "https":
            print("\nResult: Uses encrypted HTTPS connection.")
        else:
            print("\nWarning: Website uses HTTP.")

        print("\nNote: HTTPS does not guarantee a website is safe.")

except ValueError:
    print("Invalid URL.")

print("\nURL check completed.")
