# Referensi Lengkap API SIMA LAK (`/lak`)

Base URL: `https://sima-ng.bpkp.go.id/lak`

Autentikasi: Cookie sesi SSO (`withCredentials: true` / `credentials: "include"`).

> Catatan: Endpoint di bawah dipetakan langsung dari *build manifest* dan *bundle* JS `/lak`. Untuk payload form yang kompleks, lakukan 1x `GET` pada endpoint detailnya untuk melihat bentuk objek terbaru sebelum `POST`/`PUT`.

---

## 1. Navigasi, Tugas, & Riwayat Penugasan

| Fungsi | Method | Endpoint | Catatan / Payload |
|---|---|---|---|
| Daftar menu aplikasi | `GET` | `/api/menus` | Juga `/api/menus/investigasi`, `/api/menus/laksa` |
| Daftar tugas saya | `GET` | `/api/my-task-lak` | Daftar tugas aktif user |
| Daftar riwayat penugasan | `GET` | `/api/riwayat-penugasan` | Data tabel riwayat penugasan |
| Unduh Excel riwayat penugasan | `POST` | `/api/download-riwayat-penugasan` | Body: filter objek tabel (`T`) |

---

## 2. Distribusi PKPT, Mapping Pelaksana, & Master Data

| Fungsi | Method | Endpoint | Catatan / Payload |
|---|---|---|---|
| Daftar / detail distribusi PKPT | `GET` | `/api/distribusi-pkpt`, `/api/distribusi-pkpt/{id}` | — |
| Ambil data PKPT berdasar ID | `GET` | `/api/distribusi-pkpt-pkptid/{pkptId}` | Untuk autofill saat create distribusi |
| Simpan / ubah distribusi PKPT | `POST` / `PUT` | `/api/distribusi-pkpt/`, `/api/distribusi-pkpt/{id}` | `POST` untuk baru, `PUT` untuk edit |
| Hapus distribusi PKPT | `DELETE` | `/api/distribusi-pkpt/{id}` | — |
| Daftar / detail mapping pelaksana | `GET` | `/api/mapping-pelaksana`, `/api/mapping-pelaksana/{id}` | — |
| Simpan / ubah mapping pelaksana | `POST` / `PUT` | `/api/mapping-pelaksana`, `/api/mapping-pelaksana/{id}` | JSON, `Content-Type: application/json` |
| Hapus mapping pelaksana | `DELETE` | `/api/mapping-pelaksana/{id}` | — |
| Daftar / detail pegawai | `GET` | `/api/data-pegawai`, `/api/data-pegawai/{id}` | Juga `/api/daftar-pegawai/` |
| Tambah / ubah pegawai | `POST` / `PUT` | `/api/data-pegawai`, `/api/data-pegawai/{id}` | — |
| Daftar / detail pihak terkait | `GET` | `/api/pihak-terkait`, `/api/pihak-terkait/{id}` | — |
| Tambah / ubah pihak terkait item | `POST` / `PUT` | `/api/pihak-terkait/item`, `/api/pihak-terkait/item/{id}` | — |
| Hapus pihak terkait | `DELETE` | `/api/pihak-terkait/{id}` | — |

---

## 3. Surat Tugas, Tim, KM 4/5, SA MPP, & Folder GWS

| Fungsi | Method | Endpoint | Catatan / Payload |
|---|---|---|---|
| Daftar / detail pembuatan ST | `GET` | `/api/pembuatan-surat-tugas`, `/api/pembuatan-surat-tugas/{id}` | — |
| Daftar / detail ST | `GET` | `/api/surat-tugas`, `/api/surat-tugas/{id}` | — |
| Verifikasi ST | `GET`/`POST` | `/api/surat-tugas/verify` | — |
| Ubah / kirim Surat Tugas | `PUT` | `/api/surat-tugas/{id}` | Body: data ST (termasuk `isKirim` untuk kirim) |
| Hapus Surat Tugas | `DELETE` | `/api/surat-tugas/{stId}/{subId}` | — |
| Perpanjang Surat Tugas | `POST` | `/api/perpanjang-surat-tugas/{stId}` | — |
| Daftar / detail perubahan ST | `GET` / `PUT` | `/api/perubahan-surat-tugas`, `/api/perubahan-surat-tugas/{id}` | `PUT` mengirim `tagging_pkpt` array angka |
| Daftar ST Carry Over | `GET` | `/api/st-carry-over` | — |
| Tambah anggota tim ST | `POST` | `/api/anggota-tim` | `{ ...data, surat_tugas_id }` |
| Hapus anggota tim ST | `DELETE` | `/api/anggota-tim/{anggotaId}` | — |
| Ambil / simpan KM 4 | `GET` / `POST` | `/api/km4/{stId}`, `/api/km4` | `POST`: `{ ...data, surat_tugas_id }` (buang `jumlah_at`) |
| Tambah item KM 4 | `POST` | `/api/km4/item` | `{ ...data, km4_id }` |
| Hapus item KM 4 | `DELETE` | `/api/km4/item/{itemId}` | — |
| Ambil / simpan KM 5 | `GET` / `PUT` | `/api/km5/{id}` | — |
| Info / pertanyaan / simpan SA MPP | `GET` / `POST` | `/api/mpp-infost/{stId}`, `/api/mpp-pertanyaan/{...}`, `/api/mpp-stlap` | `POST /api/mpp-stlap`: `{ mpp: [...] }` |
| Buat folder GWS ST | `POST` | `/api/gws/folder` | `{ top_folder, st_id: String(stId), child_folders: ["1. PIA", "2. Perencanaan"] }` |
| Buat sub-folder / simpan metadata GWS MPP | `POST` | `/api/gws/folder/sub`, `/api/gws-folder-mpp` | Dari menu `/referensi-pertanyaan-mpp` |
| Data Bisma / Sumber Dana / Jenis Kegiatan MPP | `GET` | `/api/bisma/{...}`, `/api/sumber-dana`, `/api/jenis-kegiatan-mpp` | — |

---

## 4. E-Sign Surat Tugas

| Fungsi | Method | Endpoint | Catatan / Payload |
|---|---|---|---|
| Tandatangan elektronik tunggal | `POST` | `/api/e-sign` | `{ passphrase, suratId, kategori }` |
| Tandatangan elektronik massal (terpilih) | `POST` | `/api/e-sign-select` | `{ passphrase, dataEsign: [...], allChecked }` |

---

## 5. Surat Permintaan, Surat Pengantar, Telaah, Ekspos, & Kasus (Investigasi / Litwal)

| Fungsi | Method | Endpoint | Catatan / Payload |
|---|---|---|---|
| Daftar / detail surat pengantar | `GET` | `/api/surat-pengantar`, `/api/surat-pengantar/{id}` | — |
| Simpan / ubah surat pengantar | `POST` / `PUT` | `/api/surat-pengantar/`, `/api/surat-pengantar/{id}` | Gunakan `PUT` bila `id` ada; `isKirim` untuk kirim |
| Hapus surat pengantar | `DELETE` | `/api/surat-pengantar/{id}` | — |
| Daftar / detail surat permintaan | `GET` | `/api/surat-permintaan`, `/api/surat-permintaan/{id}` | — |
| Simpan / ubah surat permintaan | `POST` / `PUT` | `/api/surat-permintaan/`, `/api/surat-permintaan/{id}` | `kode_klpbu` bisa array/CSV angka |
| Daftar / detail telaah | `GET` | `/api/telaah`, `/api/telaah/{id}` | — |
| Simpan / ubah telaah | `POST` / `PUT` | `/api/telaah/`, `/api/telaah/{id}` | — |
| Tambah pihak terkait telaah | `POST` | `/api/pihak-terkait-telaah/{telaahId}` | — |
| Ambil / simpan telaah litwal | `GET` / `POST` | `/api/telaah-litwal/{spId}`, `/api/telaah-litwal` | `POST` menggunakan `multipart/form-data` (`FormData`) |
| Ambil / simpan ekspos | `GET` / `POST` | `/api/ekspos/{id}`, `/api/ekspos/` | `POST` menggunakan `multipart/form-data` (`FormData`), maks lampiran 20 MB |
| Hapus ekspos | `DELETE` | `/api/ekspos/{id}` | — |
| Riwayat ekspos sebelumnya | `GET` | `/api/prev-ekspos/{id}` | — |
| Daftar / detail / simpan daftar kasus | `GET` / `POST` / `PUT` | `/api/daftar-kasus`, `/api/daftar-kasus/{id}`, `/api/daftar-kasus/` | — |

---

## 6. PKA, Realisasi PKA, Pertanyaan & Jawaban Pengawasan

| Fungsi | Method | Endpoint | Catatan / Payload |
|---|---|---|---|
| Daftar / detail PKA | `GET` | `/api/program-kerja-audit`, `/api/program-kerja-audit/{id}` | — |
| Realisasi PKA (opsi, modal pegawai) | `GET` | `/api/realisasi-pka/option`, `/api/realisasi-pka/data-pegawai/modal/{...}` | — |
| Simpan realisasi PKA | `POST` | `/api/realisasi-pka/program-kerja-audit-realisasi` | `{ ...data, id }` |
| Ubah personil tim realisasi PKA | `POST` | `/api/realisasi-pka/personil-tim` | — |
| Hapus realisasi PKA | `DELETE` | `/api/realisasi-pka/program-kerja-audit-realisasi` | `{ data: { ...a, idPkaRealisasi, personilTimList } }` |
| Monitoring PKA | `GET` | `/api/monitoring-program-kerja-audit/direktorat`, `/api/monitoring-program-kerja-audit/perwakilan` | — |
| Pertanyaan pengawasan | `GET` / `POST` / `PUT` / `DELETE` | `/api/pertanyaan-pengawasan`, `/api/pertanyaan-pengawasan/{id}`, `/api/pertanyaan-pengawasan/topik/{...}` | — |
| Jawaban pertanyaan pengawasan | `GET` / `POST` / `PUT` | `/api/jawaban-pertanyaan-pengawasan`, `/api/jawaban-pertanyaan-pengawasan/{suratTugasId}`, `.../all/{...}`, `.../detail/{...}`, `.../topik/{...}` | Hapus lewat `PUT` dengan flag `isDeleted: true` |
| Dashboard & monitoring jawaban | `GET` | `/api/dashboard-jawaban-pertanyaan`, `/api/chart-dashboard-jawaban-pertanyaan`, `/api/monitoring-jawaban/direktorat`, `.../perwakilan`, `.../detail/{...}` | — |
| Profil hasil & satuan | `GET` / `POST` / `PUT` / `DELETE` | `/api/profil-hasil`, `/api/profil-hasil/{id}`, `/api/profil-hasil-all/{...}`, `/api/satuan-profil-hasil` | — |

---

## 7. Kertas Kerja, Worksheets AI, Hipotesis, Kronologi, Evaluasi, & Referensi

| Fungsi | Method | Endpoint | Catatan / Payload |
|---|---|---|---|
| Daftar / detail kertas kerja | `GET` | `/api/kertas-kerja`, `/api/kertas-kerja/{fk}`, `/api/kertas-kerja/{fk}/worksheet` | — |
| Simpan / ubah kertas kerja | `POST` / `PUT` | `/api/kertas-kerja/`, `/api/kertas-kerja/{id}` | — |
| Data worksheet | `GET` | `/api/worksheet/{...}` | — |
| Status / workflow Worksheets AI | `GET` / `POST` | `/api/worksheets-ai`, `/api/worksheets-ai/{id}` | `POST`: `{ id: waiId, surat_tugas_id, status }` (`"Posting"`, `"Final"`, `"Revisi"`, `"Review Eselon II"`) |
| Hipotesis (CRUD + Pulihkan) | `GET` / `POST` / `PUT` / `DELETE` | `/api/hipotesis/by-st/{stId}`, `/api/hipotesis/create`, `/api/hipotesis/edit/{id}`, `/api/hipotesis/delete/{id}`, `/api/hipotesis/{id}/recover` | Catatan: hapus kronologi dulu sebelum hapus hipotesis |
| Kronologi (CRUD + Audit Trail + Pulihkan) | `GET` / `POST` / `PUT` / `DELETE` | `/api/kronologi/{...}`, `/api/kronologi/audit-trail/{...}`, `/api/kronologi/create`, `/api/kronologi/edit/{id}`, `/api/kronologi/delete/{id}`, `/api/kronologi/recover/{id}` | Body menyertakan `buktiIds: [...]`, `kriteriaIds: [...]` |
| Evaluasi kronologis | `PUT` | `/api/evaluasi/edit/{id}` | `{ ...data, statusKronologis: statusKronologis \|\| "Konsep" }` |
| Penyebab & Dampak Kerugian (WAI) | `GET` / `POST` / `PUT` / `DELETE` | `/api/penyebab-dampak-kerugian-keuangan-negara`, `/api/penyebab-dampak-kerugian-keuangan-negara/{id}`, `.../wai/{...}` | — |
| Pihak terkait kasus (worksheet) | `POST` | `/api/pihak-terkait-kasus/{fk}` | — |
| Nilai kerugian | `GET` | `/api/nilai-kerugian/{...}` | — |
| Diskusi WAI | `POST` | `/api/diskusi/{waiId}` | — |
| Referensi Bukti (CRUD + Download + Pulihkan) | `GET` / `POST` / `PUT` / `DELETE` | `/api/referensi-bukti`, `/api/referensi-bukti/create`, `/api/referensi-bukti/{id}`, `.../recover`, `.../download/{id}` | — |
| Referensi Kriteria (CRUD + Download + Pulihkan) | `GET` / `POST` / `PUT` / `DELETE` | `/api/referensi-kriteria`, `/api/referensi-kriteria/create`, `/api/referensi-kriteria/{id}`, `.../recover`, `.../download/{id}` | — |

---

## 8. Master Options (`/lak/api/options/...`)

Semua bertipe `GET` (beberapa mendukung query `?q=...`):
- Pegawai & Organisasi: `/api/options/data-pegawai`, `/api/options/data-pegawai/{id}`, `/api/options/pegawai`, `/api/options/peran`, `/api/options/kompetensi`, `/api/options/pendidikan`, `/api/options/jabatan-lv1`, `/api/options/jabatan-lv2`, `/api/options/eselon-satu`, `/api/options/eselon-dua`, `/api/options/direktorat`, `/api/options/dir-teknis`, `/api/options/unit-kerja`, `/api/options/unit-kerja-eselon-1-2`, `/api/options/unit-kerja-eselon-2`, `/api/options/unit-kerja-kontributor/{...}`, `/api/options/struktur-organisasi/{...}`
- Wilayah & Instansi: `/api/options/propinsi`, `/api/options/kabupaten/kota/{...}`, `/api/options/klpbu` (mendukung `?q=...&selected=...`), `/api/options/pihak-terkait`
- PKPT & Penugasan: `/api/options/pkpt`, `/api/options/pkpt-perubahan`, `/api/options/tagging-pkpt/{...}`, `/api/options/referensi-st`, `/api/options/rlp-ketegori-penugasan`, `/api/options/jenis-pengawasan`, `/api/options/jenis-kegiatan`, `/api/options/jenis-kegiatan-inv`, `/api/options/jenis-laporan-inv`, `/api/options/surat-tugas-pengantar`, `/api/options/surat-permintaan`, `/api/options/surat-permintaan-telaah`, `/api/options/sp-stara/{...}`
- Substansi & Referensi: `/api/options/sektor`, `/api/options/sektor-program`, `/api/options/jenis-sektor`, `/api/options/jenis-industri`, `/api/options/tema`, `/api/options/topik`, `/api/options/psn`, `/api/options/mata-uang`, `/api/options/kriteria`, `/api/options/penyimpangan`, `/api/options/jenis-penyimpangan`, `/api/options/daftar-pertanyaan-pengawasan/{...}`, `/api/options/ref-bukti/{...}`, `/api/options/ref-hipotesis/{...}`, `/api/options/ref-kriteria/{...}`, `/api/options/status-telaah`, `/api/options/status-ekspos`
