import argparse
import sys
import time
import requests

parser = argparse.ArgumentParser(description="Menunggu service gateway siap menerima request.")
parser.add_argument("--url", default="http://localhost:8090/api/status")
parser.add_argument("--timeout", type=int, default=90)
parser.add_argument("--interval", type=int, default=3)
args = parser.parse_args()

deadline = time.time() + args.timeout
print(f"Menunggu service siap: {args.url}")
while time.time() < deadline:
    try:
        response = requests.get(args.url, timeout=5)
        if response.status_code == 200:
            print("Service sudah siap.")
            sys.exit(0)
        print(f"Status masih {response.status_code}, menunggu...")
    except Exception as exc:
        print(f"Belum siap: {exc}")
    time.sleep(args.interval)

print("Timeout: service belum siap.")
sys.exit(1)
