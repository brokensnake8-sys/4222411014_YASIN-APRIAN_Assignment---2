# Panduan Kontribusi

## Branch
- `main` selalu berisi kode yang stabil. Jangan push langsung ke `main`.
- Buat branch dari `main` dengan pola:
  - `feature/<nama-fitur>`, contoh `feature/anti-windup`
  - `fix/<nama-bug>`
  - `docs/<topik>`

## Format commit (Conventional Commits)

```
<tipe>(<lingkup>): <deskripsi singkat>
```

| Tipe | Dipakai untuk |
|---|---|
| `feat` | Fitur baru |
| `fix` | Perbaikan bug |
| `tune` | Perubahan parameter kendali (sertakan nilai dan dasar ujinya) |
| `test` | Menambah atau memperbaiki pengujian |
| `refactor` | Perombakan tanpa mengubah perilaku |
| `docs` | Dokumentasi |
| `ci` | Pipeline CI/CD |
| `chore` | Perawatan lain (struktur, konfigurasi) |

Lingkup menunjukkan lapisan sistem: `fw` (firmware), `ctrl` (kendali), `sim` (simulasi), `nav`, `perception`.

## Pull Request
1. Pastikan `python -m pytest -v test` lulus di komputer sendiri.
2. Buka PR ke `main` dan isi template (masalah, solusi, pengujian).
3. Tunggu workflow `robot-ci` berstatus hijau.
4. Minta minimal satu rekan untuk review. Untuk kode kendali, perhatikan batas keluaran dan perilaku saat sensor bermasalah.
5. Merge setelah disetujui.

## Rilis
- Versi mengikuti SemVer `vMAJOR.MINOR.PATCH`.
- Perbarui `CHANGELOG.md`, lalu buat tag beranotasi: `git tag -a v0.1.0 -m "..."`.
