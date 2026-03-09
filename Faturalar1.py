
import tkinter as tk
import csv

def ekle():
    tarih = entry_tarih.get()
    aciklama = entry_aciklama.get()
    tutar = entry_tutar.get()
    faturaKDV = entry_faturaKDV.get() 
    
    
    if tarih and aciklama and tutar and faturaKDV:
        listbox.insert(tk.END, f"{tarih} | {aciklama} | {tutar} TL | KDV: {faturaKDV}%")
        with open("faturalar.csv", "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([tarih, aciklama, tutar, faturaKDV])
           
        #Asagidaki giris kutularini temizle
        entry_tarih.delete(0, tk.END)
        entry_aciklama.delete(0, tk.END)
        entry_tutar.delete(0, tk.END)
        entry_faturaKDV.delete(0, tk.END)

root = tk.Tk()
root.title("Fatura Takip Uygulamasi")

tk.Label(root, text="Tarih:").pack()
entry_tarih = tk.Entry(root)
entry_tarih.pack()

tk.Label(root, text="Aciklama:").pack()
entry_aciklama = tk.Entry(root)
entry_aciklama.pack()

tk.Label(root, text="Tutar:").pack()
entry_tutar = tk.Entry(root)
entry_tutar.pack()

tk.Label(root, text="faturaKDV:(%):").pack()
entry_faturaKDV = tk.Entry(root)
entry_faturaKDV.pack()
btn = tk.Button(root, text="Ekle", command=ekle)
btn.pack(pady=5)

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

root.mainloop()