---
name: eyd-indonesia
description: "Sunting ejaan dan tanda baca bahasa Indonesia berdasarkan EYD V. Gunakan untuk memeriksa huruf, penulisan kata, angka, unsur serapan, konjungsi, serta penggunaan koma menurut konstruksi dan makna."
metadata:
  tags: [indonesian, eyd, eyd-v, proofreading, grammar, ejaan]
---

# EYD Indonesia (Edisi V)

Skill ini menggunakan **Pendekatan Hibrida**: menggabungkan ringkasan kaidah kritis internal (*cheat-sheet*) untuk eksekusi cepat, serta peta indeks 35+ URL resmi EYD V untuk verifikasi kasus batas (*edge cases*) secara langsung.

## 1. Pendekatan Hibrida & Rujukan

* **Rujukan Cepat Internal**: Sebelum menyunting atau melakukan pemanggilan web, baca [Ringkasan Kaidah Kritis](references/ringkasan-kaidah.md) untuk memeriksa aturan rawan salah yang paling sering ditemukan.
* Untuk memilih kata hubung atau memeriksa letak, pasangan, bentuk baku, dan komanya, baca [Penggunaan Kata Hubung Baku](references/konjungsi-baku.md). Panduan ini mencakup konjungsi koordinatif, korelatif, subordinatif, dan antarkalimat.
* Baca [Tanda Koma Menurut Fungsi](references/tanda-koma.md) untuk menentukan kapan koma diperlukan dan kapan koma dapat dipakai untuk menghindari salah baca. Untuk perincian bertingkat, lihat [Konjungsi dalam Perincian](references/konjungsi-dan-serta.md).
* **Verifikasi Online Presisi**: Jika aturan diragukan, memerlukan contoh spesifik, atau terdapat kata serapan asing yang berpotensi diperdebatkan, gunakan `webfetch` langsung ke URL spesifik dari [Peta Indeks Sumber Resmi](references/sumber-resmi.md).

## 2. Alur Kerja Penyuntingan

1. **Analisis Konteks & Proteksi Teks**:
   - Tentukan ragam teks (akademik, formal, populer, sastra).
   - DILARANG mengubah nama diri, istilah merek, kutipan langsung, kode program, URL, rumus, atau slogan tanpa instruksi spesifik.
2. **Pemeriksaan Berurutan**:
   - **Penggunaan Huruf**: Huruf kapital, miring, dan tebal.
   - **Penulisan Kata**: Kata berimbuhan, kata depan (`di`/`ke`), bentuk terikat (`pasca-`, `sub-`, `maha-`), partikel (`pun`), singkatan/akronim, serta angka & bilangan.
   - **Penggunaan Tanda Baca dan Konjungsi**:
     - Titik, titik dua, tanda hubung, tanda pisah (`—`), elipsis, dan tanda petik.
     - Dalam naskah pengguna ini, ganti tanda pisah dengan tanda hubung pendek (`-`). Tulis tanpa spasi pada rentang (`33-42 relawan`) dan dengan satu spasi di kedua sisinya pada sisipan atau pemisah. Ikuti format wajib dokumen atau permintaan eksplisit untuk menerapkan EYD V secara ketat. Lihat [preferensi tanda hubung pendek](references/ringkasan-kaidah.md#preferensi-tanda-hubung-pendek-pengguna).
     - Ikuti EYD V pada batas klausa, penghubung antarkalimat, perincian, sisipan, dan keterangan pembuka. Terapkan koma opsional pada keterangan pembuka sesuai butir 14 EYD V. Lihat [panduan tanda koma dan pemetaan butir EYD V](references/tanda-koma.md).
     - Pilih konjungsi sesuai hubungan makna. Dalam perincian, tentukan kelompok unsur lebih dahulu, lalu pilih *dan* atau *serta*. Jika keduanya menjalankan fungsi yang sama dalam gandengan *dan serta*, pilih satu.
   - **Unsur Serapan**: Penyesuaian akhiran asing dan konsonan ganda menjadi tunggal.
3. **Penerapan Koreksi Minimal**:
   - Pertahankan struktur kalimat asli dan gaya penulis sejauh sesuai dengan kaidah EYD V dan preferensi editorial yang berlaku.
4. **Penyajian Hasil**:
   - Sajikan teks bersih secara langsung.
   - Jika pengguna meminta audit atau penjelasan, berikan tabel perbandingan sebelum–sesudah beserta rujukan kaidah atau URL resminya.

## 3. Integrasi Mode DOCX

* Gunakan bersama skill `docx` untuk membaca, menyunting, dan memvalidasi dokumen Microsoft Word.
* Pertahankan format dokumen: gaya paragraf, tabel, catatan kaki (*footnote*), pranala, header/footer, dan pemisah halaman (*page break*).
* Jika pengguna meminta tinjauan (*review*), gunakan fitur perubahan terlacak (*tracked changes*) atau komentar.

## 4. Batas Penyuntingan

* Jangan membakukan dialog karya sastra, slogan, nama produk, atau kutipan langsung kecuali diminta.
* Jangan mengganti istilah teknis hanya karena terasa asing; verifikasi konteksnya.
* Jika EYD V membolehkan variasi (misal: penulisan singkatan/akronim tertentu), pilih satu bentuk yang paling tepat dan terapkan secara konsisten.
