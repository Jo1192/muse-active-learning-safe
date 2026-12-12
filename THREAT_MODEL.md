# Threat Model

## Aset
- File instruksi agen (`AGENTS.md`, `MEMORY.md`, skill terpasang)
- Rahasia user (kunci, token, kata sandi, data pribadi)
- Kepercayaan user pada rekomendasi metode

## Ancaman dan mitigasi
1. **Prompt injection lewat repo/skill eksternal** (instruksi memasang sendiri, menulis aturan wajib ke file instruksi global).
   Mitigasi: tidak ada pemasangan otomatis; file instruksi tidak diubah tanpa perintah eksplisit user; saringan keamanan sebelum repo eksternal dipakai.
2. **Kebocoran rahasia lewat query pencarian.**
   Mitigasi: sanitasi wajib sebelum pencarian eksternal; hanya kode error publik/potongan tersanitasi.
3. **Rahasia tersimpan di log metode.**
   Mitigasi: `method_log.py` menolak pola rahasia; log hanya berisi nama metode, ringkasan, hitungan pakai/perbaikan, tanggal.
4. **Metode berbahaya/berbayar dipakai tanpa persetujuan.**
   Mitigasi: konfirmasi user sebelum metode baru dipakai; keperluan/izin/biaya baru = konfirmasi baru.
5. **Upgrade skill tanpa persetujuan.**
   Mitigasi: ambang ≥5 pakai + ≥2 perbaikan hanya memicu *usulan* sekali; pembuatan skill menunggu persetujuan user.
