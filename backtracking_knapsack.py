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

film = film[:25] # Dibatasi menjadi 25 film pertama dalam dataset, karena runtime terlalu lama
durasi = durasi[:25]
score = score[:25]

n = len(film)

best_score = 0
best_durasi = 0
best_pilihan = []

def backtrack(index, total_durasi, total_score, pilihan):
    global best_score, best_durasi, best_pilihan

    if total_durasi > kapasitas:
        return

    if total_score > best_score:
        best_score = total_score
        best_durasi = total_durasi
        best_pilihan = pilihan[:]

    if index == n:
        return

    if total_durasi + durasi[index] <= kapasitas:
        pilihan.append(index)
        backtrack(index + 1, total_durasi + durasi[index], total_score + score[index], pilihan)
        pilihan.pop()

    backtrack(index + 1, total_durasi, total_score, pilihan)

mulai = time.time()

backtrack(0, 0, 0, [])

selesai = time.time()

print("HASIL BACKTRACKING")
print("=" * 40)

for i in best_pilihan:
    print(f"{film[i]} - {durasi[i]} menit - score {score[i]}")

print("=" * 40)
print("Jumlah film terpilih :", len(best_pilihan))
print("Total durasi         :", best_durasi, "menit")
print("Total cultural score :", best_score)
print("Waktu eksekusi       :", selesai - mulai, "detik")