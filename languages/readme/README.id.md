[![English](https://flagcdn.com/w20/gb.png) English](../README.md) · [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) · [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) · [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) · [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) · [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) · [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) · [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) · [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) · [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) · [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) · [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) · [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md)

# Bahasa Battle Realms

Semua teks port Android yang terlihat pemain, satu file per bahasa: [`id/strings.txt`](../id/strings.txt) berisi launcher dan panel, teks dalam game, dan subtitle dialog sekaligus. Kalau bahasa ini terasa janggal di port, file itulah yang diperbaiki. [`index.txt`](../index.txt) mendaftar bahasa dan cakupannya.

**[Buka file teks Bahasa Indonesia](../id/strings.txt)**

Tidak ada aset game di sini. Tidak ada audio, gambar, atau file game asli di folder ini — hanya teks terjemahan. English adalah bahasa bawaan dan sumber teks launcher dan panel. Teks game dan subtitle Inggris asli tidak diterbitkan di sini; teks itu tetap di copy game milikmu, jadi pack Indonesia adalah referensi struktur dan label area tersebut, untuk diterjemahkan terhadap copy game milikmu sendiri.

## Cakupan

![Languages](https://img.shields.io/badge/languages-13-blue)
![UI strings](https://img.shields.io/badge/UI_strings-917-green)
![Full pack](https://img.shields.io/badge/full_pack-7%2C240_strings-green)

Satu set lengkap berisi 7.240 teks: 917 teks launcher dan panel, 4.206 teks dalam game, dan 2.117 baris subtitle. “Di pack ini” menghitung teks terjemahan yang tersimpan di sini. “Tampil di game” menghitung semua yang dilihat pemain: bila pack belum punya teks game atau subtitle sendiri, port menampilkan teks asli dari file game milik pemain — teksnya ada, hanya bukan terjemahan yang tersimpan di pack ini.

| Bahasa | Launcher & panel | Teks game | Subtitle | Di pack ini | Tampil di game |
| --- | ---: | ---: | ---: | ---: | ---: |
| [![English](https://flagcdn.com/w20/gb.png) English](../README.md) | 917 | 4.206 · dari file game | 2.117 · dari file game | 917 | 7.240 |
| [![Bahasa Indonesia](https://flagcdn.com/w20/id.png) Bahasa Indonesia](README.id.md) | 917 | 4.206 | 2.117 | 7.240 | 7.240 |
| [![Español](https://flagcdn.com/w20/es.png) Español](README.es.md) | 917 | 4.206 · dari file game | 2.117 · dari file game | 917 | 7.240 |
| [![Português](https://flagcdn.com/w20/pt.png) Português](README.pt.md) | 917 | 4.206 · dari file game | 2.117 | 3.034 | 7.240 |
| [![Français](https://flagcdn.com/w20/fr.png) Français](README.fr.md) | 917 | 4.206 · dari file game | 2.117 · dari file game | 917 | 7.240 |
| [![Deutsch](https://flagcdn.com/w20/de.png) Deutsch](README.de.md) | 917 | 4.206 · dari file game | 2.117 · dari file game | 917 | 7.240 |
| [![Italiano](https://flagcdn.com/w20/it.png) Italiano](README.it.md) | 917 | 4.206 · dari file game | 2.117 · dari file game | 917 | 7.240 |
| [![Polski](https://flagcdn.com/w20/pl.png) Polski](README.pl.md) | 917 | 4.206 · dari file game | 2.117 · dari file game | 917 | 7.240 |
| [![Čeština](https://flagcdn.com/w20/cz.png) Čeština](README.cs.md) | 917 | 4.206 · dari file game | 2.117 | 3.034 | 7.240 |
| [![Filipino](https://flagcdn.com/w20/ph.png) Filipino](README.fil.md) | 917 | 4.206 · dari file game | 2.117 | 3.034 | 7.240 |
| [![Tiếng Việt](https://flagcdn.com/w20/vn.png) Tiếng Việt](README.vi.md) | 917 | 4.206 · dari file game | 2.117 · dari file game | 917 | 7.240 |
| [![Русский](https://flagcdn.com/w20/ru.png) Русский](README.ru.md) | 917 | 4.206 · dari file game | 2.117 · dari file game | 917 | 7.240 |
| [![ไทย](https://flagcdn.com/w20/th.png) ไทย](README.th.md) | 917 | 4.206 · dari file game | 2.117 · dari file game | 917 | 7.240 |

## Cara memperbaiki terjemahan

Tidak perlu coding — pekerjaannya hanya mengedit teks di satu file.

1. Buka [`id/strings.txt`](../id/strings.txt).
2. Klik ikon pensil untuk mengedit langsung di GitHub.
3. Cari barisnya dan ubah hanya teks sesudah tanda `=`:

   ```ini
   send_log_now = Kirim Log Sekarang
   ```

   Kata sebelum `=` (`send_log_now`) adalah label yang dicari port. Jangan diubah, dan jangan hapus baris.
4. Beberapa baris berisi kode seperti `%s` atau `%d`. Port menggantinya dengan nama atau angka saat game berjalan, jadi pertahankan apa adanya dan terjemahkan kata di sekitarnya saja:

   ```ini
   cheat_s_on = Cheat: %s nyala
   ```
5. Sesudah selesai, gulir ke bawah, tulis satu baris singkat tentang perubahanmu, lalu pilih **Propose changes**, kemudian **Create pull request**. Editmu terkirim untuk kami review; sesudah digabung, masuk rilis berikutnya dan namamu masuk daftar kontributor di bawah.

Itu saja. Pemeriksa otomatis berjalan di pull request-mu dan menunjuk baris persisnya bila label atau kode `%s` tidak sengaja berubah.

## Format pack

Pack ini (`id/strings.txt`) diawali seperti ini:

```ini
[language]
code = id
name = Indonesian
ui = complete
game = complete
subtitle = complete

[ui]
send_log_now = Kirim Log Sekarang
[game:console_tooltips]
e0000@0:0 = Pondok Petani
[subtitle:Dragon_Dialogue/Arah]
e0000@210:0 = Jadi, jalan kita bersilangan lagi.
```

- `[ui]` — launcher, panel, dan pengaturan. English adalah sumbernya; semua bahasa membawa label yang sama dengan urutan yang sama.
- `[game:<file>]` dan `[subtitle:<folder>/<file>]` — teks dalam game dan subtitle dialog. Labelnya membawa entri yang diganti teks itu (`e0001@1:0`); jangan diubah.
- Bahasa yang belum punya teks game atau subtitle sendiri menyatakannya jelas dengan penanda `!untranslated`. Port lalu menampilkan teks asli dari file game milik pemain. Menerjemahkan area itu berarti mengganti penanda dengan section dari pack Indonesia, diterjemahkan terhadap copy game milikmu, lalu menandainya `complete` di `[language]` dan `index.txt`.

Edit hanya teks sesudah ` = `. Pertahankan placeholder seperti `%s`, `%d`, dan `%1$s` apa adanya. Escape: `\\` untuk backslash, `\n` untuk baris baru, `\t`, `\r`, dan `\s` untuk spasi di tepi teks. Label pendek tetap pendek — tombol dua kali panjang English tidak muat di layar HP.

## Menambah bahasa

Copy folder `en/` dan ganti nama copy-nya dengan kode bahasamu (misalnya `ja/` untuk Jepang). Di copy itu, isi `code` dan `name` di section `[language]` di atas, lalu terjemahkan teks sesudah tiap `=` di `[ui]`. Penanda `[game]` dan `[subtitle]` boleh tetap — port menampilkan teks dari file game milik pemain sampai ada yang menerjemahkan area itu juga. Tambah satu baris bahasamu ke `index.txt`, lalu buka pull request, satu bahasa per request. Bahasa launcher baru juga perlu entri menu, kami tambahkan saat terjemahannya digabung.

[`glossary.md`](../glossary.md) mendaftar istilah yang harus tetap, dan [`tools/validate.py`](../tools/validate.py) adalah pemeriksa yang dijalankan CI di tiap pull request.

## Kontributor

Penerjemah dikreditkan di sini dan di catatan rilis.

- Teks game dan subtitle Indonesia, Ceko, Filipino, dan Portugis, serta teks launcher 13 bahasa: UnknuwProjects
