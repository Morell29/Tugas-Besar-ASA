import csv
import time
import random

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

jumlah_populasi = 100
jumlah_generasi = 300
peluang_mutasi = 0.03

def hitung_total(kromosom):
    total_durasi = 0
    total_score = 0

    for i in range(n):
        if kromosom[i] == 1:
            total_durasi += durasi[i]
            total_score += score[i]

    return total_durasi, total_score

def perbaiki_kromosom(kromosom):
    total_durasi, total_score = hitung_total(kromosom)

    while total_durasi > kapasitas:
        indeks_terpilih = []

        for i in range(n):
            if kromosom[i] == 1:
                indeks_terpilih.append(i)

        hapus = random.choice(indeks_terpilih)
        kromosom[hapus] = 0

        total_durasi, total_score = hitung_total(kromosom)

    return kromosom

def hitung_fitness(kromosom):
    total_durasi, total_score = hitung_total(kromosom)

    if total_durasi > kapasitas:
        return 0

    return total_score

def buat_kromosom():
    kromosom = [random.randint(0, 1) for _ in range(n)]
    kromosom = perbaiki_kromosom(kromosom)
    return kromosom

def seleksi(populasi):
    calon1 = random.choice(populasi)
    calon2 = random.choice(populasi)

    if hitung_fitness(calon1) > hitung_fitness(calon2):
        return calon1[:]
    else:
        return calon2[:]

def crossover(induk1, induk2):
    titik = random.randint(1, n - 2)

    anak1 = induk1[:titik] + induk2[titik:]
    anak2 = induk2[:titik] + induk1[titik:]

    anak1 = perbaiki_kromosom(anak1)
    anak2 = perbaiki_kromosom(anak2)

    return anak1, anak2

def mutasi(kromosom):
    for i in range(n):
        if random.random() < peluang_mutasi:
            if kromosom[i] == 1:
                kromosom[i] = 0
            else:
                kromosom[i] = 1

    kromosom = perbaiki_kromosom(kromosom)
    return kromosom

mulai = time.time()

populasi = []

for _ in range(jumlah_populasi):
    populasi.append(buat_kromosom())

for generasi in range(jumlah_generasi):
    populasi = sorted(populasi, key=hitung_fitness, reverse=True)

    populasi_baru = []

    populasi_baru.append(populasi[0][:])
    populasi_baru.append(populasi[1][:])

    while len(populasi_baru) < jumlah_populasi:
        induk1 = seleksi(populasi)
        induk2 = seleksi(populasi)

        anak1, anak2 = crossover(induk1, induk2)

        anak1 = mutasi(anak1)
        anak2 = mutasi(anak2)

        populasi_baru.append(anak1)

        if len(populasi_baru) < jumlah_populasi:
            populasi_baru.append(anak2)

    populasi = populasi_baru

populasi = sorted(populasi, key=hitung_fitness, reverse=True)
solusi_terbaik = populasi[0]

selesai = time.time()

film_terpilih = []
total_durasi = 0
total_score = 0

for i in range(n):
    if solusi_terbaik[i] == 1:
        film_terpilih.append(i)
        total_durasi += durasi[i]
        total_score += score[i]

print("HASIL GENETIC ALGORITHM")
print("=" * 40)

for i in film_terpilih:
    print(f"{film[i]} - {durasi[i]} menit - score {score[i]}")

print("=" * 40)
print("Jumlah film terpilih :", len(film_terpilih))
print("Total durasi         :", total_durasi, "menit")
print("Total cultural score :", total_score)
print("Waktu eksekusi       :", selesai - mulai, "detik")