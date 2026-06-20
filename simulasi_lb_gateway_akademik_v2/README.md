# Simulasi Load Balancing Versi 2 - Academic Service Gateway

Project ini adalah versi berbeda dari simulasi load balancing. Topik tugas tetap sama, yaitu membandingkan algoritma **Round Robin** dan **Least Connections**, tetapi isi simulasi dibuat berbeda dengan tema **Academic Service Gateway**.

## Perbedaan dari versi sebelumnya

- Tema aplikasi berbeda: layanan akademik kampus, bukan monitor server biasa.
- Backend memakai image build sendiri melalui `Dockerfile.backend`, sehingga tidak perlu `pip install flask` setiap container start.
- Endpoint pengujian memakai JSON API `/api/status` agar hasil terminal lebih rapi.
- Port aplikasi memakai `8090`.
- Ada script `wait_ready.py` untuk mencegah error 502 saat backend belum siap.

## Skenario

1. I4 + Round Robin = 4 backend akademik dengan algoritma Round Robin.
2. I4 + Least Connections = 4 backend akademik dengan algoritma Least Connections.
3. I7 + Round Robin = 7 backend akademik dengan algoritma Round Robin.
4. I7 + Least Connections = 7 backend akademik dengan algoritma Least Connections.

## Cara menjalankan satu skenario

### I4 Round Robin

```bash
docker compose -f compose/i4_round_robin.yml up -d --build
python tools/wait_ready.py
python tools/load_test.py --scenario "I4 Round Robin" --count 16 --concurrency 1
```

### I4 Least Connections

```bash
docker compose -f compose/i4_least_connections.yml up -d --build
python tools/wait_ready.py
python tools/load_test.py --scenario "I4 Least Connections" --count 24 --concurrency 12
```

### I7 Round Robin

```bash
docker compose -f compose/i7_round_robin.yml up -d --build
python tools/wait_ready.py
python tools/load_test.py --scenario "I7 Round Robin" --count 21 --concurrency 1
```

### I7 Least Connections

```bash
docker compose -f compose/i7_least_connections.yml up -d --build
python tools/wait_ready.py
python tools/load_test.py --scenario "I7 Least Connections" --count 35 --concurrency 14
```

## Cara menjalankan semua skenario otomatis

```bash
python run_all_tests.py
```

## Akses browser

```text
http://localhost:8090
```

Pada GitHub Codespaces, gunakan port forwarding untuk port `8090`.

## Screenshot untuk laporan

Ambil screenshot dari:

1. Browser `http://localhost:8090` untuk tampilan node aktif.
2. Terminal hasil `tools/load_test.py` untuk bukti distribusi request.
3. Source code dari file `compose/*.yml`, `nginx/*.conf`, `backend/server.py`, dan `tools/load_test.py`.
