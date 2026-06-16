import random
import tkinter as tk

class GameBatuGuntingKertas:
    def __init__(self, root):
        self.root = root
        self.root.title("Game Batu Gunting Kertas")
        self.root.geometry("400x450")
        self.root.configure(bg="#2c3e50")
        
        self.pilihan = ["batu", "gunting", "kertas"]
        self.skor_pemain = 0
        self.skor_komputer = 0
        self.ronde = 1
        self.maks_ronde = 3
        
        # Label Judul
        self.lbl_judul = tk.Label(root, text="Batu Gunting Kertas", font=("Helvetica", 18, "bold"), bg="#2c3e50", fg="#ecf0f1")
        self.lbl_judul.pack(pady=15)
        
        # Label Ronde
        self.lbl_ronde = tk.Label(root, text=f"Ronde {self.ronde} dari {self.maks_ronde}", font=("Helvetica", 12), bg="#2c3e50", fg="#f1c40f")
        self.lbl_ronde.pack()
        
        # Label Skor
        self.lbl_skor = tk.Label(root, text="Kamu: 0  |  Komputer: 0", font=("Helvetica", 14), bg="#2c3e50", fg="#2ecc71")
        self.lbl_skor.pack(pady=10)
        
        # Frame untuk Tombol
        self.frame_tombol = tk.Frame(root, bg="#2c3e50")
        self.frame_tombol.pack(pady=20)
        
        # Tombol Pilihan
        self.btn_batu = tk.Button(self.frame_tombol, text="🪨 Batu", font=("Helvetica", 12, "bold"), width=10, bg="#3498db", fg="white", command=lambda: self.mainkan("batu"))
        self.btn_batu.grid(row=0, column=0, padx=5)
        
        self.btn_gunting = tk.Button(self.frame_tombol, text="✂️ Gunting", font=("Helvetica", 12, "bold"), width=10, bg="#e74c3c", fg="white", command=lambda: self.mainkan("gunting"))
        self.btn_gunting.grid(row=0, column=1, padx=5)
        
        self.btn_kertas = tk.Button(self.frame_tombol, text="📄 Kertas", font=("Helvetica", 12, "bold"), width=10, bg="#9b59b6", fg="white", command=lambda: self.mainkan("kertas"))
        self.btn_kertas.grid(row=0, column=2, padx=5)
        
        # Label Hasil Putaran
        self.lbl_hasil = tk.Label(root, text="Silakan pilih untuk mulai!", font=("Helvetica", 12), bg="#2c3e50", fg="#ecf0f1")
        self.lbl_hasil.pack(pady=20)
        
        # Tombol Main Lagi (disembunyikan awalnya)
        self.btn_reset = tk.Button(root, text="🔄 Main Lagi", font=("Helvetica", 12, "bold"), bg="#f39c12", fg="white", command=self.reset_game)
        
    def mainkan(self, pemain):
        if self.ronde > self.maks_ronde:
            return
            
        komputer = random.choice(self.pilihan)
        
        hasil_teks = ""
        if pemain == komputer:
            hasil_teks = "Seri!"
        elif (pemain == "batu" and komputer == "gunting") or \
             (pemain == "gunting" and komputer == "kertas") or \
             (pemain == "kertas" and komputer == "batu"):
            hasil_teks = "Kamu menang ronde ini!"
            self.skor_pemain += 1
        else:
            hasil_teks = "Komputer menang ronde ini!"
            self.skor_komputer += 1
            
        self.lbl_hasil.config(text=f"Komputer memilih: {komputer.capitalize()}\n{hasil_teks}")
        self.lbl_skor.config(text=f"Kamu: {self.skor_pemain}  |  Komputer: {self.skor_komputer}")
        
        if self.ronde == self.maks_ronde:
            self.selesai()
        else:
            self.ronde += 1
            self.lbl_ronde.config(text=f"Ronde {self.ronde} dari {self.maks_ronde}")
            
    def selesai(self):
        self.btn_batu.config(state=tk.DISABLED)
        self.btn_gunting.config(state=tk.DISABLED)
        self.btn_kertas.config(state=tk.DISABLED)
        
        pesan_akhir = ""
        if self.skor_pemain > self.skor_komputer:
            pesan_akhir = "🎉 Selamat! Kamu menang! 🎉"
        elif self.skor_pemain < self.skor_komputer:
            pesan_akhir = "💻 Sayang sekali, Komputer menang. 💻"
        else:
            pesan_akhir = "🤝 Permainan berakhir Seri! 🤝"
            
        self.lbl_hasil.config(text=f"--- GAME SELESAI ---\n{pesan_akhir}")
        self.btn_reset.pack(pady=10)
        
    def reset_game(self):
        self.skor_pemain = 0
        self.skor_komputer = 0
        self.ronde = 1
        
        self.lbl_ronde.config(text=f"Ronde {self.ronde} dari {self.maks_ronde}")
        self.lbl_skor.config(text="Kamu: 0  |  Komputer: 0")
        self.lbl_hasil.config(text="Silakan pilih untuk mulai!")
        
        self.btn_batu.config(state=tk.NORMAL)
        self.btn_gunting.config(state=tk.NORMAL)
        self.btn_kertas.config(state=tk.NORMAL)
        
        self.btn_reset.pack_forget()

if __name__ == "__main__":
    root = tk.Tk()
    app = GameBatuGuntingKertas(root)
    root.mainloop()