import tkinter as tk
from tkinter import messagebox

def simpan_data():
    data = {
        "Nama Lengkap": entry_nama.get(),
        "Tanggal Lahir": entry_tgl.get(),
        "Asal Sekolah": entry_asal.get(),
        "NISN": entry_nisn.get(),
        "Nama Ayah": entry_ayah.get(),
        "Nama Ibu": entry_ibu.get(),
        "Nomor Telepon / HP": entry_telp.get(),
        "Alamat": text_alamat.get("1.0", tk.END).strip()
    }
    
    print("Data yang disimpan:")
    for k, v in data.items():
        print(f"{k}: {v}")
    
    messagebox.showinfo("Info", "Data berhasil disimpan!")

def hapus_data():
    entry_nama.delete(0, tk.END)
    entry_tgl.delete(0, tk.END)
    entry_asal.delete(0, tk.END)
    entry_nisn.delete(0, tk.END)
    entry_ayah.delete(0, tk.END)
    entry_ibu.delete(0, tk.END)
    entry_telp.delete(0, tk.END)
    text_alamat.delete("1.0", tk.END)

root = tk.Tk()
root.title("DATA SISWA BARU")
root.geometry("400x550")

judul = tk.Label(root, text="DATA SISWA BARU", font=("Arial", 16, "bold"), bg="#b3ecff")
judul.pack(fill=tk.X, pady=10)

frame = tk.Frame(root)
frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

def buat_label_entry(parent, teks):
    label = tk.Label(parent, text=teks, anchor="w")
    label.pack(fill=tk.X, pady=(5, 0))
    entry = tk.Entry(parent)
    entry.pack(fill=tk.X, pady=(0, 5))
    return entry

entry_nama = buat_label_entry(frame, "Nama Lengkap")
entry_tgl = buat_label_entry(frame, "Tanggal Lahir")
entry_asal = buat_label_entry(frame, "Asal Sekolah")
entry_nisn = buat_label_entry(frame, "NISN")
entry_ayah = buat_label_entry(frame, "Nama Ayah")
entry_ibu = buat_label_entry(frame, "Nama Ibu")
entry_telp = buat_label_entry(frame, "Nomor Telepon / HP")

label_alamat = tk.Label(frame, text="Alamat", anchor="w")
label_alamat.pack(fill=tk.X, pady=(5, 0))
text_alamat = tk.Text(frame, height=5)
text_alamat.pack(fill=tk.BOTH, pady=(0, 5), expand=True)

frame_tombol = tk.Frame(root, bg="#b3ecff")
frame_tombol.pack(fill=tk.X, pady=10)

btn_hapus = tk.Button(frame_tombol, text="Hapus", bg="#e07b7b", fg="white", width=10, command=hapus_data)
btn_hapus.pack(side=tk.RIGHT, padx=10, pady=10)

btn_simpan = tk.Button(frame_tombol, text="Simpan", bg="#e07b7b", fg="white", width=10, command=simpan_data)
btn_simpan.pack(side=tk.RIGHT, padx=10, pady=10)

root.mainloop()
