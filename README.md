# RentalKu - Sistem Manajemen Rental Kendaraan

Tugas Final Pemrograman Lanjut | Kelompok 6 | Nur Fadhilah Amaliah 60900124048 & Nur Israq Wahyunita 60900124043 | Sistem Informasi, UIN Alauddin Makassar

## 1. Deskripsi Aplikasi
RentalKu adalah aplikasi web untuk mengelola kendaraan, penyewaan, pengembalian, dan laporan pada usaha rental kendaraan.

## 2. Latar Belakang
Pencatatan rental secara manual membuat ketersediaan kendaraan sulit dipantau, unit bisa disewakan melebihi stok, dan biaya sewa rawan salah hitung. RentalKu mencatat data secara terpusat, menolak penyewaan saat unit habis, dan menghitung biaya otomatis.

## 3. Tujuan
1. Mengelola data kendaraan dan penyewaan.
2. Mencegah stok bernilai minus.
3. Menampilkan kondisi rental secara langsung.
4. Menerapkan sepuluh materi praktikum dalam satu aplikasi.

## 4. Fitur Utama
Dashboard, CRUD kendaraan, detail data, penyewaan dan pengembalian, riwayat aktivitas, monitoring real-time, evaluasi kelayakan sewa, laporan, halaman CSR dan SSR, serta konfigurasi melalui `.env`.

## 5. Arsitektur
```
Browser (HTML, CSS, JavaScript)
      | HTTP / WebSocket
Presentation Layer   (backend/presentation, backend/websocket)
      |
Business Logic Layer (backend/business_logic)
      |
Data Access Layer    (backend/data_access, penyimpanan di memori)
```
Data disimpan di memori, sehingga kembali ke data awal (30 kendaraan) setiap server dijalankan ulang.

## 6. Struktur Folder
| Folder / file | Fungsi |
| --- | --- |
| `backend/main.py` | Titik awal aplikasi, middleware audit log |
| `backend/config.py` | Membaca `SECRET_TOKEN` dari `.env` |
| `backend/api` | Model request Pydantic |
| `backend/presentation` | Endpoint API, halaman web, menu terminal |
| `backend/business_logic` | Aturan bisnis dan custom exception |
| `backend/data_access` | Repository |
| `backend/audit_log` | Pencatatan aktivitas |
| `backend/ai_evaluator` | Simulasi evaluator |
| `backend/retry_fallback` | Retry, fallback, log JSON |
| `backend/websocket` | Monitoring real-time |
| `backend/templates` | Template HTML |
| `frontend` | CSS dan JavaScript |
| `java-module` | Modul Java SOLID |
| `logs/application.json` | Log terstruktur (satu JSON per baris) |

## 7. Cara Menjalankan (Windows)
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn backend.main:app --reload
```
Buka http://127.0.0.1:8000 (aplikasi) dan http://127.0.0.1:8000/docs (Swagger UI).

Pengujian lain:
```
python -m backend.presentation.menu
python -m backend.ai_evaluator.demo
python -m backend.retry_fallback.demo
cd java-module\src
javac -d ..\out Main.java
java -cp ..\out Main
```

## 8. Penerapan Sepuluh Materi
| Materi | Penerapan |
| --- | --- |
| 1. Log Tracker | `LogEntry` (namedtuple), `ILogTracker`, `MemoryLogTracker` dengan `Counter`, `defaultdict(list)`, `set` |
| 2. SRP, OCP, LSP | `RentalProcessor`, `ReportPrinter`, `FileStorage`; `ITaxCalculator` dengan `MemberTax`, `CorporateTax`, `WeekendTax` |
| 3. Lima prinsip SOLID | Ditambah `IReportGenerator`, `IDataExporter` (ISP) dan `INotificationService` dengan constructor injection (DIP) |
| 4. Git dan environment | Branch `feat/audit-log`, merge `--no-ff`, tag `v1.0.0`, `.env.example`, `.gitignore` |
| 5. Arsitektur berlapis | Presentation, business logic, data access; `InvalidStockError` |
| 6. REST API | FastAPI, Pydantic, token UUID, status 201/200/422 |
| 7. AI Evaluator | `GradingSummary`, `IAIEvaluator`, `MockAIEvaluator`, `EvaluationService` |
| 8. Retry dan fallback | 1 percobaan + 3 retry (jeda 1, 2, 4 detik), `FallbackEvaluator`, log JSON |
| 9. WebSocket | Pengguna online, timestamp, server push tiap 5 detik |
| 10. CSR dan SSR | `/csr` dan `/ssr` dengan data yang sama, audit Lighthouse |

Catatan Materi 9: `setInterval` adalah fungsi JavaScript. Karena backend memakai Python, server push dibuat dengan loop `asyncio` dan `await asyncio.sleep(5)`.

## 9. Dokumentasi API
| Method | Endpoint | Fungsi | Status berhasil |
| --- | --- | --- | --- |
| GET | `/api/kendaraan` | Daftar kendaraan | 200 |
| POST | `/api/kendaraan` | Tambah kendaraan | 201 |
| GET | `/api/kendaraan/{id_kendaraan}` | Detail kendaraan | 200 |
| PUT | `/api/kendaraan/{id_kendaraan}` | Ubah kendaraan | 200 |
| DELETE | `/api/kendaraan/{id_kendaraan}` | Hapus kendaraan | 200 |
| GET | `/api/penyewaan` | Daftar penyewaan | 200 |
| POST | `/api/penyewaan` | Sewa kendaraan | 201 |
| GET | `/api/penyewaan/{id_sewa}` | Detail dan evaluasi | 200 |
| POST | `/api/penyewaan/{id_sewa}/kembali` | Pengembalian | 200 |
| GET | `/api/laporan` | Ringkasan data | 200 |
| GET | `/api/riwayat` | Riwayat aktivitas | 200 |
| GET | `/api/status` | Status konfigurasi | 200 |
| GET | `/api/uji-error` | Simulasi error untuk pengujian | (selalu 500) |
| WebSocket | `/ws/monitor` | Monitoring real-time | - |

Contoh request `POST /api/penyewaan`:
```json
{"id_kendaraan": 1, "nama": "Andi", "nik": "1234567890123456", "lama_hari": 2}
```
Kode error: 400 (melanggar aturan data), 404 (tidak ditemukan), 409 (unit tidak cukup), 422 (format data tidak valid).

## 10. Dokumentasi Pengujian
| Pengujian | Hasil |
| --- | --- |
| Log Tracker | Status 200, 201, 404, 500, endpoint, dan IP unik tercatat |
| Nama kendaraan "Ab" | Ditolak, `InvalidNameError` |
| Sewa saat unit habis | Ditolak, `InvalidStockError` (409) |
| Request valid | 201 dengan token UUID |
| `lama_hari` = 0 | 422 |
| Evaluator normal / pengganti | Grade A / Grade C |
| Skor 1.5 | Ditolak Pydantic |
| Gagal sementara | Berhasil pada percobaan ke-3 |
| Gagal terus | Fallback aktif, hasil bertanda `[FALLBACK]` |
| WebSocket dua klien | Online 2, pesan tampil di keduanya |
| CSR gagal (`/csr?gagal=1`) | Pesan error tampil |
| Java SOLID | Seluruh bagian berjalan, nota tersimpan di `java-module/out/nota.txt` |

### Bukti Pengujian
![Nama ditolak](docs/screenshots/uji-nama.png)
![Swagger 422](docs/screenshots/swagger-422.png)
![AI Evaluator](docs/screenshots/ai-evaluator.png)
![Retry dan fallback](docs/screenshots/retry.png)
![Log JSON](docs/screenshots/log-json.png)
![Java SOLID](docs/screenshots/java.png)
![CSR gagal](docs/screenshots/csr-gagal.png)
![Environment](docs/screenshots/env-example.png)

## 11. Git dan Riwayat Commit
Repository: https://github.com/nurfamliah/rentalku

1. `chore: setup proyek`
2. `feat: arsitektur berlapis dan error handling`
3. `feat: REST API FastAPI dan validasi Pydantic`
4. `feat: audit log` (branch `feat/audit-log`)
5. `merge: fitur audit log` (`--no-ff`, tag `v1.0.0`)
6. `feat: AI evaluator dengan Pydantic`
7. `feat: retry, exponential backoff, dan fallback`
8. `feat: monitoring real-time dengan WebSocket`
9. `feat: antarmuka web, CSR, dan SSR`
10. `feat: modul Java dengan lima prinsip SOLID`
11. `style: tampilan neo-brutalism, responsif, dan sidebar`
12. `fix: jumlah pengguna online di monitoring`
13. `fix: pesan error validasi berbahasa Indonesia`
14. `chore: ganti data contoh dengan nama kendaraan asli`
15. `docs: screenshot bukti pengujian`

![Riwayat Git](docs/screenshots/git-log.png)

## 12. Screenshot Antarmuka
![Dashboard](docs/screenshots/dashboard.png)
![Kendaraan](docs/screenshots/kendaraan.png)
![Penyewaan](docs/screenshots/penyewaan.png)
![Riwayat](docs/screenshots/riwayat.png)
![Monitoring](docs/screenshots/monitoring.png)
![Laporan](docs/screenshots/laporan.png)
![Swagger](docs/screenshots/swagger.png)

## 13. Hasil Lighthouse
Pengaturan: Lighthouse, mode Navigation, Mobile, kategori Performance, Slow 4G. "Slow 4G" adalah nama baru dari preset "Fast 3G".

| Metrik | CSR | SSR |
| --- | --- | --- |
| First Contentful Paint (FCP) | 1.0 s | 0.9 s |
| Largest Contentful Paint (LCP) | 1.0 s | 0.9 s |
| Total Blocking Time (TBT) | 100 ms | 0 ms |
| Cumulative Layout Shift (CLS) | 0 | 0 |

![Lighthouse CSR](docs/screenshots/lighthouse-csr.png)
![Lighthouse SSR](docs/screenshots/lighthouse-ssr.png)

**Analisis:** SSR lebih cepat 0,1 detik pada FCP dan LCP karena data sudah ada di dalam HTML yang dikirim server. Pada CSR, browser harus memuat JavaScript lalu mengambil data dari API sebelum tabel tampil. Kerja JavaScript itu juga terlihat pada TBT, yaitu 100 ms pada CSR dan 0 ms pada SSR. Selisihnya kecil karena aplikasi dijalankan di komputer lokal dan datanya hanya 30 kendaraan.

## 14. Kesimpulan
Sepuluh materi praktikum berhasil diterapkan dalam satu aplikasi rental kendaraan. Pemisahan lapisan dan penggunaan interface membuat komponen dapat diganti tanpa mengubah logika utama. Keterbatasan saat ini: data masih disimpan di memori, evaluator dan notifikasi masih simulasi, dan belum ada login. Pengembangan berikutnya dapat menambahkan database dan autentikasi.
