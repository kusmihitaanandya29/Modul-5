import tkinter as tk
from tkinter import messagebox

class KonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu Celsius ke Fahrenheit")
        self.root.geometry("350x250")

        # Label Instruksi
        self.label_instruksi = tk.Label(root, text="Masukkan suhu dalam Celsius:", font=("Arial", 10))
        self.label_instruksi.pack(pady=10)

        # Entry Input
        self.entry_celsius = tk.Entry(root, width=20, font=("Arial", 12))
        self.entry_celsius.pack(pady=5)

        # Button Konversi
        self.btn_konversi = tk.Button(root, text="Konversi", command=self.hitung_konversi, bg="lightblue")
        self.btn_konversi.pack(pady=5)

        # Label Hasil
        self.label_hasil = tk.Label(root, text="Hasil: -", font=("Arial", 12, "bold"))
        self.label_hasil.pack(pady=10)

        # Button Reset
        self.btn_reset = tk.Button(root, text="Reset", command=self.reset_input)
        self.btn_reset.pack(pady=5)

    def hitung_konversi(self):
        # c. Validasi Input
        try:
            # Mengambil nilai dari entry dan mengubahnya ke float
            celsius = float(self.entry_celsius.get())
            # Rumus konversi: (C * 9/5) + 32
            fahrenheit = (celsius * 9/5) + 32
            self.label_hasil.config(text=f"Hasil: {fahrenheit:.2f} °F")
        except ValueError:
            # Menampilkan pesan error jika input bukan angka
            messagebox.showerror("Error Validasi", "Harap masukkan angka yang valid!")
            self.reset_input()

    def reset_input(self):
        # Menghapus isi entry dan mereset label
        self.entry_celsius.delete(0, tk.END)
        self.label_hasil.config(text="Hasil: -")

if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhu(root)
    root.mainloop() # Menjaga jendela tetap berjalan