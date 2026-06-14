import random 
pilihan = ["batu", "gunting", "kertas"]
print("=== GAME BATU GUNTING KERTAS ===")
print("Kamu punya 3 kesempatan bermain!\n")

for ronde in range(1, 4):
    print(f"Ronde {ronde}")
    komputer = random.choice(pilihan)
    pemain = input("Pilih batu, gunting, atau kertas: ").lower()
    print("Komputer memilih:", komputer)
    if pemain == komputer:
        print("Seri!")
    elif (
        (pemain == "batu" and komputer == "gunting") or
        (pemain == "gunting" and komputer == "kertas") or
        (pemain == "kertas" and komputer == "batu")
    ):
        print("Kamu menang!")
    else:
        print("Kamu kalah!")
        print("-" *20)
        
print("Game selesai! Terima kasih sudah bermain.")