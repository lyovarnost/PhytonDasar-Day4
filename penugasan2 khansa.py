import tkinter as tk
from tkinter import messagebox

def hitung_biaya():
    kendaraan = jenis_kendaraan.get()

    try:
        jam = int(entry_jam.get())
        if jam <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Jam harus berupa angka dan lebih dari 0")
        return

    if kendaraan == "Motor":
        tarif = 2000
    else:
        tarif = 5000

    biaya = jam * tarif
    label_hasil.config(text=f"Biaya Parkir: Rp {biaya}")

# Window utama
root = tk.Tk()
root.title("Program Parkir")
root.geometry("300x250")

# Judul
tk.Label(root, text="PROGRAM PARKIR", font=("Arial", 14, "bold")).pack(pady=10)

# Jenis kendaraan
jenis_kendaraan = tk.StringVar(value="Motor")

tk.Label(root, text="Jenis Kendaraan").pack()
tk.Radiobutton(root, text="Motor", variable=jenis_kendaraan, value="Motor").pack()
tk.Radiobutton(root, text="Mobil", variable=jenis_kendaraan, value="Mobil").pack()

# Lama parkir
tk.Label(root, text="Lama Parkir (jam)").pack(pady=5)
entry_jam = tk.Entry(root)
entry_jam.pack()

# Tombol hitung
tk.Button(root, text="Hitung Biaya", command=hitung_biaya).pack(pady=10)

# Hasil
label_hasil = tk.Label(root, text="Biaya Parkir: Rp 0", font=("Arial", 10, "bold"))
label_hasil.pack()

root.mainloop()
