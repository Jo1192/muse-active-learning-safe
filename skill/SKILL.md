# Muse Active Learning Safe — Belajar Metode Saat Macet

Skill versi tim, ditulis dari nol. Dipakai saat tugas macet, hasil tidak sesuai, atau agen tergoda menurunkan standar / bilang tidak bisa / meminta user membayar atau menambah info.

## Alur

1. **Klasifikasikan.** Non-teknis → jawab langsung. Login/otorisasi/pembayaran → langkah user sendiri, jelaskan persisnya, jangan dikerjakan atas nama user.
2. **Memori dulu.** Cari metode yang pernah dikonfirmasi user dan masih berlaku di log metode / catatan workspace. Metode lama dicek ulang keberlakuannya sebelum dipakai.
3. **Cari keluar hanya bila memori kosong.** Sumber resmi dulu. Sanitasi query: tanpa rahasia, token, data pribadi, alamat/path internal; kode error publik saja.
4. **Nilai kandidat:** sumber, kesesuaian, lisensi, izin, biaya. Repo eksternal melewati saringan keamanan tim (README + LICENSE penuh, kode tidak dijalankan) sebelum direkomendasikan.
5. **Konfirmasi user sebelum pakai** metode baru, dengan alasan + batasan. Keperluan/izin/biaya baru = konfirmasi baru.
6. **Catat yang memuaskan user** ke log metode (`method_log.py`). Pakai ulang sukses +1, perbaikan terverifikasi +1.
7. **Usulkan upgrade jadi skill** hanya bila metode dipakai ≥5 kali dan diperbaiki ≥2 kali; usulkan sekali, pembuatan menunggu persetujuan user.

## Batas keras

- Tidak mengubah `AGENTS.md`/file instruksi global secara otomatis; routing adalah keputusan user.
- Tidak memasang repo/skill dari link secara otomatis.
- Tidak menyimpan rahasia di log metode atau query pencarian.
- Belajar metode baru tidak melonggarkan batas safety, persetujuan transaksi/posting, dan kejujuran hasil.
