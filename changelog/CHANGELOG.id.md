# Changelog

[Bahasa Indonesia](CHANGELOG.id.md) · [English](CHANGELOG.md) · [Deutsch](CHANGELOG.de.md) · [Français](CHANGELOG.fr.md) · [Русский](CHANGELOG.ru.md) · [Español](CHANGELOG.es.md) · [Polski](CHANGELOG.pl.md) · [Italiano](CHANGELOG.it.md) · [Tiếng Việt](CHANGELOG.vi.md) · [ไทย](CHANGELOG.th.md) · [Filipino](CHANGELOG.fil.md) · [Português](CHANGELOG.pt.md) · [Čeština](CHANGELOG.cs.md)

## 1.0.9

- Lapor Bug sekarang menyertakan foto layar game di dalam log, jadi masalah tampilan lebih mudah dilihat dan diperbaiki. Fotonya hanya ikut bersama log dan tidak pernah tersimpan di galeri.
- Laporan crash palsu diperbaiki: keluar game normal, restart, atau buka-tutup launcher tidak lagi dihitung crash. Kirim log otomatis sekarang hanya terjadi sesudah force close asli.

## 1.0.8

- Spawn Acak baru di Panel Sistem: titik mulai disembunyikan dan posisi diacak saat pertandingan dimulai. Sekutu tetap berdekatan, dan di multiplayer pemilik room yang mengatur sementara tamu mengikuti otomatis.
- Posisi mulai multiplayer sekarang sinkron untuk semua pemain, termasuk yang gabung room manual. Titik spawn, warna pemain, dan tim sama di semua perangkat, lengkap dengan penanda sinkron di lobi.
- Pencarian room diperbaiki: room di Server SEA ditemukan lagi dengan andal, dan permintaan teman sekarang menampilkan badge merah di bubble chat sampai diterima atau ditolak.
- Lapor Bug sekarang bisa mengirim log langsung ke developer dengan keterangan singkat. Kirim otomatis sesudah crash bersifat pilihan dan bawaan mati, dan bagikan file log tetap menyimpan satu zip berisi log baru dan sebelumnya di Download.

## 1.0.7

- Editor Penyesuaian baru di Tools: atur jangkauan, damage, HP, kecepatan, dan biaya 140 unit dan bangunan sampai 10x, lengkap dengan nilai asli dan hasil, pencarian, filter klan, dan profil bernama. Hanya single player.
- Multiplayer selalu memakai stat bawaan. Masuk multiplayer saat Penyesuaian aktif akan restart sekali dengan penjelasan yang jelas; profilmu aktif lagi setelah keluar dan membuka ulang aplikasi.
- Loading lebih cepat: tiap varian stat punya cache sendiri, jadi berpindah antara bawaan, Balance, dan Penyesuaian tidak lagi membangun ulang semuanya.
- Daftar Teman diperbaiki: scroll tidak lagi naik sendiri, dan teman yang mengganti foto profil tidak lagi tampil dobel.
- Double tap memilih unit lebih aman di populasi tinggi, dan semua layar sekarang mengikuti orientasi launcher.

## 1.0.6

- Tonton AI vs AI sudah lengkap. Cara kerjanya: nyalakan "Tonton AI vs AI" di Panel Sistem sebelum Skirmish, pilih AI untuk slot 1 seperti slot lain, lalu mulai pertandingan. Fog terbuka otomatis dan kamu tinggal menonton; kamera, map, dan Stats tetap bisa dipakai. Bonus Insane dan Very Hard mati, supaya pertandingannya adil.
- Kartu Stats AI baru: ketuk ikon Stats untuk melihat beras, air, unit, dan bangunan secara langsung plus 14 statistik pertandingan untuk semua AI. AI yang kalah dicoret, AI terpilih tampil menonjol, dan Menu Jeda ada di dalam kartu. Pertandingan tetap jalan selama kartu terbuka.
- Notifikasi sekarang untuk semua AI, lengkap dengan nama AI dan warna slotnya. Baris stok polos disembunyikan, jadi tidak ada lagi notifikasi tanpa nama.
- Map spectator kotak seperti bawaan game: bisa digeser, diubah ukurannya, disembunyikan, dan diketuk untuk memindah kamera. HUD bawah tetap sembunyi selama menonton; meter FPS tetap tampil.
- Kamera Mixed diperbaiki: cubit untuk zoom datar, usap dua jari ke atas untuk miring 3D, usap ke bawah untuk kembali normal. Mode kamera sekarang 3D, Normal, dan Mixed.
- Bahasa panel dan launcher dirapikan di 13 bahasa. Server SEA sekarang menunjukkan jumlah pemain yang terhubung.

## 1.0.5

- Download from Steam diperbaiki: manifest September yang tepat kini dicek pertama, dan pesan errornya kini jujur menyebut tidak ada versi yang kompatibel di Steam, bukan mengklaim download gagal.
- Freeze lobby multiplayer beberapa detik sesudah masuk room diperbaiki; titik posisi mulai juga tetap tampil selama lobby memuat.
- Label menu dan panel kini membungkus (wrap), tidak terpotong lagi, termasuk slider cheat.
- Toggle baru "Tonton AI vs AI" di panel Sistem: di Skirmish, slot 1 bisa diserahkan ke AI dan kamu hanya menonton. Boost resource Insane/Very Hard mati selama menonton, supaya match-nya adil.

## 1.0.4

- Download from Steam (Experimental): kandidat manifest September–Oktober ditambahkan supaya pemilik game bisa mengambil build yang kompatibel. Setiap kandidat dicek terhadap ukuran dan hash exe yang persis sebelum download penuh dimulai.

## 1.0.3

- Starting Point Selection: ketuk titik di preview map untuk memilih titik spawn kamu, sekutu, AI, dan slot multiplayer. Warna titik mengikuti warna pemain dan tim yang dipilih, dan Sekutu di Dekat memindahkan sekutu ke titik terdekat.
- Scroll daftar map, menu, dan dropdown dengan menyeret teksnya — thumb dan panah scrollbar tetap bisa dipakai.
- Toggle Balance di Tools > Mod: ketuk barisnya untuk melihat semua perubahan unit, pakai pill untuk menyalakan/mematikan (perlu restart).
- Warna lobby menunjukkan room teman, bisa gabung, hampir penuh, dan penuh sekilas.
- Download from Steam (Experimental) kini memeriksa manifest lama untuk build yang kompatibel sebelum mengunduh, dan error Steam ikut di log laporan bug.
- Kelola Mod langsung membuka menu mod, carousel launcher kini 15 screenshot, dan log menjadi logs/battlerealms.log.

## 1.0.2

- Download dari Steam (Experimental): masuk dengan akun Steam milikmu (QR atau password + Steam Guard) untuk mengunduh game milikmu sendiri, lengkap dengan progres, batal/lanjut, dan verifikasi versi. Password tidak pernah disimpan atau dikirim ke server kami; opsi ingat akun hanya menyimpan token terenkripsi di perangkatmu.
- Chat global dan teman: ketuk pesan untuk menerjemahkannya ke bahasa launcher, dan atur ukuran font chat (Kecil / Normal / Besar).
- Profil: pilih Klan dan tersinkron dengan avatar serta daftar online; mengganti Klan tidak lagi mengganti foto profil kustom.
- Bubble balasan sekarang muat di drawer chat dan jendela bebas tanpa terpotong.
- Server SEA nyala secara default di install baru; kalau sebelumnya kamu matikan, tetap mati.
- Dialog update sekarang menampilkan Yang baru sesuai bahasamu, dengan tautan Changelog Lengkap.

## 1.0.1

- Folder picker diperbaiki di Android 10: folder penyimpanan terlihat lagi, dan save/log bisa ditulis ke folder game.

## 1.0.0

- Rilis publik pertama untuk Android 7 ke atas. Bawa folder Battle Realms: Zen Edition milikmu sendiri — tidak ada file game di dalam APK. Folder picker manual, plus deteksi di penyimpanan internal dan Download.
- Campaign, skirmish, dan multiplayer, termasuk tingkat AI Very Hard dan Insane.
- Main online di Server SEA, dengan mode LAN dan Server SEA + LAN, undangan teman ke room, dan status isi room.
- Chat global dan DM teman: teks, gambar, pesan suara, emoji, balasan, mention, reaksi, lapor, dan blokir.
- Profil pemain: nickname, avatar klan atau foto kustom, bio, status kehadiran, daftar online, dan status match langsung dengan waktu berjalan.
- Kontrol sentuh dan shortcut yang bisa diatur, kursor trackpad dengan scroll tepat di tepi layar, lari satu ketuk, dan tombol HP/UI.
- Launcher dan panel dalam game: pengaturan grafis, skala render, palet warna, meter dan grafik FPS, ping, dan indikator baterai.
- Pilihan renderer (ANGLE on Vulkan, Mesa Zink, Android system GLES) dan unduhan driver GPU opsional yang disesuaikan dengan perangkatmu.
- 13 bahasa, intro sumber resmi, dan langsung masuk game.
- Mod manager untuk impor mod dan map, jeda offline dari panel/chat, dan log laporan bug.
- Cheat single-player opsional di balik persetujuan per sesi; terkunci di multiplayer.
