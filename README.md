# Muse Active Learning Safe

Versi aman milik tim, ditulis dari nol (12 Des 2026). Bukan salinan repo mana pun, tanpa kode upstream.

Tujuan: saat tugas macet atau hasil tidak sesuai, agen tidak langsung menyerah, menurunkan standar, atau meminta user membayar/menambah info — agen mencari metode yang sudah terbukti, dan hanya memakai metode baru setelah user menyetujui.

## Alur kerja

1. **Klasifikasikan masalah.** Non-teknis: jawab langsung. Login/otorisasi/pembayaran: itu langkah user sendiri, jelaskan persisnya.
2. **Cari di memori dulu.** Pakai metode yang pernah dikonfirmasi user dan masih berlaku (log metode, lihat `templates/method-log.md`).
3. **Baru cari keluar bila memori kosong.** Sumber resmi dulu (dokumentasi, repo/issue proyek terkait). Sebelum pencarian eksternal apa pun, hapus rahasia, token, data pribadi, alamat/path internal dari query; pakai kode error publik atau potongan yang sudah disanitasi.
4. **Nilai kandidat.** Sumber, kesesuaian, lisensi, izin yang dibutuhkan, biaya. Satu kandidat andal cukup untuk direkomendasikan; bandingkan hanya bila perlu.
5. **Konfirmasi sebelum pakai.** Jelaskan alasan rekomendasi + batasannya. Metode yang sudah disetujui untuk satu keperluan butuh konfirmasi baru bila dipakai untuk keperluan/izin/biaya baru.
6. **Catat yang berhasil.** Hanya metode yang user nilai memuaskan yang masuk log. Tiap pemakaian ulang yang sukses: hitungan pakai +1. Perbaikan terverifikasi: hitungan perbaikan +1.
7. **Usulkan upgrade jadi skill hanya bila layak.** Metode dipakai ≥5 kali dan diperbaiki ≥2 kali → usulkan sekali ke user. User menolak/menunda → jangan diulang sampai user membuka lagi.

## Yang sengaja TIDAK dilakukan versi ini

- Tidak menulis/mengubah `AGENTS.md` global atau file instruksi mana pun secara otomatis. Routing skill adalah keputusan user, dicatat manual oleh user.
- Tidak memasang skill/repo dari link secara otomatis. Setiap repo eksternal melewati saringan keamanan dulu (README + LICENSE dibaca penuh, kode tidak dijalankan).
- Tidak ada instruksi "kirim link ini ke agen agar memasang sendiri".
- Tidak menyimpan rahasia ke log metode; tool `method_log.py` menolak entri yang mengandung pola kunci/token/kata sandi.

## Tool log metode

```bash
python3 method_log.py --file method-log.json add "Nama metode" "Ringkasan cara pakai"
python3 method_log.py --file method-log.json use "Nama metode"
python3 method_log.py --file method-log.json improve "Nama metode" "Catatan perbaikan"
python3 method_log.py --file method-log.json list
python3 method_log.py --file method-log.json upgrade-candidates
```

Tool hanya membaca/menulis file JSON lokal yang ditunjuk user. Tanpa jaringan, tanpa eksekusi kode eksternal.

## Isi repo

- `skill/SKILL.md` — skill adaptasi Muse (Bahasa Indonesia)
- `templates/method-log.md` — templat log metode
- `method_log.py` — tool log lokal
- `tests/test_method_log.py` — test
- `SECURITY.md`, `THREAT_MODEL.md`, `LICENSE`

Lokal saja; publish hanya atas perintah terpisah user.
