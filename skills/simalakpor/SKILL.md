---
name: simalakpor
description: >-
  Mengakses, mengisi, memperbarui, menyetujui, menghapus, dan mengotomatisasi data pada modul SIMA LAK (/lak) dan SIMA POR (/por) di https://sima-ng.bpkp.go.id langsung melalui REST API (bukan klik modal UI). Gunakan saat pengguna meminta input laporan/resume POR, pengisian atau perubahan Surat Tugas/KM4/KM5/PKA/Kertas Kerja/Telaah/Ekspos/E-Sign di SIMA LAK, pembuatan skrip Console Edge, atau otomasi penuh lewat Edge debug mode (CDP port 9222).
---

# SIMA LAK & SIMA POR API Automation (`simalakpor`)

Skill ini memandu agen untuk mengerjakan seluruh fungsi baca/tulis pada **SIMA LAK** (`https://sima-ng.bpkp.go.id/lak`) dan **SIMA POR** (`https://sima-ng.bpkp.go.id/por`) secara langsung melalui API HTTP (`fetch` dengan cookie sesi SSO aktif), jauh lebih cepat dan andal daripada mengisi form/modal UI (yang rentan lambat pada `/api/options/klpbu` hingga 10–56 detik serta *focus/dropdown quirks*).

## 1. Prinsip Dasar & Autentikasi

- **Cookie-based SSO:** Kedua aplikasi adalah Next.js yang memakai `withCredentials: true` (cookie sesi SSO di domain `sima-ng.bpkp.go.id`). Tidak perlu header Bearer token terpisah selama dipanggil dari konteks halaman yang sudah login (`credentials: "include"`).
- **Base URL wajib:**
  - SIMA LAK: `https://sima-ng.bpkp.go.id/lak` (endpoint internal `/api/...` → panggil `/lak/api/...`)
  - SIMA POR: `https://sima-ng.bpkp.go.id/por` (endpoint internal `/api/...` → panggil `/por/api/...`)
- **Referensi lengkap seluruh endpoint:**
  - SIMA LAK: [references/api-lak.md](./references/api-lak.md)
  - SIMA POR: [references/api-por.md](./references/api-por.md)
- **Helper CDP:** [scripts/sima_api.js](./scripts/sima_api.js)

---

## 2. Memilih Mode Eksekusi

### Mode A — Otomasi Langsung via Edge Debug Mode (CDP Port `9222`)
Gunakan jika pengguna ingin agen mengeksekusi langsung ke server SIMA-NG:
1. Cek apakah port `9222` sudah aktif (`Invoke-RestMethod http://127.0.0.1:9222/json`).
2. Jika belum aktif, luncurkan `msedge.exe` menggunakan profil non-default (mis. `%LOCALAPPDATA%\Temp\opencode\edge-debug-profile`) dengan `IsDaemon: true` dan `$p.WaitForExit()` agar tidak mati oleh Windows Job Object, lalu minta pengguna login SSO satu kali di jendela debug tersebut.
3. Verifikasi sesi login sebelum menulis data:
   ```powershell
   node "<skill_dir>\scripts\sima_api.js" status
   node "<skill_dir>\scripts\sima_api.js" get /por/api/laporan/<laporanId>/resume
   ```
   Pastikan status `200` (bukan `401 Unauthorized`).
4. Eksekusi operasi `GET`/`POST`/`PUT`/`DELETE` melalui `sima_api.js` atau skrip Node CDP menggunakan `fetch(..., { credentials: "include" })` di dalam tab aktif.

### Mode B — Skrip Siap Paste ke DevTools Console (`F12`) di Edge Reguler
Gunakan jika pengguna tidak ingin membuka Edge debug atau login ulang SSO:
1. Ekstrak data sumber (`.docx`/`.xlsx`) menjadi JSON bersih.
2. Bangun skrip JavaScript `async () => { ... }` self-contained berisi array data + panggilan `fetch('/por/api/...' | '/lak/api/...', { method, credentials: 'include', ... })`.
3. Minta pengguna membuka tab SIMA-NG target di Edge reguler yang sudah login, menekan `F12` → **Console**, lalu *paste* dan tekan `Enter`.

---

## 3. Cakupan Fungsi API SIMA LAK (`/lak`)

Rincian endpoint dan parameter ada di [references/api-lak.md](./references/api-lak.md):
- **Tugas & Riwayat:** Daftar tugas (`/api/my-task-lak`), riwayat penugasan (`/api/riwayat-penugasan`), ekspor Excel (`/api/download-riwayat-penugasan`).
- **PKPT & SDM:** Distribusi PKPT (`/api/distribusi-pkpt`), mapping pelaksana (`/api/mapping-pelaksana`), data pegawai (`/api/data-pegawai`), pihak terkait (`/api/pihak-terkait`).
- **Surat Tugas & Kendali Mutu:** Pembuatan/edit/kirim/hapus/perpanjang ST (`/api/pembuatan-surat-tugas`, `/api/surat-tugas`, `/api/perpanjang-surat-tugas`), perubahan ST (`/api/perubahan-surat-tugas`), ST Carry Over (`/api/st-carry-over`), anggota tim (`/api/anggota-tim`), KM 4 & item (`/api/km4`, `/api/km4/item`), KM 5 (`/api/km5/{id}`), SA MPP (`/api/mpp-stlap`), folder GWS (`/api/gws/folder`).
- **E-Sign:** Tunggal (`/api/e-sign`) & massal (`/api/e-sign-select`).
- **Surat & Investigasi Awal:** Surat pengantar (`/api/surat-pengantar`), surat permintaan (`/api/surat-permintaan`), telaah & pihak terkait telaah (`/api/telaah`, `/api/pihak-terkait-telaah`), telaah litwal (`/api/telaah-litwal`), ekspos (`/api/ekspos`), daftar kasus (`/api/daftar-kasus`).
- **PKA, Realisasi & Pengawasan:** PKA (`/api/program-kerja-audit`), realisasi PKA & personil tim (`/api/realisasi-pka/...`), pertanyaan & jawaban pengawasan (`/api/pertanyaan-pengawasan`, `/api/jawaban-pertanyaan-pengawasan`), profil hasil (`/api/profil-hasil`).
- **Kertas Kerja & Worksheets AI:** Kertas kerja (`/api/kertas-kerja`), workflow WAI (`/api/worksheets-ai`), hipotesis (`/api/hipotesis/...`), kronologi (`/api/kronologi/...`), evaluasi (`/api/evaluasi/edit/{id}`), kerugian WAI (`/api/penyebab-dampak-kerugian-keuangan-negara`), referensi bukti/kriteria (`/api/referensi-bukti`, `/api/referensi-kriteria`), diskusi (`/api/diskusi/{waiId}`).
- **Master Options:** Seluruh referensi dropdown di `/lak/api/options/...`.

---

## 4. Cakupan Fungsi API SIMA POR (`/por`)

Rincian endpoint dan payload exact ada di [references/api-por.md](./references/api-por.md):
- **Resume Temuan (Core):**
  - Baca: `GET /por/api/laporan/{laporanId}/resume`
  - Tambah Kondisi: `POST /por/api/laporan/resume-kondisi` (mengembalikan object kondisi dengan `id`)
  - Tambah Penyebab: `POST /por/api/resume-kondisi/penyebab` (membutuhkan `kondisiId`; mengembalikan object penyebab dengan `id`)
  - Tambah Rekomendasi: `POST /por/api/resume-penyebab/rekomendasi` (membutuhkan `kondisiId`, `penyebabId`, `instansiPjtlId`/`Kode`/`Name`; mengembalikan object rekomendasi dengan `id`)
  - Tambah/Ubah TL: `POST /por/api/resume-rekomendasi/tindak-lanjut` / `POST /por/api//resume-up/tindak-lanjut/{id}` (`FormData`)
  - Hitung ulang status: `POST /por/api/laporan/{laporanId}/fix-status`
- **Hapus Resume (Wajib Urut Anak → Induk):**
  1. `DELETE /por/api/resume-penyebab/{rekomendasiId}/rekomendasi?kondisiId={kondisiId}`
  2. `DELETE /por/api/resume-kondisi/{penyebabId}/penyebab`
  3. `DELETE /por/api/laporan/{kondisiId}/resume-kondisi`
- **Laporan, Approval, & E-Sign:** Daftar/detail laporan (`/api/laporan`), cek nomor LHP (`/api/laporan/cek-nomor-lhp`), Data Umum (`/api/data-umum`), Obyek (`/api/laporan/{id}/obyek-pengawasan`), Tim (`/api/laporan/{id}/tim-pengawasan`), Surat Penegasan (`/api/surat-penugasan`), Lampiran & GWS/DMS (`/api/laporan/{id}/lampiran`, `/api/gws/drive/...`, `/api/laporan/{id}/store-gws-to-dms`), Review Sheet (`/api/review-sheet`), Approval/Reject (`/api/my-task/laporan/approval`), E-Sign (`/api/e-sign`).
- **Modul Pengawasan Khusus:** AI (`/api/laporan/ai`), ATT (`/api/laporan/att`), PKKN (`/api/laporan/pkkn`), PKA (`/api/laporan/pka`), FRA (`/api/laporan/fraud-risk-asessment`), EHKP (`/api/laporan/ehkp`), Litwal (`/api/laporan/litwal`), FCP (`/api/laporan/fraud-control-plan/...`), QA (`/api/laporan/qa`), Klaim APH (`/api/laporan/audit-penyesuaian-harga`), IEPK (`/api/laporan/iepk`), serta modul audit/konsultansi lainnya.
- **Telaah & Pemantauan TL:** Telaah hasil pengawasan (`/api/telaah-hasil-pengawasan`), TL Lapres (`/api/tl-lapres/...`), TL SIMA-SIMHP (`/api/tl-sima-simhp/...`).

---

## 5. Aturan Eksekusi & Verifikasi

1. **Inspeksi sebelum tulis (`GET` first):** Sebelum melakukan `POST`/`PUT` pada modul yang strukturnya belum pernah dilihat, lakukan `GET` pada endpoint detailnya (atau lihat struktur item eksisting di `GET /resume`) untuk memastikan tipe `id`, kode parameter, dan field wajibnya cocok.
2. **Lookup parameter dinamis:** Ambil ID instansi PJTL dari `/por/api/options/klpbu` (cukup 1 kali per sesi, lalu cocokkan nama instansi dengan nilai yang dikembalikan), serta kode kondisi/penyebab/rekomendasi dari `/por/api/options/...`.
3. **Idempoten & anti-duplikasi:** Saat menginput banyak baris resume, baca dulu `GET /por/api/laporan/{laporanId}/resume` dan lewati item yang deskripsinya sudah tersimpan agar pengulangan aman.
4. **Verifikasi akhir wajib:** Setelah seluruh `POST`/`PUT`/`DELETE` selesai, panggil ulang `GET` sumber data (dan refresh tab jika terbuka) untuk memverifikasi jumlah total baris, kode parameter, serta `instansiPjtlId`/`Name` benar-benar tersimpan di server.
