"""
Modul 2: Struktur Data dengan Python
Solusi Lengkap untuk Semua Latihan dan Tugas
"""

print("=" * 60)
print("MODUL 2 - STRUKTUR DATA DENGAN PYTHON")
print("=" * 60)

# ==================== LATIHAN DASAR STRUKTUR DATA ====================

print("\n" + "=" * 40)
print("LATIHAN DASAR STRUKTUR DATA")
print("=" * 40)

# ---------- 3.1 LIST ----------
print("\n--- 3.1 LIST ---")

# Latihan 1: List Bilangan
print("\nLatihan 1: List Bilangan")
angka = [5, 2, 8, 1, 9, 3, 7, 4, 6, 10]
print(f"List awal: {angka}")

# Tambah bilangan baru
angka.append(11)
print(f"Setelah menambah 11: {angka}")

# Hapus bilangan tertentu
angka.remove(3)
print(f"Setelah menghapus 3: {angka}")

# Tampilkan bilangan terbesar dan terkecil
print(f"Bilangan terbesar: {max(angka)}")
print(f"Bilangan terkecil: {min(angka)}")

# Latihan 2: List Nama Mahasiswa
print("\nLatihan 2: List Nama Mahasiswa")
mahasiswa = ["Budi", "Ani", "Caca", "Dedi", "Eka"]
print(f"List nama awal: {mahasiswa}")
mahasiswa.sort()
print(f"List nama setelah diurutkan: {mahasiswa}")

# ---------- 3.2 TUPLE ----------
print("\n\n--- 3.2 TUPLE ---")

# Latihan 1: Koordinat 3D
print("\nLatihan 1: Koordinat 3D")
import math

def hitung_jarak_ke_origin(koordinat):
    """Hitung jarak Euclidean ke titik origin (0,0,0)"""
    x, y, z = koordinat
    return math.sqrt(x**2 + y**2 + z**2)

titik_A = (10, 20, 30)
jarak = hitung_jarak_ke_origin(titik_A)
print(f"Koordinat titik A: {titik_A}")
print(f"Jarak ke titik origin: {jarak:.2f}")

# Latihan 2: Data Tanggal Lahir
print("\nLatihan 2: Data Tanggal Lahir")
def format_tanggal(tanggal_tuple):
    """Format tanggal dari tuple ke format DD/MM/YYYY"""
    hari, bulan, tahun = tanggal_tuple
    return f"{hari:02d}/{bulan:02d}/{tahun}"

tanggal_lahir = (15, 8, 1999)
print(f"Tanggal lahir (tuple): {tanggal_lahir}")
print(f"Format DD/MM/YYYY: {format_tanggal(tanggal_lahir)}")

# ---------- 3.3 SET ----------
print("\n\n--- 3.3 SET ---")

# Latihan 1: Operasi Himpunan Mata Kuliah
print("\nLatihan 1: Mata Kuliah")
semester_ganjil = {"Algoritma", "Struktur Data", "Matematika Diskrit", "Fisika Dasar"}
semester_genap = {"Struktur Data", "Basis Data", "Kalkulus", "Fisika Dasar"}

print(f"Mata kuliah semester ganjil: {semester_ganjil}")
print(f"Mata kuliah semester genap: {semester_genap}")

# Mata kuliah yang hanya ada di semester ganjil
hanya_ganjil = semester_ganjil - semester_genap
print(f"Mata kuliah hanya di semester ganjil: {hanya_ganjil}")

# Irisan mata kuliah
irisan = semester_ganjil.intersection(semester_genap)
print(f"Irisan mata kuliah: {irisan}")

# Latihan 2: Menghapus Duplikat
print("\nLatihan 2: Menghapus Duplikat")
list_duplikat = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5]
set_unik = set(list_duplikat)
print(f"List dengan duplikat: {list_duplikat}")
print(f"Set tanpa duplikat: {set_unik}")

# ---------- 3.4 DICTIONARY ----------
print("\n\n--- 3.4 DICTIONARY ---")

# Latihan 1: Data Mahasiswa
print("\nLatihan 1: Data Mahasiswa")

def tampilkan_mahasiswa_terbaik(data_mahasiswa):
    """Tampilkan mahasiswa dengan IPK tertinggi"""
    mahasiswa_terbaik = max(data_mahasiswa, key=lambda x: x["ipk"])
    print("Mahasiswa dengan IPK tertinggi:")
    print(f"  Nama: {mahasiswa_terbaik['nama']}")
    print(f"  NIM: {mahasiswa_terbaik['nim']}")
    print(f"  IPK: {mahasiswa_terbaik['ipk']}")

# Data mahasiswa
mahasiswa_list = [
    {"nim": "12345", "nama": "Andi", "ipk": 3.75},
    {"nim": "12346", "nama": "Budi", "ipk": 3.90},
    {"nim": "12347", "nama": "Cici", "ipk": 3.65}
]

print("Data mahasiswa:")
for mhs in mahasiswa_list:
    print(f"  {mhs['nama']} (NIM: {mhs['nim']}) - IPK: {mhs['ipk']}")

tampilkan_mahasiswa_terbaik(mahasiswa_list)

# Latihan 2: Nilai Ujian
print("\nLatihan 2: Nilai Ujian")
nilai_mahasiswa = {
    "Andi": [85, 90, 88],
    "Budi": [78, 82, 80],
    "Cici": [92, 95, 91]
}

print("Rata-rata nilai tiap mahasiswa:")
for nama, nilai_list in nilai_mahasiswa.items():
    rata_rata = sum(nilai_list) / len(nilai_list)
    print(f"  {nama}: {nilai_list} → Rata-rata: {rata_rata:.2f}")

# ---------- 3.5 KOMBINASI STRUKTUR DATA ----------
print("\n\n--- 3.5 KOMBINASI STRUKTUR DATA ---")

# Latihan 1: List of Dictionary
print("\nLatihan 1: List of Dictionary")

def cari_mahasiswa_by_nim(data, nim_target):
    """Cari mahasiswa berdasarkan NIM"""
    for mhs in data:
        if mhs["nim"] == nim_target:
            return mhs
    return None

def tampilkan_mahasiswa_by_jurusan(data, jurusan_target):
    """Tampilkan semua nama mahasiswa dari jurusan tertentu"""
    hasil = [mhs["nama"] for mhs in data if mhs["jurusan"] == jurusan_target]
    return hasil

# Data mahasiswa
mahasiswa_jurusan = [
    {"nama": "Andi", "nim": "123", "jurusan": "Informatika"},
    {"nama": "Budi", "nim": "456", "jurusan": "Sipil"},
    {"nama": "Cici", "nim": "789", "jurusan": "Informatika"},
    {"nama": "Dedi", "nim": "101", "jurusan": "Geofisika"}
]

# Cari mahasiswa berdasarkan NIM
nim_cari = "456"
hasil_cari = cari_mahasiswa_by_nim(mahasiswa_jurusan, nim_cari)
print(f"Mahasiswa dengan NIM {nim_cari}: {hasil_cari['nama']} - {hasil_cari['jurusan']}")

# Tampilkan mahasiswa dari jurusan tertentu
jurusan_cari = "Informatika"
hasil_jurusan = tampilkan_mahasiswa_by_jurusan(mahasiswa_jurusan, jurusan_cari)
print(f"Mahasiswa jurusan {jurusan_cari}: {hasil_jurusan}")

# Latihan 2: Dictionary of List
print("\nLatihan 2: Dictionary of List")

def nilai_tertinggi_per_mahasiswa(data_nilai):
    """Tampilkan nilai tertinggi tiap mahasiswa"""
    hasil = {}
    for nama, nilai_list in data_nilai.items():
        hasil[nama] = max(nilai_list)
    return hasil

def rata_rata_semua_nilai(data_nilai):
    """Hitung rata-rata semua nilai"""
    semua_nilai = []
    for nilai_list in data_nilai.values():
        semua_nilai.extend(nilai_list)
    return sum(semua_nilai) / len(semua_nilai) if semua_nilai else 0

# Data nilai
nilai_ujian = {
    "Andi": [85, 90, 88, 92],
    "Budi": [78, 82, 80, 79],
    "Cici": [92, 95, 91, 93]
}

# Nilai tertinggi per mahasiswa
nilai_tertinggi = nilai_tertinggi_per_mahasiswa(nilai_ujian)
print("Nilai tertinggi tiap mahasiswa:")
for nama, nilai in nilai_tertinggi.items():
    print(f"  {nama}: {nilai}")

# Rata-rata semua nilai
rata_semua = rata_rata_semua_nilai(nilai_ujian)
print(f"\nRata-rata semua nilai: {rata_semua:.2f}")

# ==================== TUGAS AKHIR PRAKTIKUM ====================

print("\n\n" + "=" * 50)
print("TUGAS AKHIR PRAKTIKUM")
print("=" * 50)

# ---------- 4.1 SISTEM DATA SURVEY SEISMIK ----------
print("\n\n--- 4.1 SISTEM DATA SURVEY SEISMIK ---")

# Data survey (diperbaiki dari modul)
survey = {
    "Survey_A": [
        {"trace_id": 1, "receiver": "R1", "offset": 100, "QC_flag": "OK"},
        {"trace_id": 2, "receiver": "R2", "offset": 150, "QC_flag": "OK"},
        {"trace_id": 3, "receiver": "R3", "offset": 200, "QC_flag": "BAD"}
    ],
    "Survey_B": [
        {"trace_id": 4, "receiver": "R1", "offset": 120, "QC_flag": "OK"},
        {"trace_id": 5, "receiver": "R4", "offset": 250, "QC_flag": "OK"},
        {"trace_id": 6, "receiver": "R2", "offset": 300, "QC_flag": "BAD"}
    ]
}

# 1. Tampilkan semua trace_id yang memiliki QC_flag = BAD
print("\n1. Trace dengan QC_flag = BAD:")
bad_traces = []
for survey_name, traces in survey.items():
    for trace in traces:
        if trace["QC_flag"] == "BAD":
            bad_traces.append(trace["trace_id"])
            print(f"   Survey: {survey_name}, Trace ID: {trace['trace_id']}")

# 2. Hitung jumlah total trace dari seluruh survey
total_traces = sum(len(traces) for traces in survey.values())
print(f"\n2. Jumlah total trace: {total_traces}")

# 3. Cari survey yang memiliki jumlah trace paling banyak
survey_terbanyak = max(survey.items(), key=lambda x: len(x[1]))
print(f"\n3. Survey dengan trace terbanyak: {survey_terbanyak[0]} ({len(survey_terbanyak[1])} trace)")

# 4. Buat set berisi semua receiver unik
all_receivers = set()
for traces in survey.values():
    for trace in traces:
        all_receivers.add(trace["receiver"])
print(f"\n4. Receiver unik: {sorted(all_receivers)}")

# 5. Buat dictionary baru berisi {"receiver": jumlah_trace}
receiver_count = {}
for traces in survey.values():
    for trace in traces:
        receiver = trace["receiver"]
        receiver_count[receiver] = receiver_count.get(receiver, 0) + 1
print("\n5. Frekuensi receiver:")
for receiver, count in sorted(receiver_count.items()):
    print(f"   {receiver}: {count} trace")

# ---------- 4.2 DATABASE SENSOR ----------
print("\n\n--- 4.2 DATABASE SENSOR ---")

# Data sensor
sensor_data = {
    "Sensor_A": [(1, 0.12), (2, 0.15), (3, 0.30)],
    "Sensor_B": [(1, 0.20), (2, 0.18), (3, 0.25)],
    "Sensor_C": [(1, 0.11), (2, 0.10), (3, 0.40)]
}

print("Data sensor awal:")
for sensor, data in sensor_data.items():
    print(f"  {sensor}: {data}")

# 1. Fungsi cari_amplitudo_maks
def cari_amplitudo_maks(data):
    """Mengembalikan dictionary {sensor: amplitude_maks}"""
    result = {}
    for sensor, readings in data.items():
        max_amplitude = max(reading[1] for reading in readings)
        result[sensor] = max_amplitude
    return result

# 2. Fungsi cari_waktu_amplitudo_maks
def cari_waktu_amplitudo_maks(data):
    """Mengembalikan dictionary {sensor: waktu_amplitudo_maks}"""
    result = {}
    for sensor, readings in data.items():
        # Cari amplitudo maksimum
        max_amplitude = max(readings, key=lambda x: x[1])[1]
        # Cari semua waktu dengan amplitudo maksimum
        waktu_maks = [time for time, amplitude in readings if amplitude == max_amplitude]
        result[sensor] = waktu_maks
    return result

# 3. Gabungkan hasilnya
def gabungkan_hasil_sensor(data):
    """Gabungkan hasil dalam bentuk list of dictionary"""
    amplitudo_maks = cari_amplitudo_maks(data)
    waktu_maks = cari_waktu_amplitudo_maks(data)
    
    hasil_gabungan = []
    for sensor in data.keys():
        hasil_gabungan.append({
            "sensor": sensor,
            "amplitudo_maks": amplitudo_maks[sensor],
            "waktu_amplitudo_maks": waktu_maks[sensor]
        })
    return hasil_gabungan

# Eksekusi
print("\n1. Amplitudo maksimum per sensor:")
amplitudo_maks = cari_amplitudo_maks(sensor_data)
for sensor, amplitude in amplitudo_maks.items():
    print(f"   {sensor}: {amplitude}")

print("\n2. Waktu amplitudo maksimum per sensor:")
waktu_maks = cari_waktu_amplitudo_maks(sensor_data)
for sensor, waktu in waktu_maks.items():
    print(f"   {sensor}: {waktu}")

print("\n3. Laporan gabungan:")
laporan = gabungkan_hasil_sensor(sensor_data)
for item in laporan:
    print(f"   {item}")

# ---------- 4.3 DATA SURVEY GEOFISIKA ----------
print("\n\n--- 4.3 DATA SURVEY GEOFISIKA ---")

# Data survey geofisika (diperbaiki dari modul)
data_survei = {
    "Survey_Alpha": {
        "seismik": [
            {"trace_id": 1, "offset": 120, "QC_flag": "OK"},
            {"trace_id": 2, "offset": 300, "QC_flag": "BAD"}
        ],
        "gravitasi": [
            {"point_id": "G1", "nilai": 9.81},
            {"point_id": "G2", "nilai": 9.75}
        ],
        "magnetik": [
            {"point_id": "M1", "nilai": 48.5},
            {"point_id": "M2", "nilai": 49.0}
        ]
    },
    "Survey_Beta": {
        "seismik": [
            {"trace_id": 3, "offset": 200, "QC_flag": "OK"},
            {"trace_id": 4, "offset": 250, "QC_flag": "OK"}
        ],
        "gravitasi": [
            {"point_id": "G3", "nilai": 9.70},
            {"point_id": "G4", "nilai": 9.65}
        ],
        "magnetik": [
            {"point_id": "M3", "nilai": 50.2},
            {"point_id": "M4", "nilai": 49.8}
        ]
    }
}

# 1. Fungsi QC Data Seismik
def qc_seismik(data, ambang_offset):
    """Menandai trace dengan QC_flag = BAD bila offset > ambang"""
    laporan = {}
    
    for survey_name, survey_data in data.items():
        trace_ok = 0
        trace_bad = 0
        
        # Periksa setiap trace seismik
        for trace in survey_data.get("seismik", []):
            if trace["offset"] > ambang_offset:
                trace["QC_flag"] = "BAD"
                trace_bad += 1
            else:
                trace_ok += 1
        
        laporan[survey_name] = {
            "trace_ok": trace_ok,
            "trace_bad": trace_bad,
            "total": trace_ok + trace_bad
        }
    
    return laporan, data

# 2. Fungsi Statistik Gravitasi
def statistik_gravitasi(data):
    """Menghitung statistik data gravitasi"""
    rata_per_survey = {}
    semua_nilai = []
    
    for survey_name, survey_data in data.items():
        nilai_gravitasi = [point["nilai"] for point in survey_data.get("gravitasi", [])]
        if nilai_gravitasi:
            rata_per_survey[survey_name] = sum(nilai_gravitasi) / len(nilai_gravitasi)
            semua_nilai.extend(nilai_gravitasi)
    
    if semua_nilai:
        statistik = {
            "rata_per_survey": rata_per_survey,
            "terendah": min(semua_nilai),
            "tertinggi": max(semua_nilai),
            "rata_keseluruhan": sum(semua_nilai) / len(semua_nilai)
        }
    else:
        statistik = {}
    
    return statistik

# 3. Fungsi Analisis Magnetik
def analisis_magnetik(data):
    """Analisis data magnetik"""
    semua_nilai = []
    
    for survey_data in data.values():
        nilai_magnetik = [point["nilai"] for point in survey_data.get("magnetik", [])]
        semua_nilai.extend(nilai_magnetik)
    
    nilai_unik = sorted(set(semua_nilai))
    
    return {
        "semua_nilai": semua_nilai,
        "nilai_unik": nilai_unik,
        "jumlah_nilai": len(semua_nilai),
        "jumlah_unik": len(nilai_unik)
    }

# Eksekusi fungsi-fungsi
print("\n1. QC Data Seismik (ambang_offset = 150):")
laporan_qc, data_updated = qc_seismik(data_survei, ambang_offset=150)
for survey, info in laporan_qc.items():
    print(f"   {survey}: OK={info['trace_ok']}, BAD={info['trace_bad']}, Total={info['total']}")

print("\n2. Statistik Gravitasi:")
statistik_grav = statistik_gravitasi(data_survei)
print(f"   Rata-rata per survey:")
for survey, rata in statistik_grav["rata_per_survey"].items():
    print(f"     {survey}: {rata:.3f}")
print(f"   Nilai terendah: {statistik_grav['terendah']:.3f}")
print(f"   Nilai tertinggi: {statistik_grav['tertinggi']:.3f}")
print(f"   Rata-rata keseluruhan: {statistik_grav['rata_keseluruhan']:.3f}")

print("\n3. Analisis Magnetik:")
analisis_mag = analisis_magnetik(data_survei)
print(f"   Jumlah semua nilai: {analisis_mag['jumlah_nilai']}")
print(f"   Jumlah nilai unik: {analisis_mag['jumlah_unik']}")
print(f"   Nilai unik (terurut): {analisis_mag['nilai_unik']}")

# ==================== PENUTUP ====================
print("\n\n" + "=" * 60)
print("PENUTUP")
print("=" * 60)
print("\nMelalui praktikum ini telah dipelajari struktur data Python:")
print("- List: ordered, mutable, bisa duplikasi")
print("- Tuple: ordered, immutable, bisa duplikasi")
print("- Set: unordered, unique elements")
print("- Dictionary: key-value pairs, key unik")
print("\nDengan menggabungkan struktur data, fungsi, dan perulangan,")
print("dapat dirancang solusi komputasi untuk masalah geofisika.")
print("\n" + "=" * 60)
print("MODUL 2 SELESAI")
print("=" * 60)