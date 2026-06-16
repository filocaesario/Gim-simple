import random

pilihan = ["batu", "gunting", "kertas"]
skor_pemain = 0
skor_komputer = 0

print("=== GAME BATU GUNTING KERTAS ===")
print("Kamu punya 3 kesempatan bermain!\n")

for ronde in range(1, 4):
    print(f"--- Ronde {ronde} ---")
    komputer = random.choice(pilihan)
    
    while True:
        pemain = input("Pilih batu, gunting, atau kertas: ").lower()
        if pemain in pilihan:
            break
        print("Pilihan tidak valid. Silakan coba lagi!\n")
        
    print(f"Komputer memilih: {komputer}")
    
    if pemain == komputer:
        print("Hasil: Seri!")
    elif (
        (pemain == "batu" and komputer == "gunting") or
        (pemain == "gunting" and komputer == "kertas") or
        (pemain == "kertas" and komputer == "batu")
    ):
        print("Hasil: Kamu menang!")
        skor_pemain += 1
    else:
        print("Hasil: Kamu kalah!")
        skor_komputer += 1
        
    print("-" * 30, "\n")
        
print("=== HASIL AKHIR ===")
print(f"Skor Kamu: {skor_pemain}")
print(f"Skor Komputer: {skor_komputer}")
if skor_pemain > skor_komputer:
    print("Selamat! Kamu memenangkan permainan!")
elif skor_pemain < skor_komputer:
    print("Sayang sekali, Komputer menang. Coba lagi yuk!")
else:
    print("Permainan berakhir seri!")
    
print("\nGame selesai! Terima kasih sudah bermain.")