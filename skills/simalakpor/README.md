# SIMA LAK dan SIMA POR

`simalakpor` membantu agen membaca dan memperbarui data pengawasan BPKP melalui sesi SIMA-NG yang sudah masuk melalui SSO. SIMA LAK mencakup Surat Tugas, KM 4 dan KM 5, program kerja audit, serta kertas kerja. SIMA POR mencakup laporan, resume temuan, rekomendasi, dan tindak lanjut.

## Penggunaan

Pasang folder `simalakpor` dengan mengikuti [petunjuk instalasi repositori](../../README.md#install). Buka [SKILL.md](./SKILL.md) untuk instruksi agen dan alur verifikasi.

Untuk menjalankan helper dari terminal, gunakan Node.js 22 atau lebih baru dan Microsoft Edge dengan profil terpisah yang menjalankan remote debugging pada port lokal `9222`. Buka SIMA-NG di profil itu dan masuk melalui SSO dengan akun yang memiliki akses ke laporan atau penugasan yang akan digunakan.

Dari akar repositori, cek sesi dan baca resume laporan yang dapat Anda akses. Ganti `ID_LAPORAN` dengan ID laporan tersebut.

```powershell
node ./skills/simalakpor/scripts/sima_api.js status
node ./skills/simalakpor/scripts/sima_api.js get /por/api/laporan/ID_LAPORAN/resume
```

Nilai `ssoStatus: 200` menunjukkan sesi dikenali. Respons `get` menampilkan status HTTP dan data. Jika Edge menggunakan port lain, atur `SIMA_CDP_PORT` sebelum menjalankan helper.

Gunakan referensi [SIMA LAK](./references/api-lak.md) dan [SIMA POR](./references/api-por.md) untuk melihat endpoint dan format data. Helper terminal mendukung permintaan JSON. Untuk endpoint yang memerlukan `FormData`, gunakan mode DevTools pada tab SIMA-NG yang sudah masuk melalui SSO, sesuai panduan di [SKILL.md](./SKILL.md#2-memilih-mode-eksekusi).
