#!/usr/bin/env bash
set -e

echo "Menjalankan skenario: I7 Least Connections"
docker compose -f compose/i4_round_robin.yml down || true
docker compose -f compose/i4_least_connections.yml down || true
docker compose -f compose/i7_round_robin.yml down || true
docker compose -f compose/i7_least_connections.yml down || true

docker compose -f compose/i7_least_connections.yml up -d --build
python tools/wait_ready.py

echo "Skenario I7 Least Connections siap. Buka http://localhost:8090"
