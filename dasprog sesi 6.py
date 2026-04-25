print("=== HASIL TUGAS PEMROGRAMAN SESI 6 ===\n")

# --- 1. KATEGORI USIA ---
usia = 20  # Nilai contoh
if usia <= 12: kategori = "Anak-anak"
elif usia <= 17: kategori = "Remaja"
elif usia <= 59: kategori = "Dewasa"
else: kategori = "Lansia"
print(f"1. Usia {usia} tahun termasuk kategori: {kategori}")

# --- 2. HARGA TIKET TAMAN HIBURAN ---
tiket_usia = [10, 25, 65] # Contoh: Anak, Dewasa, Lansia
total_bayar = 0
for u in tiket_usia:
    if u <= 12: total_bayar += 10000
    elif u <= 17: total_bayar += 15000
    elif u <= 59: total_bayar += 25000
    else: total_bayar += 0
print(f"2. Total harga 3 tiket (usia {tiket_usia}): Rp {total_bayar}")

# --- 3. DISKON RESTORAN ---
harga_makan = 100000
usia_plg = 70
diskon = 0.3 if usia_plg >= 60 else (0.5 if usia_plg <= 12 else 0)
print(f"3. Harga Restoran: Rp {harga_makan * (1-diskon):.0f} (Usia {usia_plg})")

# --- 4. PROGRAM BEASISWA ---
rapor, gaji = 92, 4000000
if rapor >= 90 and gaji < 5000000: hasil = "Beasiswa Penuh"
elif rapor >= 85 and gaji < 8000000: hasil = "Beasiswa 50%"
else: hasil = "Tidak dapat"
print(f"4. Status Beasiswa: {hasil}")

# --- 5. BATASAN USIA STREAMING ---
u_nonton, kat_film = 15, "remaja"
boleh = (kat_film == "su") or (kat_film == "remaja" and u_nonton >= 13) or (kat_film == "dewasa" and u_nonton >= 18)
print(f"5. Boleh nonton film {kat_film} (usia {u_nonton})? {'Ya' if boleh else 'Tidak'}")

# --- 6. DISKON TOKO ---
belanja = 600000
d_toko = 0.2 if belanja >= 500000 else (0.1 if belanja >= 250000 else 0)
print(f"6. Total Toko: Rp {belanja * (1-d_toko):.0f}")

# --- 7. BIAYA PARKIR ---
kendaraan, lama = "mobil", 6
tarif = (5000 if kendaraan == "mobil" else 2000) * lama
if lama > 5: tarif += 10000
print(f"7. Biaya Parkir {kendaraan} ({lama} jam): Rp {tarif}")

# --- 8. TARIF TRANSPORTASI ONLINE ---
jarak = 12
if jarak <= 5: t_trip = jarak * 5000
elif jarak <= 10: t_trip = jarak * 4000
else: t_trip = jarak * 3000
print(f"8. Tarif Online (jarak {jarak}km): Rp {t_trip:.0f}")

# --- 9. PENERIMAAN PROGRAMMER ---
n_code, n_intvw = 85, "A"
st_c = "LOLOS" if n_code > 80 else ("DIPERTIMBANGKAN" if n_code >= 60 else "GAGAL")
st_i = "LOLOS" if n_intvw in ["A", "B"] else "GAGAL"
final = "Selamat Kamu Berhasil" if st_c != "GAGAL" and st_i == "LOLOS" else "Maaf Belum Berhasil"
print(f"9. Hasil Programmer: {final}")

# --- 10. NOMOR PUNGGUNG PERSEGI FC ---
no = 75
pos = []
if no % 2 == 0:
    pos.append("target attacker")
    if 50 <= no <= 100: pos.append("capten team")
else:
    pos.append("defender")
    if no > 90: pos.append("Playmaker")
    if no % 15 == 0: pos.append("keeper")
print(f"10. No Punggung {no} posisi: {', '.join(pos)}")