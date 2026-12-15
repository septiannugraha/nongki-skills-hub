# Referensi Lengkap API SIMA POR (`/por`)

Base URL: `https://sima-ng.bpkp.go.id/por`

Autentikasi: Cookie sesi SSO (`withCredentials: true` / `credentials: "include"`).

---

## 1. Resume Temuan: Kondisi, Penyebab, Rekomendasi, & Tindak Lanjut

Seluruh `POST` di bawah mengembalikan status `201` beserta object yang baru dibuat (termasuk `id`), sehingga bisa langsung dipakai untuk langkah anak berikutnya.

Nama instansi dan ID numerik pada contoh bersifat ilustratif. Gunakan ID yang dikembalikan oleh SIMA dan kode instansi dari daftar referensi.

### A. Baca Resume Tersimpan
- `GET /por/api/laporan/{laporanId}/resume`
- Mengembalikan `{ resume: [ { id, laporanId, suratTugasId, deskripsi, kondisiKode, subKondisiKode, instansiPjtlId, instansiPjtlName, status, penyebab: [ { id, ..., rekomendasi: [ { id, ..., tindakLanjut: [...] } ] } ] } ] }`.

### B. Tambah Kondisi
- `POST /por/api/laporan/resume-kondisi`
```json
{
  "laporanId": "<id_laporan_hash_atau_string>",
  "suratTugasId": "<id_st>",
  "status": "00",
  "deskripsi": "Judul/Uraian Kondisi",
  "kondisiKode": "04",
  "kondisiName": "04 - Ketaatan terhadap Peraturan",
  "kondisiId": 4,
  "subKondisiKode": "0401",
  "subKondisiName": "0401 - Penyimpangan terhadap aturan pelaksanaan anggaran",
  "subKondisiId": 401,
  "instansiPjtlKode": "1001",
  "instansiPjtlName": "Kabupaten Contoh",
  "instansiPjtlId": 1001
}
```
*(Jika `kondisiKode === "0"`, `status` di form diset `"NIHIL"`.)*

### C. Tambah Penyebab
- `POST /por/api/resume-kondisi/penyebab`
```json
{
  "laporanId": "<id_laporan>",
  "suratTugasId": "<id_st>",
  "kondisiId": 101,
  "status": "aktif",
  "deskripsi": "Uraian Penyebab",
  "penyebabKode": "03",
  "penyebabName": "03 - Kelemahan Dalam Kegiatan Pengendalian",
  "penyebabId": 3,
  "subPenyebabKode": "0312",
  "subPenyebabName": "0312 - Kelemahan dalam Kegiatan Pengendalian Lainnya",
  "subPenyebabId": 312
}
```

### D. Tambah Rekomendasi
- `POST /por/api/resume-penyebab/rekomendasi`
```json
{
  "laporanId": "<id_laporan>",
  "suratTugasId": "<id_st>",
  "kondisiId": 101,
  "penyebabId": 201,
  "isPermasalahanSaran": false,
  "status": "01",
  "deskripsi": "Uraian Rekomendasi",
  "rekomendasiKode": "02",
  "rekomendasiName": "02 - REKOMENDASI BERSIFAT PENINGKATAN SPIP",
  "rekomendasiId": 2,
  "subRekomendasiKode": "0203",
  "subRekomendasiName": "0203 - Kegiatan pengendalian",
  "subRekomendasiId": 203,
  "instansiPjtlKode": "1001",
  "instansiPjtlName": "Kabupaten Contoh",
  "instansiPjtlId": 1001
}
```
*(Catatan: Jika `isPermasalahanSaran: true`, `status` default `"03"`. Batas sistem: rekomendasi tidak boleh melebihi ketentuan kondisi.)*

### E. Tambah / Ubah Tindak Lanjut
- Tambah: `POST /por/api/resume-rekomendasi/tindak-lanjut` (`multipart/form-data` / `FormData`)
- Ubah: `POST /por/api//resume-up/tindak-lanjut/{tlId}` (`multipart/form-data` / `FormData`)
- Field wajib pada `FormData`: `deskripsi`, `tindakLanjutName`, `tindakLanjutKode`, `tindakLanjutId`, `subTindakLanjutName`, `subTindakLanjutKode`, `subTindakLanjutId`, `instansiPjtlName`, `instansiPjtlKode`, `instansiPjtlId`, `rekomendasiId`, `rekomendasiStatus`, `kondisiStatus`, `laporanId`, `suratTugasId`, `kondisiId`, serta opsional file `buktiTindakLanjut` / nilai rupiah.
- Aturan `status` otomatis di UI: `tindakLanjutKode === "07"` → `"02"`; `"99"` → `"TPTD"`; lainnya → `"03"`.

### F. Hitung Ulang Status & Urutan Hapus (`DELETE`)
- Hitung ulang status TL laporan: `POST /por/api/laporan/{laporanId}/fix-status`
- **Urutan `DELETE` wajib dari anak ke induk** (menghapus kondisi langsung akan ditolak `400` jika masih ada penyebab):
  1. `DELETE /por/api/resume-penyebab/{rekomendasiId}/rekomendasi?kondisiId={kondisiId}`
  2. `DELETE /por/api/resume-kondisi/{penyebabId}/penyebab`
  3. `DELETE /por/api/laporan/{kondisiId}/resume-kondisi`
  4. Hapus TL: `DELETE /por/api/resume-tindak-lanjut/{tlId}`

---

## 2. Daftar Laporan, Data Umum, Obyek, Tim, Surat Penegasan, Lampiran, Approval, & E-Sign

| Fungsi | Method | Endpoint | Catatan / Payload |
|---|---|---|---|
| Daftar laporan / by ST / detail | `GET` | `/api/laporan`, `/api/laporan-by-st/{stId}`, `/api/laporan/{id}` | — |
| Hapus laporan | `DELETE` | `/api/laporan/{id}` | — |
| Cek duplikasi nomor LHP | `POST` | `/api/laporan/cek-nomor-lhp` | `{ nomor_lhp }` → `{ exists: boolean }` |
| Simpan / ambil Data Umum | `GET` / `POST` | `/api/data-umum/{...}` | — |
| Obyek pengawasan | `POST` | `/api/laporan/{laporanId}/obyek-pengawasan` | `{ ...data, laporanId, suratTugasId }` |
| Tim pengawasan & rating pegawai | `POST` | `/api/laporan/{laporanId}/tim-pengawasan` | `{ ...data, laporanId, suratTugasId }` |
| Surat penugasan/penegasan | `POST` / `PUT` / `DELETE` | `/api/surat-penugasan`, `/api/surat-penugasan/{id}` | `POST` memakai `FormData`; `PUT` JSON menghapus file bukti |
| Unggah / hapus lampiran | `POST` / `DELETE` | `/api/laporan/{laporanId}/lampiran`, `/api/laporan/{laporanId}/lampiran/{field}` | `POST` `multipart/form-data` |
| Bukti kirim & pengiriman laporan | `GET` / `POST` | `/api/pengiriman-laporan/{...}` | `POST` `multipart/form-data` (`buktiKirimFile`) |
| Google Workspace Drive & DMS | `POST` | `/api/gws/folder`, `/api/gws/drive/laporan-async`, `/api/gws/drive/{docId}/permissions`, `/api/laporan/{id}/lampiran-gws-permission`, `/api/laporan/{id}/store-gws-to-dms` | Cek progres async di `/api/gws/drive/jobs/{jobId}` |
| SA MPP POR | `GET` / `POST` | `/api/mpp-infost/{stId}`, `/api/mpp-pertanyaan/{...}`, `/api/mpp-stlap` | `POST /api/mpp-stlap`: `{ mpp: [...] }` |
| Review Sheet | `GET` / `POST` | `/api/review-sheet`, `/api/review-sheet/{...}` | — |
| Daftar tugas saya (POR) | `GET` | `/api/my-task-por` | — |
| Approve / Reject laporan | `PUT` | `/api/my-task/laporan/approval` | `{ laporanId, action: "Approve" \| "Reject", statusTl?, isEselon1?, isEselon2?, penandatanganNamaEselon2?, tidakPerluEsign? }` |
| E-Sign laporan | `POST` | `/api/e-sign` | `{ passphrase, laporanForm }` |

---

## 3. Modul Pengawasan Khusus (Investigasi, Audit, FCP, QA, IEPK, Konsultansi)

Semua endpoint memakai prefix `/por`:

- **Audit Investigasi (AI):**
  - `GET /api/laporan/{id}/ai`, `POST /api/laporan/ai`
  - `GET /api/laporan/{id}/ai/jenis-penyimpangan`, `PUT /api/laporan/ai/jenis-penyimpangan/{id}`
  - `GET /api/laporan/{id}/ai/jenis-penyebab`, `PUT /api/laporan/ai/jenis-penyebab/{id}`
  - `GET /api/laporan/{id}/ai/jenis-penyebab-penyimpangan`, `POST /api/laporan/ai/jenis-penyebab-penyimpangan`
  - Kerugian & TL AI: `GET /api/laporan/{id}/ai/kerugian`, `POST /api/laporan/ai/kerugian`, `DELETE /api/laporan/ai/kerugian/{itemId}`, `GET /api/laporan/{id}/ai/tindak-lanjut`, `POST /api/laporan/ai/tindak-lanjut`, `DELETE /api/laporan/ai/tindak-lanjut/{itemId}`
- **Audit Tujuan Tertentu (ATT):**
  - `GET /api/laporan/{id}/att`, `POST /api/laporan/att`
  - `PUT /api/laporan/{id}/att-aturan`, `PUT /api/laporan/{id}/att-penyimpangan`
  - Surat penerusan: `GET /api/laporan/{id}/surat-penerusan`, `POST /api/laporan/surat-penerusan`, `DELETE /api/laporan/surat-penerusan/{itemId}`
- **PKKN:**
  - `GET /api/laporan/{id}/pkkn`, `POST /api/laporan/pkkn`
  - `PUT /api/laporan/pkkn/jenis-penyimpangan/{id}`
  - Kerugian & TL PKKN: `/api/laporan/pkkn/kerugian`, `/api/laporan/pkkn/tindak-lanjut` (`GET`/`POST`/`DELETE`)
- **Audit Penyesuaian Harga / Klaim APH:**
  - `GET /api/laporan/{id}/audit-penyesuaian-harga`, `POST /api/laporan/audit-penyesuaian-harga`
  - Table tab: `/api/laporan/audit-penyesuaian-harga/table-tab` (`POST`), `.../table-tab/delete/{itemId}` (`DELETE`)
  - Penyebab koreksi: `/api/laporan/audit-penyesuaian-harga/penyebab-koreksi` (`GET`/`POST`/`PUT`)
- **Litwal:**
  - `GET /api/laporan/{id}/litwal`, `POST /api/laporan/litwal`, `PUT /api/laporan/litwal/{litwalId}`
  - APH & SPM: `/api/laporan/litwal/aph` (`POST`/`DELETE`), `/api/laporan/litwal/spm` (`POST`/`DELETE`)
- **Fraud Control Plan (FCP):**
  - Sosialisasi: `POST /api/laporan/fraud-control-plan/sosialisasi`
  - Diagnostic Assessment: `POST /api/laporan/fraud-control-plan/diagnostic-assessment/`, `PUT .../fra/{id}`, `POST .../fra/lainnya/`
  - Evaluasi: `POST /api/laporan/fraud-control-plan/evaluasi`, `POST .../evaluasi/{id}`, `PUT .../evaluasi/items/{id}`, `POST .../evaluasi/items/lainnya`, `PUT .../evaluasi/items/lainnya/{id}`
  - Bimtek: `POST /api/laporan/fraud-control-plan/bimtek`, `PUT .../bimtek/{id}`, `DELETE .../bimtek/delete/{id}`, `DELETE .../bimtek/atribut-bimtek/delete/{id}`
- **QA & IEPK & PKA & Lainnya:**
  - QA: `GET /api/laporan/{id}/qa`, `POST /api/laporan/qa`, `PUT /api/laporan/qa/item/{itemId}`
  - IEPK: `GET /api/laporan/{id}/iepk`, `POST /api/laporan/iepk`, `PUT /api/laporan/iepk/atribut/{itemId}`
  - PKA & PKA Item: `POST /api/laporan/pka`, `POST/DELETE /api/laporan/pka-item`
  - Modul ringkas (`GET /api/laporan/{id}/<slug>` & `POST /api/laporan/<slug>`): `assesment`, `audit-keuangan/`, `audit-kinerja`, `audit-penerimaan/`, `audit-claim/`, `audit-tujuan-tl/`, `fraud-risk-asessment`, `ehkp`, `lkf`, `sospak`, `mpak`, `kajian`, `ppbde`, `digital-forensik`, `digital-analytic`, `persepsi`, `workshop`, `pboak`, `sosialisasi/`, `kriteria-dilanggar`, `coaching-clinic`, `evaluasi`
  - Pihak terkait kasus (POR): `POST/DELETE /api/pihak-terkait-kasus`

---

## 4. Telaah Hasil Pengawasan, TL Lapres, & TL SIMA-SIMHP

| Fungsi | Method | Endpoint | Catatan |
|---|---|---|---|
| Telaah hasil pengawasan | `GET` / `POST` | `/api/telaah-hasil-pengawasan`, `/api/telaah-hasil-pengawasan/{id}`, `/api/telaah-hasil-pengawasan/{id}/lampiran` | Lampiran memakai `FormData` |
| TL Lapres (header, permasalahan, penyebab, rekomendasi, PJTL) | `GET` / `POST` / `PUT` / `DELETE` | `/api/tl-lapres`, `/api/tl-lapres/permasalahan`, `/api/tl-lapres/penyebab`, `/api/tl-lapres/rekomendasi`, `/api/tl-lapres/pjtl-unit-pemangku/{id}`, `/api/tl-lapres/tindak-lanjut/{id}` | Gunakan `PUT .../id` untuk update |
| TL SIMA-SIMHP (rekap, input TL, fix status) | `GET` / `POST` / `DELETE` | `/api/tl-sima-simhp`, `POST /api/tl-sima-simhp/rekap` (`{ ids }`), `POST /api/tl-sima-simhp/resume-rekomendasi/tindak-lanjut`, `POST /api/tl-sima-simhp/resume-tindak-lanjut/{id}`, `POST /api/tl-sima-simhp/fix-status/{id}` | — |

---

## 5. Master Options (`/por/api/options/...`)

- Struktur & SDM: `/api/options/unit-kerja`, `/api/options/eselon-1-2`, `/api/options/eselon-satu`, `/api/options/eselon-dua`, `/api/options/data-pegawai/{...}`, `/api/options/bidwas/{...}`, `/api/options/unit-inves`, `/api/struktur-organisasi`, `/api/penyelenggara-workshop`
- K/L/P/BU & Wilayah: `/api/options/klpbu` *(~1 MB, panggil 1x saja)*, `/api/options/new-klpbu-group-jenis`, `/api/options/new-klpbu-level-1`, `/api/options/new-klpbu-level-4`, `/api/options/propinsi`, `/api/options/kota`, `/api/options/kabupaten/kota/{...}`, `/api/options/kecamatan/{...}`, `/api/options/simdiklat/pjtl`
- Kode Temuan & Parameter: `/api/options/kondisi`, `/api/options/kondisi/{kode}/sub-kondisi`, `/api/options/penyebab`, `/api/options/penyebab/{kode}/sub-penyebab`, `/api/options/rekomendasi`, `/api/options/rekomendasi/{kode}/sub-rekomendasi`, `/api/options/tindak-lanjut`, `/api/options/tindak-lanjut/{kode}/sub-tindak-lanjut`, `/api/options/valuta`, `/api/options/kategori-laporan?flag=Internal|Eksternal`, `/api/options/kriteria-dilanggar`, `/api/options/kelompok-kkn`, `/api/options/kelompok-penyebab`, `/api/options/kelompok-penyimpangan`, `/api/options/atribute-fcp`, `/api/options/implementasi-iso`, `/api/options/investigasi`, `/api/options/litwal/{kriteria-spm|risalah-penelaahan|sumber-penelitian|tindak-lanjut}`
