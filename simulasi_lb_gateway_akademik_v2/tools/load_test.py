import argparse
import csv
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests


def hit(index: int, url: str):
    start = time.perf_counter()
    response = requests.get(url, timeout=15)
    elapsed = time.perf_counter() - start
    response.raise_for_status()
    data = response.json()
    return {
        "request": index,
        "node": data.get("node_name"),
        "node_id": data.get("node_id"),
        "role": data.get("service_role"),
        "delay": data.get("processing_delay_seconds"),
        "elapsed": round(elapsed, 4),
        "status": "OK"
    }


def main():
    parser = argparse.ArgumentParser(description="Load test sederhana untuk simulasi Nginx load balancing.")
    parser.add_argument("--scenario", default="Load Balancing Test")
    parser.add_argument("--url", default="http://localhost:8090/api/status")
    parser.add_argument("--count", type=int, default=20)
    parser.add_argument("--concurrency", type=int, default=5)
    parser.add_argument("--csv", default="")
    args = parser.parse_args()

    print(f"\n=== {args.scenario.upper()} ===")
    print(f"URL target    : {args.url}")
    print(f"Jumlah request: {args.count}")
    print(f"Concurrency   : {args.concurrency}\n")

    results = []
    with ThreadPoolExecutor(max_workers=args.concurrency) as executor:
        futures = [executor.submit(hit, i, args.url) for i in range(1, args.count + 1)]
        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception as exc:
                results.append({"request": -1, "node": f"ERROR: {exc}", "node_id": "-", "role": "-", "delay": "-", "elapsed": 0, "status": "ERROR"})

    results.sort(key=lambda item: item["request"])

    for item in results:
        if item["status"] == "OK":
            print(f"Request {item['request']:02d} -> {item['node']:<24} | {item['role']:<18} | delay {item['delay']}s | total {item['elapsed']}s")
        else:
            print(item["node"])

    counter = Counter(item["node"] for item in results if item["status"] == "OK")
    print("\n=== DISTRIBUSI REQUEST ===")
    for node, total in sorted(counter.items()):
        print(f"{node}: {total} request")

    if args.csv:
        path = Path(args.csv)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=["request", "node", "node_id", "role", "delay", "elapsed", "status"])
            writer.writeheader()
            writer.writerows(results)
        print(f"\nCSV tersimpan: {path}")


if __name__ == "__main__":
    main()
