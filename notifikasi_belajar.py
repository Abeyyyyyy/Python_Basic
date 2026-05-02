import time

materi_data = {
    "1": {
        "title": "Basic Syntax",
        "desc": "Basic Syntax adalah aturan dasar dalam penulisan kode Python, seperti keharusan menggunakan indentasi (spasi/tab) yang konsisten dan pemisah baris baru.",
        "code": "print('Hello, World!')\nif True:\n    print('Indentasi sangat penting di Python')"
    },
    "2": {
        "title": "Variables and Data Types",
        "desc": "Variabel digunakan untuk menyimpan data. Data type adalah jenis dari data tersebut (misal: Integer, Float, String, Boolean).",
        "code": "nama = 'Budi'  # String\numur = 20      # Integer\ntinggi = 1.75  # Float\nis_student = True # Boolean"
    },
    "3": {
        "title": "Operators",
        "desc": "Operator adalah simbol khusus yang digunakan untuk melakukan operasi aritmatika atau logika pada variabel dan nilai (misal: +, -, *, /, ==, and, or).",
        "code": "a = 10\nb = 5\nprint(a + b)  # Penjumlahan: 15\nprint(a > b)  # Perbandingan: True"
    },
    "4": {
        "title": "Working with Strings",
        "desc": "String adalah tipe data teks yang diapit tanda kutip. Python memiliki banyak metode bawaan untuk memanipulasi teks string.",
        "code": "teks = 'Halo Dunia'\nprint(teks.upper())  # Output: HALO DUNIA\nprint(teks.replace('Dunia', 'Python')) # Output: Halo Python"
    },
    "5": {
        "title": "Conditionals",
        "desc": "Conditionals (pengkondisian) digunakan untuk mengambil keputusan atau menjalankan kode tertentu berdasarkan apakah kondisi tersebut True atau False (menggunakan if, elif, else).",
        "code": "nilai = 85\nif nilai >= 80:\n    print('Lulus dengan baik')\nelse:\n    print('Belajar lagi')"
    },
    "6": {
        "title": "Loops",
        "desc": "Loops (perulangan) digunakan untuk mengeksekusi satu blok kode secara berulang kali. Python menggunakan 'for' (untuk iterasi list/range) dan 'while' (berulang selama kondisi True).",
        "code": "for i in range(3):\n    print(f'Perulangan ke-{i}')\n\nx = 0\nwhile x < 2:\n    print(f'Nilai x: {x}')\n    x += 1"
    },
    "7": {
        "title": "Type Casting",
        "desc": "Type Casting adalah proses mengubah tipe data sebuah nilai menjadi tipe data lain, misalnya mengubah dari teks (string) menjadi angka (integer).",
        "code": "angka_str = '100'\nangka_int = int(angka_str)  # Mengubah string jadi integer\nprint(angka_int + 50)       # Output: 150"
    },
    "8": {
        "title": "Exceptions",
        "desc": "Exceptions adalah cara untuk menangani error agar program tidak langsung crash atau berhenti tiba-tiba saat ada kesalahan (menggunakan try dan except).",
        "code": "try:\n    hasil = 10 / 0\nexcept ZeroDivisionError:\n    print('Error: Tidak bisa dibagi dengan nol!')"
    },
    "9": {
        "title": "Functions, Builtin Functions",
        "desc": "Fungsi (function) adalah blok kode yang dapat dipanggil berkali-kali. Builtin functions adalah fungsi-fungsi yang sudah disediakan oleh Python (misal: len(), max(), min()).",
        "code": "def sapa(nama):\n    return f'Halo {nama}!'\n\nprint(sapa('Andi'))\nprint(max(10, 20, 30))  # Output: 30"
    },
    "10": {
        "title": "Lists, Tuples, Sets",
        "desc": "Struktur data bawaan Python:\n- List: Kumpulan data yang berurutan dan isinya BISA diubah (Mutable).\n- Tuple: Kumpulan data yang berurutan namun isinya TIDAK BISA diubah (Immutable).\n- Set: Kumpulan data acak yang unik (tidak boleh ada data kembar).",
        "code": "my_list = [1, 2, 3]\nmy_tuple = (1, 2, 3)\nmy_set = {1, 2, 2, 3}  # Akan otomatis menjadi {1, 2, 3}\n\nmy_list.append(4) # Boleh untuk list\nprint(my_list)"
    },
    "11": {
        "title": "Dictionaries",
        "desc": "Dictionary menyimpan kumpulan data dalam format pasangan key-value (kunci-nilai). Sangat mirip dengan struktur data JSON.",
        "code": "data = {'nama': 'Rudi', 'umur': 25}\nprint(data['nama']) # Mengakses nilai dengan key 'nama'\ndata['pekerjaan'] = 'Programmer' # Menambah data baru"
    }
}

def show_notification():
    print("=" * 55)
    print("  STATUS PEMBELAJARAN: PYTHON BASICS  ".center(55))
    print("=" * 55)
    print("Memverifikasi materi yang telah diselesaikan...\n")
    
    for key, val in materi_data.items():
        time.sleep(0.2)
        print(f"  [v] {val['title']}")
        
    print("\n" + "=" * 55)
    print("  SELAMAT!  ".center(55))
    print("Anda telah berhasil mempelajari semua materi dasar!".center(55))
    print("=" * 55)
    print("\n" + "-" * 55 + "\n")

def interactive_mode():
    while True:
        print("  === MENU REVIEW MATERI ===")
        for key, val in materi_data.items():
            print(f"  {key}. {val['title']}")
        print("  0. Keluar")
        
        print("-" * 55)
        pilihan = input("Pilih nomor materi untuk melihat detail (0-11): ")
        
        if pilihan == '0':
            print("\nTerima kasih! Tetap semangat belajar Python!\n")
            break
        elif pilihan in materi_data:
            materi = materi_data[pilihan]
            print("\n" + "=" * 55)
            print(f"   MATERI: {materi['title'].upper()}")
            print("=" * 55)
            print(f"\n[ PENGERTIAN ]\n{materi['desc']}")
            print("\n[ CONTOH KODE ]")
            print("---")
            print(materi['code'])
            print("---")
            print("=" * 55 + "\n")
            input("Tekan Enter untuk kembali ke menu...")
            print("\n")
        else:
            print("\n-> Pilihan tidak valid, silakan coba lagi.\n")

if __name__ == "__main__":
    show_notification()
    interactive_mode()
