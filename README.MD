
## Overview
This script monitors a list of websites and reports their health status, HTTP response code, and response time

## How it works
- The python program reads websites from the file websites.json
- Sends HTTP requests
- Measures the response time
- Detects if sites are healthy or not
- Return exit code 0 or 1
 
## How to run it

Install dependencies:
```bash 
pip install requests

python3 monitor.py

## Files 
websites.json → list of websites to check
monitor.py → main program

output 
The script prints a report showing:

Name
URL
Status (HEALTHY / UNHEALTHY)
HTTP status or error
Response time in milliseconds
