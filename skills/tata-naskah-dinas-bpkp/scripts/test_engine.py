#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Smoke Test Engine Tata Naskah Dinas BPKP
=========================================
Menguji otomatis fungsionalitas pemuatan template, swap profil perwakilan,
dan injeksi konten pada aneka jenis naskah dinas resmi BPKP.
"""

import os
import sys
import tempfile
import docx

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)

from generate_naskah import generate_document, get_profile, load_registry, load_profiles
from naskah_dinas_helper import add_kop_surat_table


def check_regional_letterheads(profiles, output_dir):
    regional_profiles = {key: value for key, value in profiles.items() if value["kode_unit"].startswith("PW")}
    assert len(regional_profiles) >= 36
    assert len({profile["kode_unit"] for profile in regional_profiles.values()}) == len(regional_profiles)
    assert get_profile("Perwakilan BPKP Provinsi Kalimantan Utara") == regional_profiles["kaltara"]
    assert get_profile("pbd") == regional_profiles["papua_barat_daya"]
    try:
        get_profile("papua_selatan")
    except ValueError:
        pass
    else:
        raise AssertionError("Profil tidak dikenal tidak boleh memakai alamat Papua.")

    for key, profile in regional_profiles.items():
        for mode in ("table", "text"):
            output = os.path.join(output_dir, f"kop_{key}_{mode}.docx")
            generate_document("surat_dinas", key, {"nomor_urut": "1"}, output, kop_mode=mode)
            doc = docx.Document(output)
            if mode == "table":
                letterhead = doc.tables[0].cell(0, 1).text
            else:
                letterhead = "\n".join(paragraph.text for paragraph in doc.paragraphs[:8])
            for field in ("nama_kop_baris2", "alamat", "wilayah_kodepos", "email", "website"):
                assert profile[field] and profile[field] in letterhead, f"{key} ({mode}): {field}"
            number_cells = [row.cells[1].text for table in doc.tables for row in table.rows
                            if len(row.cells) > 1 and row.cells[0].text.startswith("Nomor")]
            assert any(f"/{profile['kode_unit']}/" in number for number in number_cells), key
    print(f"[PASS] Kop tabel dan teks untuk {len(regional_profiles)} perwakilan.")

    doc = docx.Document()
    add_kop_surat_table(doc, unit_key="kaltara")
    assert regional_profiles["kaltara"]["alamat"] in doc.tables[0].cell(0, 1).text
    doc = docx.Document()
    add_kop_surat_table(doc, unit_kerja="UNIT UJI", alamat="Jalan Contoh", wilayah="Kota Uji", kontak="Kontak Uji")
    assert doc.tables[0].cell(0, 1).text.splitlines()[1:] == ["UNIT UJI", "Jalan Contoh", "Kota Uji", "Kontak Uji"]
    print("[PASS] Helper kop dengan profil dan isian manual.")


def run_tests():
    print("=" * 60)
    print("Memulai Automated Smoke Test Engine Naskah Dinas BPKP")
    print("=" * 60)

    # 1. Cek Registry & Profiles
    registry = load_registry()
    profiles = load_profiles()
    assert len(registry) == 46, f"Harus ada 46 template, ditemukan {len(registry)}"
    print(f"[PASS] Registry ({len(registry)} template) & Unit Profiles ({len(profiles)} unit) OK.")

    # 2. Uji Berbagai Kategori Dokumen
    test_cases = [
        {
            "jenis": "surat_tugas",
            "unit": "papua_tengah",
            "data": {
                "nomor_urut": "15",
                "keperluan": "Evaluasi Akuntabilitas Keuangan Desa",
                "tim": [{"no": 1, "nama": "Penguji Satu", "nip": "19800101", "peran": "Ketua Tim"}]
            }
        },
        {
            "jenis": "nota_dinas",
            "unit": "kalsel",
            "data": {
                "nomor_urut": "77",
                "hal": "Undangan Rapat Kerja Pimpinan"
            }
        },
        {
            "jenis": "surat_dinas",
            "unit": "jatim",
            "data": {
                "nomor_urut": "99",
                "hal": "Permintaan Bahan Evaluasi",
                "tujuan": "Kepala Dinas Pendidikan",
                "nama_penandatangan": "Penguji Penanda Tangan"
            }
        },
        {
            "jenis": "berita_acara",
            "unit": "papua",
            "data": {
                "nomor_urut": "03",
                "keperluan": "Serah Terima Hasil Pengawasan"
            }
        },
        {
            "jenis": "keputusan_kepala",
            "unit": "pusat_utama",
            "data": {
                "nomor_urut": "500",
                "keperluan": "Penetapan Standar Pengawasan"
            }
        }
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        check_regional_letterheads(profiles, tmpdir)
        for idx, tc in enumerate(test_cases, 1):
            out_docx = os.path.join(tmpdir, f"test_{tc['jenis']}_{tc['unit']}.docx")
            res_path = generate_document(
                template_key=tc["jenis"],
                unit_key=tc["unit"],
                data=tc["data"],
                output_path=out_docx,
                kop_mode="table" if tc["jenis"] != "keputusan_kepala" else "text"
            )
            assert os.path.exists(res_path), f"File {res_path} gagal dibuat"
            
            # Verifikasi keterbacaan python-docx
            doc = docx.Document(res_path)
            assert len(doc.paragraphs) > 0 or len(doc.tables) > 0, "Dokumen kosong!"
            # Isian kepala dan tanda tangan harus mendarat di tempatnya (Hal di sel isian, bukan sel label).
            paras = [p.text for p in doc.paragraphs]
            rows = [[c.text for c in r.cells] for t in doc.tables for r in t.rows]
            texts = paras + [c for r in rows for c in r]
            if tc["data"].get("hal"):
                assert any(p == f"Hal\t: {tc['data']['hal']}" for p in paras) or \
                    any(r and r[0].strip().startswith("Hal") and tc["data"]["hal"] in r[1:] for r in rows), \
                    f"Hal tidak terisi pada {tc['jenis']}"
            for k in ("tujuan", "nama_penandatangan"):
                if tc["data"].get(k):
                    assert any(tc["data"][k] in t for t in texts), f"{k} tidak terisi pada {tc['jenis']}"
            print(f"[PASS] Case {idx}: {tc['jenis']} ({tc['unit']}) -> Generated successfully ({os.path.getsize(res_path)} bytes).")

    print("=" * 60)
    print("SEMUA AUTOMATED TESTS BERHASIL DILALUI DENGAN SUKSES! (100% OK)")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()
