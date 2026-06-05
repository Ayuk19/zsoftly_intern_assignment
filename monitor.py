import json
import requests
import time
import sys

with open("websites.json", "r") as file:
    websites = json.load(file)

unhealthy_found = False

print("\nSITE HEALTH REPORT\n")

for site in websites:
    name = site["name"]
    url = site["url"]

    start = time.time()

    try:
        response = requests.get(url, timeout=5)
        response_time = round((time.time() - start) * 1000)
        status_code = response.status_code

        if status_code < 400:
            status = "HEALTHY"
        else:
            status = "UNHEALTHY"
            unhealthy_found = True

        print(f"{name} | {url} | {status} | {status_code} | {response_time}ms")

    except Exception as e:
        response_time = round((time.time() - start) * 1000)
        status = "UNHEALTHY"
        unhealthy_found = True

        print(f"{name} | {url} | {status} | ERROR: {e} | {response_time}ms")

if unhealthy_found:
    sys.exit(1)
else:
    sys.exit(0)
