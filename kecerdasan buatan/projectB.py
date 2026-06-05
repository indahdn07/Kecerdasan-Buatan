import random

# daftar kota dan matriks jarak (dalam km)
list_kota = ['Jakarta', 'Bandung', 'Surabaya', 'Yogyakarta', 'Semarang', 'Malang']
jml_kota = len(list_kota)

matriks_jarak = [
    # JKT  BDG  SBY  YOG  SMG  MLG
    [0, 120, 780, 560, 450, 860],  # JKT
    [120, 0, 700, 440, 360, 780],  # BDG
    [780, 700, 0, 330, 310, 90],   # SBY
    [560, 440, 330, 0, 120, 330],  # YOG
    [450, 360, 310, 120, 0, 350],  # SMG
    [860, 780, 90, 330, 350, 0]    # MLG
]

# fungsi untuk menghitung total jarak rute
def hitung_jarak(rute):
    total = 0
    for i in range(jml_kota - 1):
        total += matriks_jarak[rute[i]][rute[i+1]]
    total += matriks_jarak[rute[-1]][rute[0]] # balik lagi ke kota awal
    return total

# fungsi fitness (1 / total jarak)
def hitung_fitness(rute):
    return 1 / hitung_jarak(rute)

# inisialisasi buat satu rute acak
def buat_individu():
    rute = list(range(jml_kota))
    random.shuffle(rute)
    return rute

# seleksi pake roulette wheel
def seleksi_roulette(populasi):
    list_fitness = [hitung_fitness(ind) for ind in populasi]
    total_fit = sum(list_fitness)
    
    prob_kumulatif = []
    cumsum = 0
    for fit in list_fitness:
        cumsum += fit / total_fit
        prob_kumulatif.append(cumsum)
        
    r = random.random()
    for i, c in enumerate(prob_kumulatif):
        if r <= c:
            return populasi[i]
    return populasi[-1]

# crossover pake metode OX (Order Crossover)
def crossover_ox(p1, p2):
    size = len(p1)
    # ambil 2 titik potong acak terus diurutkan
    titik = random.sample(range(size), 2)
    a, b = min(titik), max(titik)
    
    anak = [-1] * size
    anak[a:b+1] = p1[a:b+1] # salin bagian dari parent 1
    
    # sisa elemen dari parent 2 yang belum ada di anak
    sisa = [x for x in p2 if x not in anak]
    
    idx = 0
    for i in range(size):
        if anak[i] == -1:
            anak[i] = sisa[idx]
            idx += 1
    return anak

# mutasi swap (tukar posisi gen)
def mutasi_swap(individu, rate=0.02):
    if random.random() < rate:
        i, j = random.sample(range(len(individu)), 2)
        individu[i], individu[j] = individu[j], individu[i]
    return individu

# program utama algoritma genetika
def running_ga(pop_size=20, gen=100):
    # bikin populasi awal
    populasi = [buat_individu() for _ in range(pop_size)]
    
    rute_terbaik = min(populasi, key=hitung_jarak)
    jarak_terbaik = hitung_jarak(rute_terbaik)
    
    print("=== PROGRAM GA - TSP ===")
    print(f"Daftar Kota: {list_kota}\n")
    
    for g in range(gen):
        # urutkan populasi dari yang jaraknya paling pendek
        pop_sorted = sorted(populasi, key=hitung_jarak)
        
        # elitism: amankan 2 individu terbaik langsung ke generasi baru
        new_pop = [pop_sorted[0][:], pop_sorted[1][:]]
        
        while len(new_pop) < pop_size:
            p1 = seleksi_roulette(populasi)
            p2 = seleksi_roulette(populasi)
            
            anak = crossover_ox(p1, p2)
            anak_mutasi = mutasi_swap(anak)
            new_pop.append(anak_mutasi)
            
        populasi = new_pop
        current_best = min(populasi, key=hitung_jarak)
        current_dist = hitung_jarak(current_best)
        
        if current_dist < jarak_terbaik:
            jarak_terbaik = current_dist
            rute_terbaik = current_best[:]
            
        if (g + 1) % 10 == 0:
            print(f"Generasi {g+1}: Jarak Terbaik = {jarak_terbaik} km")
            
    print("\n=== HASIL AKHIR ===")
    rute_nama = [list_kota[i] for i in rute_terbaik]
    print(" -> ".join(rute_nama) + f" -> {list_kota[rute_terbaik[0]]}")
    print(f"Total Jarak Terpendek: {jarak_terbaik} km")

# jalankan program
running_ga()