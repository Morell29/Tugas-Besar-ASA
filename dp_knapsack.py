import csv
import time

film = []
durasi = []
score = []

with open("Dataset.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        film.append(row["Film"])
        durasi.append(int(row["Durasi"]))
        score.append(int(row["CulturalScore"]))

kapasitas = 1260
n = len(film)

mulai = time.time()

dp = [[0 for _ in range(kapasitas + 1)] for _ in range(n + 1)]

for i in range(1, n + 1):
    for w in range(kapasitas + 1):
        if durasi[i - 1] <= w:
            pilih = score[i - 1] + dp[i - 1][w - durasi[i - 1]]
            tidak_pilih = dp[i - 1][w]
            dp[i][w] = max(pilih, tidak_pilih)
        else:
            dp[i][w] = dp[i - 1][w]

w = kapasitas
film_terpilih = []

for i in range(n, 0, -1):
    if dp[i][w] != dp[i - 1][w]:
        film_terpilih.append(i - 1)
        w -= durasi[i - 1]

film_terpilih.reverse()

selesai = time.time()

total_durasi = 0
total_score = 0

print("HASIL DYNAMIC PROGRAMMING")
print("=" * 40)

for i in film_terpilih:
    print(f"{film[i]} - {durasi[i]} menit - score {score[i]}")
    total_durasi += durasi[i]
    total_score += score[i]

print("=" * 40)
print("Jumlah film terpilih :", len(film_terpilih))
print("Total durasi         :", total_durasi, "menit")
print("Total cultural score :", total_score)
print("Waktu eksekusi       :", selesai - mulai, "detik")