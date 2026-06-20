import subprocess
import sys
import time
from pathlib import Path

SCENARIOS = [
    ("I4 Round Robin", "compose/i4_round_robin.yml", ["--count", "16", "--concurrency", "1", "--csv", "results/i4_round_robin.csv"]),
    ("I4 Least Connections", "compose/i4_least_connections.yml", ["--count", "24", "--concurrency", "12", "--csv", "results/i4_least_connections.csv"]),
    ("I7 Round Robin", "compose/i7_round_robin.yml", ["--count", "21", "--concurrency", "1", "--csv", "results/i7_round_robin.csv"]),
    ("I7 Least Connections", "compose/i7_least_connections.yml", ["--count", "35", "--concurrency", "14", "--csv", "results/i7_least_connections.csv"]),
]

COMPOSES = [item[1] for item in SCENARIOS]


def run(command, check=False):
    print(">", " ".join(command))
    return subprocess.run(command, check=check)


def stop_all():
    for compose in COMPOSES:
        run(["docker", "compose", "-f", compose, "down"])


def main():
    Path("results").mkdir(exist_ok=True)
    for scenario, compose, args in SCENARIOS:
        print("\n" + "=" * 72)
        print(scenario)
        print("=" * 72)
        stop_all()
        run(["docker", "compose", "-f", compose, "up", "-d", "--build"], check=True)
        run([sys.executable, "tools/wait_ready.py"], check=True)
        run([sys.executable, "tools/load_test.py", "--scenario", scenario, *args], check=True)
        time.sleep(2)
    stop_all()
    print("\nSelesai. Hasil CSV berada pada folder results.")


if __name__ == "__main__":
    main()
