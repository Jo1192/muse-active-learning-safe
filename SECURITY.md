# Security

- Repo ini ditulis tim dari nol; tidak ada kode, script, atau teks upstream yang disalin.
- Tidak ada mekanisme pemasangan otomatis dan tidak ada instruksi untuk mengubah file instruksi global (`AGENTS.md` dan sejenisnya). Perubahan file instruksi selalu keputusan eksplisit user.
- `method_log.py` hanya beroperasi pada file JSON lokal yang ditunjuk lewat `--file`. Tanpa jaringan, tanpa subprocess, tanpa eval/exec.
- Entri log yang mengandung pola rahasia (kunci API, token, kata sandi, seed phrase, private key) ditolak sebelum ditulis.
- Pencarian eksternal dalam alur skill wajib disanitasi: tanpa rahasia, data pribadi, alamat/path internal.
- Repo/skill eksternal yang ditemukan lewat alur ini tetap melewati saringan keamanan tim sebelum dipakai: README + LICENSE dibaca penuh, tarball codeload, kode tidak dijalankan, `scripts/` tidak disalin.
