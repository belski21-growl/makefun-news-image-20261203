# Build log: news-image-20261203

Entry: "Thursday 3 December 2026: The World in One Day".
Competition: news-image-20261203 ($100 top 50, fee $0).
Deadline: 5 Dec 2026 07:00 WIB (2026-12-05T00:00:00Z).
Built: 4 Dec 2026, 06:50-08:30 WIB (approx), by the builder subagent.

## Skills used

- makefun 1.5.234
- image-entry (static image entry recipe)
- news-image-frontpage (dense front page + story verification)
- makefun-transcript-gate 1.0.0
- makefun_reproduces_ceiling 1.0.0
- makefun-kit-fresh-check 1.0.0 (preflight; kit level 94, downloaded 3 Dec 06:12)
- makefun-recording-seal 1.0.0
- makefun-top10-analysis 1.1.0
- makefun-entry-differentiation 1.0.0
- Playbook: news-image-playbook.md (ROUND 1 = BEST SHOT)
- Analysis: top10-analysis.md (276 lines) + top-images/ (rank 1-10, 50, 100, 1000, 5000)

## Architecture

main.py is stdlib-only (the grader runs plain python 3.13, no Pillow).
It draws the whole 1024x1024 page with a small software rasterizer
(rects, lines, circles, polygons, vertical gradients) plus a grayscale
bitmap font atlas and a hand-rolled PNG encoder (zlib + struct).
No network at run time. Two runs write byte-identical files.

font.bin is a build-time data asset, NOT copied from anywhere: it is
generated from the system DejaVu fonts (DejaVuSerif-Bold, DejaVuSerif,
DejaVuSans-Bold) by /tmp/genfont.py (durable copy at
~/workspace/scratch/genfont-news-image-20261203.py), which renders
printable ASCII glyphs to grayscale bitmaps with PIL on the build VM
only. The entry reads font.bin with plain open(). Sizes in the atlas:
serif_bold 58/52/30/28/26/17, serif 13/12/11/10, sans_bold 15/12/11/10/9.
font.bin is 411,728 bytes, 1425 glyph records, binary (0 counted lines).

## Reproduces ceiling (computed after writing, real line counts)

- main.py: 1170 lines, all authored fresh via file tools.
- README.md: 47 lines, authored fresh (written in 2 messages).
- build-log.md: 139 lines, authored fresh (written in 3 messages).
- LICENSE: MIT, 23 lines, excluded from the denominator (starter text).
- font.bin: binary, 0 lines.
- No *.min.js.
- Total counted: 1170 + 47 + 139 = 1356 lines.
- Authored: 1356 lines (every counted line was written fresh by this
  session via file tools, in many separate assistant messages).
- Ceiling = 1356 / 1356 = 100.0% (verified with the ceiling.py calculator).
  Gate G (>=50%) PASS. Site minimum (>=30%) PASS.

## Story verification (independent check, 4 Dec 07:00-07:45 WIB)

The 15 ATTESTED stories #23-38 from top10-analysis.md were verified
independently against primary sources (Reuters/AP/BBC/Yonhap and others).
Result: 7 PASS, 9 FAIL. The 9 failures were dropped and replaced with
9 verified Thursday stories. The 9 dropped stories moved to the DATE
CHECK footer as 29 Nov-2 Dec exclusions.

DROPPED (failed date check, first reported 29 Nov-2 Dec):
- #23 Rubio/NATO statement (Wed 2 Dec, not Thu)
- #24 UK sanctions on Rassvet (Wed 2 Dec; the Thu event is the launch)
- #25 US Supreme Court AR-15 hearing (Wed 2 Dec)
- #31 ECOWAS $873M arrears (Mon 30 Nov)
- #34 Rwanda lenacapavir launch (Sun 29 Nov)
- #35 Iran inflation 85.8% (Sun 29 Nov; also a toman/rial unit error)
- #36 Baja California floods (Tue-Wed 1-2 Dec)
- #37 Congo Kivu, FRN takes Luvungi (Sun-Mon 30 Nov-1 Dec)
- #38 Houthi claim of 124 Saudi strikes (Wed 2 Dec, X post; borderline,
  dropped under the strict first-reported rule)

REPLACEMENTS (all first reported Thu 3 Dec, primary source):
- #23 Spain bans outdoor poultry over bird flu (Reuters, Europe)
- #24 Russia launches 3rd Rassvet satellite batch (Moscow Times, Europe)
- #25 Trump: US must cut rates, spoke to Fed chief Warsh (Reuters, N. America)
- #31 Ethiopia votes to switch to presidential system (Reuters, Africa)
- #34 CPJ: rebels threaten 6 journalists in South Kivu (CPJ, Africa)
- #35 Syrian officers die in Saudi training accident (Reuters, Middle East)
- #36 BHP approves $8.7B Vicuna copper mine in Argentina (BHP, Lat. America)
- #37 Philippine top court orders Senate to answer Duterte case
  (BusinessWorld, SE Asia)
- #38 Vietnam signs $500M ADB loan for private sector (ADB, SE Asia)

FINAL 38, 10 regions (reconciled, sums to 38):
Europe 6, East Asia 3, South Asia 3, SE Asia 3, Oceania 2,
Middle East 6, Africa 4, North America 7, Latin America 3, World 1.
Note: the region bar shifted from the analysis draft (SE Asia 1 to 3,
Middle East 6 stays 6, Africa 5 to 4) because the two spare slots were
filled from SE Asia. The strip still reads "38 STORIES - 10 REGIONS".
The Clipper flyby is a time marker (numbers strip + timeline), not a
numbered story.

Wednesday stories kept in ALSO ON carry an honest WED tag (the entry's
one visible differentiator): #6 Mauritania (toll disputed), #16 UN famine
warning, #20 Pope, #21 Epstein bill, #22 Fort Hood. The Kyiv hero dek
notes "Wed toll 24", the climate panel notes "data out Wed", the Gaza
panel notes "Boy, 5, drowned Wed", the Haiti panel notes "launched Wed".

## Deterministic test (venv without PIL, python -P -s)

- Run 1: exit 0, 197,728 bytes, 1024x1024.
- Run 2: exit 0, 197,728 bytes, 1024x1024.
- sha256 (both runs, identical):
  66a2ebbcf23374552d49d31c9517363b824a0bbdf9c9ef12ba041721ec0eabe5
- PNG validated: SOI/EOI present, full zlib decode to 3,146,752 bytes
  (1024 rows x (1 + 1024x3)), dimensions 1024x1024, under 1 MiB.
- Runtime ~0.25 s per run (limit 60 s).

## Visual review (builder looked at the render, full size + 300px)

Fixed during review (all verified by re-render):
- Masthead title 58px overlapped the strip; reduced to 52px, strip clear.
- Numbers strip big numbers were missing (size 28 not in the first
  font atlas); regenerated the atlas with all sizes used, numbers now
  visible; one label wrapped to 2 lines and spilled, fixed by narrowing
  the label column.
- Timeline ran past the right edge; dropped the Clipper item (already
  in the numbers strip) and shortened labels, now fits.
- "TO PYONGYANG" sign was cut (87px text on an 80px board); board
  widened to 88px, label set to 9px, now fully visible.
- Huang chip overflowed its 52px illustration by 15px and covered the
  "TECH" kicker; chip resized to the illustration height, kicker clear.
- Climate "+2C" scene text was cut and redundant with the badge; removed.
- Panel kickers and the footer disclaimer were missing (sizes 9 and 10
  not in the first atlas); atlas regenerated, both now visible.
- ALSO ON #37 was 33px too wide for its column; headline shortened.

Remaining known nits (visible, accepted):
- Panel source + badge rows are tight in a few panels (readable, no overlap).
- The world map is a rough hand-drawn outline; continents are
  recognizable and pins 1-13 are placed at approximate locations.
- Dark fraction is about 22% (navy masthead + numbers strip + footer,
  plus two dark panel illustrations), just above the playbook 11-21%
  guide; the navy bands are part of the winning template (rank 1 has
  the same structure), so this was kept.
- At 300px the page structure and hero headlines read clearly; the
  smallest text (ALSO ON, DATE CHECK) is not legible at that size,
  same as the top entries.

## Fix round (Goldfish r1: B1 + M1 + M2) - 4 Des 2026 ~07:35 WIB

Review: goldfish-review-r1.md (verdict LAYAK LANJUT BELUM LAYAK SUBMIT,
1 blocker B1 + M1/M2 murah). Scope ronde ini HANYA B1+M1+M2; M3/M4/M5
tidak dikerjakan (ronde berikut kalau re-review masih minta).

### B1 - baris sumber panel vs baris kedua dek

Perubahan di draw_panel (main.py): leading dek 14 ke 13, dan baris
sumber digeser ke bawah. Goldfish meminta y+144 persis; yang dipakai
y+140, karena y+144 TERBUKTI merusak baris 1 (lihat bawah). Bukti
geometri (diukur dari font.bin, bukan kira-kira): panel h=140, baris
1 di y=438 dan baris 2 di y=578 (rapat, tanpa celah); tinta sumber
sans bold 10 setinggi 7 px di atas baseline; tiap scene diawali
_sky yang mengisi penuh rect ilustrasi secara opaque, dan scene baris
2 digambar SETELAH teks baris 1. Jadi sumber baris 1 yang baseline-nya
melewati y+140 akan terhapus bagian bawahnya oleh scene baris 2.

- Render pertama dengan y+144: crop-zoom 4x panel 4 dan 5
  menunjukkan baris sumber baris 1 terpotong setengah ("REUTERS -
  ANI" dan "COPERNICUS - WMO" hanya tampak pita atas hurufnya,
  badge CONFIRMED/REPORTED ikut terpotong). Cacat baru, lebih parah
  dari overlap yang diperbaiki. Render y+144 dibuang.
- y+140 adalah nilai maksimum yang muat: tinta sumber 133..140,
  ujung bawah tepat di batas panel (clip 0). Celah terukur per panel
  (dek baris 2 ke tinta sumber): panel 4: 2 px, 5: 2 px, 6: 1 px,
  7: 1 px, 8: 1 px, 9: 1 px, 10: 1 px, 11: 2 px, 12: 4 px, 13: 1 px.
- Satu pengecualian terukur: panel 7 sumber "WSJ - COINDESK",
  huruf J DejaVu turun 2 px di bawah baseline, jadi ujung kait J
  rata 2 px di batas panel. Di crop 4x J tetap terbaca jelas
  sebagai J; di full-size tidak kelihatan. Diterima, dicatat di sini.

Verifikasi crop-zoom 4x (dilihat langsung, bukan klaim): 10 strip
baris sumber panel 4-13, semua BEBAS overlap (tidak ada satu glyph
pun bersentuhan antara dek baris 2 dan baris sumber) dan tidak ada
satu pun baris sumber yang terpotong, kecuali kait J panel 7 di atas.
Panel 9 ("YONHAP - REUTERS" vs "luxury gifts; total 9 years.") dan
panel 10 ("REUTERS - SPA" vs "hits Olaya block; 4 hurt.") bersih,
sesuai yang diminta Goldfish; panel 11-13 juga bersih.

### M1 - toll Wed 24 = angka nasional

Dek hero 1 diubah dari "Wed toll 24 dead" menjadi "Wed toll 24
nationwide" (teks penuh: "Third straight daytime strike; Wed toll
24 nationwide, 90+ hurt; embassy and Opera hit."). Dipilih varian
ini supaya semua fakta tetap ada: "straight" tetap, "embassy and
Opera hit" tetap, hanya tambah "nationwide". Diuji wrap (w=322,
serif 13): 2 baris, tidak ada yang terpotong. Verifikasi crop 3x:
dek hero 1 terbaca penuh 2 baris, layout hero tidak rusak.

### M2 - 40 penangkapan itu operasi bandara

Dek panel 13 diubah dari "Sea assault launched Wed, announced Thu;
40 arrested." menjadi "Sea assault Wed, announced Thu; 40 arrested
near airport." Kata "launched" dibuang supaya muat 2 baris (w=188,
serif 12); semua fakta tetap ada, dan "near airport" menegaskan
penangkapan itu bukan di Carrefour. Varian Goldfish "40 arrested
near airport" dengan "launched" dipertahankan butuh 3 baris dan
baris ketiganya terbuang (dlines[:2]), jadi tidak dipakai. Verifikasi
crop 3x blok teks panel 13: kicker, headline 2 baris, dek 2 baris,
dan baris sumber semua bersih.

### Uji deterministik (venv tanpa PIL, python -P -s)

- Run 1: exit 0, 197.581 byte, 1024x1024.
- Run 2: exit 0, 197.581 byte, 1024x1024.
- sha256 (kedua run, identik):
  d4544656c9088e95f73806c15eaff04a27c6cc77ad8b98aec10820085ef3c436
- PNG divalidasi: SOI/EOI ada, decode zlib penuh 3.146.752 byte
  (1024 baris x (1 + 1024x3)), dimensi 1024x1024, di bawah 1 MiB.
- Preview baru: ~/workspace/makefun/tmp-workspace/
  news-image-20261203-entry.png (sha sama dengan di atas).
- main.py tetap stdlib-only (import os/struct/sys/zlib saja).

### Catatan yang tidak diubah (di luar scope ronde ini)

- Dek panel 5 tetap membuang baris ketiga "strongest." (wrap 3
  baris di w=188, dlines[:2]); sudah begitu sejak build awal,
  Goldfish tidak mem-flag, tidak disentuh di ronde ini.
- M3 (WHY IT MATTERS), M4 (ilustrasi hero Kyiv), M5 (pin 7/8
  bertumpuk) belum dikerjakan, sesuai perintah ronde ini.

## Fix round 2 (Goldfish r2: M3 + M4 + M5 + m6 + 2 tambahan user) - 4 Des 2026 ~13:15-14:00 WIB

Review: goldfish-review-r2.md (verdict LAYAK SUBMIT, estimasi rank
40-90, top-50 30-40%). Perintah user 13:13 WIB: "Gas semua M nya"
plus 2 tambahan: (A) bedain highlight per tier supaya jelas bagian
atas/tengah/bawah, (B) rapihkan tulisan kecil warna hitam, tengah
(dek panel) dan bawah (ALSO ON + DATE CHECK + label peta) yang
paling tidak beraturan. Scope ronde ini SEMUA M + A + B. Leading dek
panel (13) dan posisi baris sumber (y+140) TIDAK digeser, sesuai
aturan keras (B1 bersih, y+144 terbukti merusak).

### M3 - dek hero berakhir dengan klausa konsekuensi

Ketiga dek hero ditulis ulang, masing-masing berakhir dengan satu
klausa konsekuensi terverifikasi, tetap 2 baris (w=322, serif 13,
diuji wrap sebelum dipakai):

- Hero 1: "Third straight daytime strike; Wed toll 24 nationwide;
  Kyiv daytime now a front line." Klausa "Kyiv daytime now a front
  line" didukung pola serangan siang hari ketiga berturut-turut di
  Kyiv (sumber yang sama dengan cerita hero 1). Kata "embassy and
  Opera hit" dibuang supaya muat 2 baris; "nationwide" dari M1 tetap.
- Hero 2: "First state visit in 44 years ends Thu; Tianjin tour,
  tea with Xi; ties with Beijing deepen." Klausa "ties with Beijing
  deepen" sesuai saran Goldfish (Reuters/Yonhap).
- Hero 3: "26 Aug floods; toll 5,366, 623 foreigners, 19 nations;
  families can claim death certificates." Klausa "families can
  claim death certificates" adalah konsekuensi hukum langsung dari
  deklarasi NDRRMA (saran Goldfish AP/CNN). "Three months after
  the" dibuang supaya muat 2 baris.

Verifikasi crop 2x hero 1-3: ketiga dek terbaca penuh 2 baris,
klausa konsekuensi kelihatan di akhir baris 2.

### M4 - ilustrasi hero 1 Kyiv diperkaya

scene_kyiv ditambah tiga elemen, badge "4 KILLED" dan headline
dipertahankan:

- Bendera Ukraina di tiang di atas atap mall kiri (biru (0,87,184)
  atas, kuning (255,215,0) bawah, 24x14 px, tiang 20 px).
- Fasad retak: poligon jagged gelap (48,44,40) di tengah mall
  (lebar 28 px, tinggi 26 px) + 3 segitiga puing di dasar fasad.
- Kolom asap kedua: 3 lingkaran abu-abu (150,148,142) di atas
  retakan, di samping kolom asap lama.

Verifikasi crop 2x hero 1: bendera biru-kuning jelas di atap mall,
fasad retak hitam kelihatan di tengah mall, dua kolom asap kelihatan,
badge "4 KILLED" utuh. Hero 2 Kim dan hero 3 Nepal TIDAK diubah.

### M5 - pin 7 dan 8 dipisah + semua overlap pin diperbaiki

Peta diperiksa dulu (diukur jarak pusat antar pin): pin 7-8 hampir
bersentuhan (celah ~1,5 px), pin 2-9 OVERLAP (jarak 9,5 px), pin 1-11
bersentuhan (16 px), pin 4-3 OVERLAP (10,8 px). Koordinat PINS baru:
1:(175,40), 2:(238,44), 3:(226,60), 4:(212,74), 5:(140,105),
6:(137,72), 7:(74,44), 8:(98,50), 9:(258,52), 10:(192,66),
11:(166,62), 12:(274,111), 13:(90,72). Jarak pusat minimum kini
19,8 px (pasangan 3-4), radius pin 8 px, jadi tidak ada lagi yang
bersentuhan atau overlap. Angka semua pin tetap terbaca.

Verifikasi crop 3x peta: pin 7 dan 8 terpisah jelas dengan celah
kelihatan; pin 1-3 merah, pin 4-13 biru (lihat tambahan A); semua
angka pin terbaca.

### m6 - dark fraction di bawah 21%

- scene_climate latar NAVY (26,43,74) diganti CLIMATE_BG steel blue
  (66,96,138). Isi grafik dan angka tidak diubah. Daerah panel 5:
  piksel gelap (lum<60) turun dari 4.775 jadi 0.
- scene_bitcoin latar (38,38,44) diganti (64,64,72), grid
  (70,70,78) jadi (100,100,112) supaya tetap kelihatan. Panel 7
  tetap terbaca sebagai grafik gelap, garis merah dan koin emas
  tetap jelas.
- Dark fraction keseluruhan (lum<60): lama 21,61% jadi 20,56%.
  (lum<80): lama 25,5% jadi 23,84%. Target di bawah 21% TERCAPAI.
- Catatan: highlight tier sempat memakai NAVY (lum ~42) untuk
  badge/pill/kicker/pin/rule tengah, dan dark fraction malah naik
  ke 23,06%. Diganti TIER_BLUE (64,110,168) (lum ~104) supaya
  highlight tengah tidak menambah piksel gelap. Lihat tambahan A.

### Tambahan user A - highlight beda per tier

Tiga tier kini punya penanda yang beda jelas:

- ATAS (3 hero): badge nomor MERAH, stat pill MERAH, kicker MERAH,
  plus rule GOLD 3 px di y=184 (di atas hero).
- TENGAH (10 panel): badge nomor TIER_BLUE (64,110,168), stat pill
  TIER_BLUE, kicker TIER_BLUE, plus rule TIER_BLUE 3 px di y=434
  (di atas panel).
- BAWAH (peta + ALSO ON + DATE CHECK): pin peta 1-3 MERAH (hero),
  4-13 TIER_BLUE (panel); header "WHERE IT HAPPENED", "ALSO ON
  THURSDAY 3 DECEMBER", "NOT 3 DECEMBER, LEFT OUT:" tetap MERAH.

Palet tetap krem + serif + navy; struktur template tidak dirombak.
Verifikasi full-size: gold rule kelihatan di atas hero, blue rule
kelihatan di atas panel, badge/pill/kicker panel biru beda jelas
dari badge/pill/kicker hero yang merah.

### Tambahan user B - tulisan kecil dirapihkan

Verifikasi awal menemukan 3 pemotongan teks yang selama ini tidak
kelihatan (wrap 3 baris, hanya 2 yang digambar):

- Panel 8 headline "Nvidia's Huang faces Senate on chips" membungkus
  3 baris, kata "chips" terpotong. Diperbaiki jadi "Nvidia Huang
  faces Senate on chips" (P8A, 2 baris).
- Panel 11 headline "Storm floods 20,000 tents in Gaza" membungkus
  3 baris, kata "Gaza" terpotong. Diperbaiki jadi "Gaza storm floods
  20,000 tents" (P11B, 2 baris).
- Panel 5 dek "Copernicus 2.05C, data out Wed; WMO: El Nino
  strongest." membungkus 3 baris, kata "strongest." terbuang.
  Diperbaiki jadi "Copernicus 2.05C, data out Wed; El Nino
  strongest." (P5C, 2 baris; WMO tetap dikredit di baris sumber).
  Ini sekaligus menutup catatan lama "dek panel 5 membuang baris
  ketiga strongest." dari ronde 1.

TENGAH (dek panel): pemotongan di atas diperbaiki, alignment dan
jarak antar baris tidak diubah (leading 13 tetap, sumber y+140
tetap). Verifikasi crop 3x panel 5, 7, 8, 9, 11: headline dan dek
terbaca penuh 2 baris, baris sumber tidak overlap (B1 tetap bersih).

BAWAH (ALSO ON + DATE CHECK + label peta): draw_bottom diubah.

- ALSO ON: source + tag kini di-right-align ke kolom tetap (tag di
  tepi kanan kolom, source tepat di kiri tag), headline dipendekkan
  ke ruang sebelum kolom source. Sebelumnya source + tag menempel
  tepat setelah headline (x bervariasi per baris) sehingga kolom
  kelihatan tidak beraturan. Kini kolom source/tag rata kanan dan
  rapih. Uji wrap: 0 headline ALSO ON yang dipotong. Satu headline
  yang kepanjangan diperpendek: #25 "Trump: US must cut rates,
  spoke to Warsh" jadi "Trump: cut rates, spoke to Warsh" (inti
  tetap: Trump, rate cuts, Warsh).
- DATE CHECK: word wrap + strip dash menggantung (hapus "- " di
  awal baris kecuali baris pertama, hapus " -" di akhir baris).
  Hasil 4 baris, tidak ada baris yang diawali atau diakhiri dash
  menggantung, isi DATE CHECK tidak diubah. Satu artefak wrap:
  item "UK Rassvet sanctions Wed" terbelah di ujung baris 3 dan
  awal baris 4 ("Wed" di awal baris 4), diterima karena isi tetap
  lengkap dan terbaca dalam konteks. Percobaan wrap per item
  (item-boundary) menghasilkan 5 baris dan baris ke-5 terbuang,
  jadi tidak dipakai.
- Label peta "Pins 1-13 = story numbers..." tidak diubah.

Verifikasi crop bottom full-width: kolom ALSO ON rata kanan rapih,
DATE CHECK 4 baris bersih tanpa dash menggantung, label peta terbaca.

### Catatan koreksi selama ronde 2

- Baris sumber panel sempat diusulkan y+144 (Goldfish r1) dan
  terbukti merusak; ronde 2 TIDAK menggesernya (tetap y+140).
- Dek panel sempat diganti BODY ke INK supaya lebih kontras, tapi
  INK menambah ~2.600 piksel gelap (tepi antialias glyph jatuh di
  bawah lum 60) dan dark fraction naik. Dikembalikan ke BODY.
  Keterbacaan tengah sudah diperbaiki lewat pemotongan headline/dek,
  bukan lewat warna dek.
- DATE CHECK sempat salah strip: ln[3:] dan ln[:-3] memotong huruf
  ("Gaza" jadi "aza", "Dec" jadi "De"). Diperbaiki ke ln[2:] dan
  ln[:-2] ("- " dan " -" masing-masing 2 karakter). Verifikasi:
  tidak ada kata yang hilang.

### Uji deterministik (venv tanpa PIL, python -P -s)

- Run 1: exit 0, 197.730 byte, 1024x1024.
- Run 2: exit 0, 197.730 byte, 1024x1024.
- sha256 (kedua run, identik):
  759fa059c5113626fd032829175673c4fad93d57a0ed079f36218dbdf9ae230f
- PNG divalidasi: SOI/EOI ada, decode zlib penuh 3.146.752 byte
  (1024 baris x (1 + 1024x3)), dimensi 1024x1024, di bawah 1 MiB.
- Preview baru: ~/workspace/makefun/tmp-workspace/
  news-image-20261203-entry-r2.png (sha sama dengan di atas).
- main.py tetap stdlib-only (import os/struct/sys/zlib saja).
- 0 em dash dan 0 en dash di semua file.

### Verifikasi visual ronde 2 (dilihat langsung, bukan klaim)

- Full-size 1024x1024: struktur lengkap, masthead, numbers strip,
  timeline, 3 hero, 10 panel, peta + pin 1-13, ALSO ON #14-38,
  DATE CHECK, footer. Tier atas/tengah/bawah beda jelas.
- Crop 2x hero 1: bendera Ukraina biru-kuning di atap mall, fasad
  retak hitam di tengah mall, 2 kolom asap, badge "4 KILLED" utuh,
  dek 2 baris dengan klausa konsekuensi terbaca.
- Crop 3x peta: pin 7 dan 8 terpisah jelas, pin 1-3 merah, pin
  4-13 biru, semua angka terbaca, tidak ada overlap.
- Crop 3x panel 5: latar steel blue lebih cerah, bar + termometer
  jelas, dek "El Nino strongest." lengkap, sumber tidak overlap.
- Crop 3x panel 7: latar abu gelap lebih terang, garis merah dan
  koin emas jelas, grafik tetap terbaca sebagai grafik gelap.
- Crop 3x panel 8: headline "Nvidia Huang faces Senate on chips"
  lengkap 2 baris, "chips" kelihatan.
- Crop 3x panel 9: dek dan sumber bersih, B1 tetap tertutup.
- Crop 3x panel 11: headline "Gaza storm floods 20,000 tents"
  lengkap 2 baris, "Gaza" kelihatan.
- Crop bottom full-width: ALSO ON kolom source/tag rata kanan
  rapih, DATE CHECK 4 baris tanpa dash menggantung, footer terbaca.
- Crop tier-rules: gold rule di atas hero dan blue rule di atas
  panel kelihatan.

Cacat yang masih kelihatan (diterima, bukan blocker):
- Fasad retak hero 1 cukup besar dan hitam pekat, tampil sebagai
  lubang hitam di mall. Terbaca sebagai kerusakan, sesuai maksud M4.
- Item "UK Rassvet sanctions Wed" di DATE CHECK terbelah di ujung
  baris 3 dan awal baris 4 (lihat di atas).
- Koin emas panel 7 sebagian tertutup tag THU (sudah begitu sejak
  build awal, tidak diubah).
- Peta dunia tetap garis besar kasar buatan tangan (sudah begitu
  sejak build awal).

## Fix round 3 (feedback user langsung 4 Des 13:38 + 13:40 + 13:43 + screenshot crop) - 4 Des 2026 ~13:40-14:00 WIB

Perintah user: (1) batas tengah-bawah belum kelihatan, masih nyambung;
(2) tulisan kecil masih kurang rapih, rapihkan lagi; (3) tulisan
nempel gambar/garis, jangan sampai nempel; (4) peta boleh dihapus kalau
bikin tulisan sempit; (5) huruf "y" di "Thursday" masthead nutupin
strip di bawahnya. Ditambah m12 (panel 8 "Nvidia's Huang").

### Keputusan peta: DIHAPUS
Peta "WHERE IT HAPPENED" (pin 1-13) dihapus beserta header dan
captionnya ("Pins 1-13 = story numbers", "Clipper passes Earth 20:14
UTC"). Alasan: peta makan 280px lebar, kolom ALSO ON cuma 344px
sehingga banyak headline dipendekkan, dan caption peta ikut menekan
DATE CHECK. Tanpa peta, ALSO ON selebar penuh (kolom 490px) dan 0 dari
25 headline dipendekkan (sebelumnya beberapa, termasuk #25). Info
clipper tidak hilang: sudah ada di strip angka ("20:14 Clipper
closest, UTC"). M5 (pin dipisah) jadi tidak relevan. Fungsi draw_map
dan data CONTINENTS/PINS dibiarkan di kode (tidak dipakai).

### Perubahan
- Batas tengah-bawah: rule TIER_BLUE 3px baru di y=720 (Y_BOTTOM+2),
  membingkai tier tengah seperti rule 434 membingkai atasnya. Tiga
  tier kini beda jelas semua: GOLD 184 (atas), TIER_BLUE 434 (tengah
  atas), TIER_BLUE 720 (tengah bawah).
- Masthead "y": baseline "Thursday 3 December 2026" 70 ke 64. Ekor
  "y"/"g"/"j"/"p"/"q" di 52px turun 12px dari baseline; strip di 88
  (huruf 11px, atas di 80). Sebelumnya ekor sampai 82, nutupin strip
  2px (terbukti di screenshot user). Sesudahnya ekor sampai 76,
  strip tetap di 80, celah 5px (diukur dari piksel).
- Panel 12 retak: segmen terakhir retak zigzag dipendekkan dari
  hy+32 ke hy+26. Sebelumnya ujung retak sampai y+54, 2px di bawah
  kotak ilustrasi (52), nempel kicker "OCEANIA - QUAKE". Sesudahnya
  ujung di y+48, 9px di atas bawah ilustrasi, 14px di atas kicker.
- Panel 6 perahu merah: DIHAPUS dari scene_mauritania. Perahu merah
  (di x+0.72w) tumpang tindih dengan pill "224 FEARED" dan lambungnya
  sampai y+53, 1px di bawah kotak ilustrasi. Tanpa perahu, pill
  duduk bersih di laut biru (0 piksel merah di dekat pill).
- DATE CHECK naik: Y_DATECHECK 902 ke 898. Baris ke-4 tadinya di 964
  (= Y_FOOTER), descender "g" ("hearing", "Congo") masuk ke footer
  navy. Sesudahnya baris ke-4 di 960, tinta terakhir di 961, celah
  2px di atas footer. Isi DATE CHECK tidak diubah (tetap 4 baris).
- ALSO ON: header 732 ke 734, baris tetap 749-893 (12px). Kolom
  jadi 490px (dari 344px). Source/tag tetap rata kanan.
- Headline naik 2px (hero y+160 ke y+158, panel y+82 ke y+80).
  Celah headline baris 2 (descender) ke dek naik dari 1px ke 3px.
  Kicker ke headline tetap 4-5px. Leading dek (13) dan posisi sumber
  (y+140) TIDAK digeser, sesuai aturan keras.
- m12 TIDAK diterapkan: "Nvidia's Huang faces Senate on chips"
  di-wrap jadi 3 baris ("Nvidia's Huang" / "faces Senate on" /
  "chips"), cuma 2 baris yang digambar sehingga "chips" hilang.
  Headline tetap "Nvidia Huang faces Senate on chips" (2 baris).

### Titik nempel yang diperbaiki (diukur dari piksel, bukan klaim)
1. Masthead "y" nutupin strip: celah 5px (ekor 74, strip 80).
2. Retak panel 12 nempel kicker: ujung retak 621, bawah ilustrasi
   630, kicker 635 (celah 14px).
3. Perahu merah panel 6 nempel pill "224 FEARED": perahu dihapus,
   0 piksel merah di dekat pill.
4. DATE CHECK baris 4 nempel footer navy: tinta terakhir 961,
   footer 964 (celah 2px).
5. Batas tengah-bawah tidak ada: rule TIER_BLUE 720-722, celah 2px
   dari sumber panel (tinta 717) dan 2px ke header ALSO ON (725).
6. Headline panel/hero descender ke dek: celah 1px ke 3px.

### Verifikasi visual (dilihat sendiri)
- Full-size 1024x1024: tiga tier beda jelas, masthead bersih,
  ALSO ON lebar penuh, DATE CHECK lega, footer terbaca.
- Crop 4x masthead: ekor "y" jelas di atas strip, tidak menyentuh.
- Crop 3x panel 12: retak berhenti di dalam rumah, kicker bersih.
- Crop 3x panel 6: pill "224 FEARED" bersih, tanpa merah.
- Crop 2x bottom full-width: rule biru kelihatan, ALSO ON 25
  headline lengkap (0 dipendekkan), DATE CHECK 4 baris lega.
- Crop 3x datecheck: baris ke-4 jelas di atas footer navy.
- Crop 3x panel 4, 5, 7, 8, 9, 10, 11, 13 + hero 1, 2, 3:
  headline/dek/sumber bersih, tidak ada regresi. B1 tetap tertutup
  (sumber/dek tidak overlap, leading 13 dan sumber y+140 utuh).
- M3/M4/M5/m6 r2 tetap utuh: klausa konsekuensi, bendera + fasad
  Kyiv, pin (tidak relevan, peta dihapus), dark fraction 20,54%
  (di bawah 21%).

### Uji deterministik
- 2 run di venv tanpa PIL (python3 -P -s, MAKEFUN_OUTPUT_DIR ke dir
  kosong): exit 0, byte-identical.
- sha256 baru: f4bc10ee6394844bbfca6b3442fba96dd702e94eae95ec52129f4128661ba253
- Ukuran: 190.865 byte (dari 197.730, peta dihapus), 1024x1024, PNG
  valid, di bawah 1 MiB.
- main.py tetap stdlib-only, 0 em/en dash di semua file.

### Catatan yang masih terbuka (bukan blocker)
- Baris sumber panel baris 1 menempel di atas ilustrasi panel baris
  2 (tinta sumber sampai 577, ilustrasi mulai 578, celah 0px). Ini
  bawaan fix B1 ronde 2 dan aturan keras melarang geser sumber
  (y+140). Bukan overlap piksel, tapi rapat. Kalau user masih anggap
  nempel, perbaikannya geser sumber ke y+138 (perlu parent longgarkan
  aturan keras).
- Badge/pill (nomor, THU/WED, stat) memang overlay di atas
  ilustrasi sesuai desain (mis. THU menutup sebagian koin emas panel
  7, gagang palu panel 9 masuk ke bawah pill THU). Bukan teks bodi,
  dibiarkan.
- Fasad retak hero 1 tetap hitam pekat (diterima r3). "UK Rassvet
  sanctions Wed" di DATE CHECK tetap terbelah baris 3-4. Koin emas
  panel 7 tetap sebagian tertutup THU.

## Fix round 4 (feedback user langsung 4 Des 13:53 WIB + screenshot juara 29 Nov) - 4 Des 2026 ~14:00 WIB

Perintah user: "Highlightnya bukan cuman misahin antara atas bawah
tengah, tapi per berita yang ada gambarnya dipisah." Maksudnya:
pemisah di juara BUKAN cuma antar tier, tapi PER BERITA. Setiap
berita yang ada gambarnya (3 hero + 10 panel) adalah kartu sendiri
yang terpisah jelas dari berita sebelahnya. Di r3, panel-panel masih
nempel satu sama lain dalam satu hamparan krem yang sama, cuma
dipisah antar tier.

### Yang dipelajari dari juara (screenshot @mals620, 29 Nov, 1st $20)
Juara pakai kartu putih sendiri per berita di atas latar yang lebih
hangat, dengan gutter yang kelihatan antar kartu. Prinsip yang
ditiru: tiap berita = kartu sendiri yang terpisah (latar kartu
beda dari latar halaman + gutter). Bukan meniru plek warna/desain
juara. Pengukuran piksel screenshot juara tidak konklusif (gambar
tampil di-downscale di halaman), jadi keputusan diambil dari
tampilan visualnya: kartu putih + gutter jelas.

### Mekanisme pemisah per item yang dipilih
- Latar kartu PUTIH (255, 255, 255) untuk tiap hero (3) dan tiap
  panel (10), digambar dulu sebelum ilustrasi/teks. Latar halaman
  tetap CREAM (247, 242, 228). Gutter horizontal 12px (krem) antar
  kartu kini kelihatan karena kartu putih diapit krem.
- Border samping LINE (214, 206, 188, konstanta hairline yang sudah
  ada tapi belum pernah dipakai) 1px di kiri (x-1) dan kanan (x+w)
  tiap kartu, di dalam gutter sehingga tidak pernah menyentuh teks
  atau ilustrasi. Top/bottom kartu tidak diberi border: atas/bawah
  hero dan panel sudah dibingkai rule tier (gold 184, biru 434,
  biru 726) dan celah antar baris (di bawah).
- Celah vertikal 6px antar baris panel: Y_PANELS2 578 ke 584,
  Y_BOTTOM 718 ke 724, Y_DATECHECK 898 ke 904, Y_FOOTER 964 ke
  970 (semua +6). Tanpa ini, kartu putih baris 1 dan baris 2 akan
  menyatu vertikal jadi satu blok. Celah 6px krem (578-583) kini
  memisah baris 1 dan baris 2. Gap internal bawah tetap: DATE
  CHECK ke footer tetap celah 3px karena keduanya geser bersama;
  footer navy menyusut 60px ke 54px (masih muat, slack ~10px).
- Konstanta PAPER (252, 249, 240, "card background") TIDAK dipakai:
  bedanya dengan CREAM terlalu kecil (luminansi selisih ~7),
  WHITE (selisih ~13) jauh lebih jelas sebagai kartu.

### Perubahan
- draw_hero: fill_rect kartu WHITE (x, y, w, h) di awal; border
  samping LINE di akhir (x-1 dan x+w, tinggi h).
- draw_panel: sama (fill WHITE + border samping LINE).
- Y_PANELS2/Y_BOTTOM/Y_DATECHECK/Y_FOOTER +6 (lihat atas).
- TIDAK diubah: urutan hero, 38 cerita, tag THU/WED, region bar,
  strip angka, timeline, isi DATE CHECK, klausa konsekuensi hero
  (M3), bendera/fasad hero 1 (M4), headline panel 8 "Nvidia Huang"
  (m12 diterima), leading dek (13), posisi sumber (y+140).
  Peta tetap HILANG (tidak dikembalikan). Titik rapat 0px
  sumber-baris-1 vs ilustrasi-baris-2 (m13, diterima r4) TIDAK
  disentuh; sumber TIDAK digeser.

### Verifikasi piksel (diukur, bukan klaim)
- Latar kartu putih: area teks hero 1 (100,380) dan (300,380)
  = (255, 255, 255); panel 4 (50,520) dan panel 5 (250,520)
  = (255, 255, 255).
- Border LINE: hero 1 kiri (15,350) dan kanan (338,350)
  = (214, 206, 188); panel 4 kiri (15,520) dan kanan (204,520)
  = (214, 206, 188); panel 9 kiri (15,660) dan kanan (204,660)
  = (214, 206, 188). Di dalam kartu putih, di luar kartu krem.
- Gutter horizontal: antar hero 1-2 (340,380) dan antar panel
  4-5 (210,520) = CREAM (247, 242, 228).
- Celah antar baris panel: kolom x=100, y=576-577 putih (kartu
  baris 1), y=578-583 krem (celah 6px), y=584 ilustrasi baris 2.
  Sumber panel baris 1: tinta di (50,577) = MUTED, (50,578) =
  krem (celah). Sumber tidak menyentuh baris 2.
- Dark fraction lum<60: 19,93% (dari 20,35% r4 / 20,54% r3),
  di bawah 21%. lum<80: 23,22%. Putih menurunkan dark fraction.

### Verifikasi visual (dilihat sendiri)
- Full-size 1024x1024: 3 hero terbaca sebagai 3 kartu putih
  sendiri; 10 panel terbaca sebagai 10 kartu putih sendiri;
  gutter krem vertikal dan celah horizontal antar baris kelihatan
  di full-size. Tiga tier tetap beda (gold 184, biru 434, biru
  726). Peta tetap hilang. ALSO ON lebar penuh, DATE CHECK 4
  baris, footer terbaca.
- Crop heroes (1x): tiap hero kartu putih sendiri, bendera +
  fasad retak + 2 asap hero 1 utuh, badge "4 KILLED" / "44 YEARS"
  / "3,915 DEAD" utuh, kicker + headline + dek + sumber bersih.
- Crop panelrows (1x): baris 1 dan baris 2 terpisah oleh celah
  krem; tiap panel kartu putih sendiri; badge dan tag utuh.
- Crop 3x panel 4-5: kartu putih + border LINE kelihatan;
  ilustrasi dome + bar chart utuh; headline/dek/sumber bersih,
  tidak ada regresi. B1 tetap tertutup.
- Crop 2x masthead: ekor "y" "Thursday" jelas di atas strip
  "38 STORIES", celah 5px tetap (tidak regresi).
- Crop bottom (1x): ALSO ON 25 headline lengkap (0
  dipendekkan), DATE CHECK 4 baris bersih, footer navy utuh,
  rule biru 726 kelihatan di atas ALSO ON.
- Perbandingan dengan juara: pemisah per item kini setara
  prinsipnya (kartu putih + gutter jelas). Bedanya: juara pakai
  1 hero besar + peta vertikal di kanan; kita 3 hero + 10 panel
  tanpa peta (perintah user). Struktur kartu per berita sudah
  sama jelasnya.

### Uji deterministik
- 2 run di venv tanpa PIL (python3 -P -s, MAKEFUN_OUTPUT_DIR ke dir
  kosong): exit 0, byte-identical.
- sha256 baru: 86600a646be6afe4da172ef1a7c64998d890966faf32e3cc693bb1e05f9dd6c5
- Ukuran: 193.731 byte (dari 190.865, kartu putih + border),
  1024x1024, PNG valid, di bawah 1 MiB.
- main.py tetap stdlib-only (os/struct/sys/zlib), 1.231 baris,
  0 em/en dash di semua file.

### Catatan yang masih terbuka (bukan blocker)
- Border LINE (214, 206, 188) cukup halus; pemisah utama adalah
  kontras kartu putih vs gutter krem, bukan bordernya. Kalau user
  mau border lebih tegas, ganti LINE ke warna lebih gelap.
- m13 (celah 0px sumber-baris-1 vs ilustrasi-baris-2, diterima
  r4) kini tertutup oleh celah 6px krem: tinta sumber berakhir
  577, celah krem 578-583, ilustrasi baris 2 mulai 584. Bukan
  lagi 0px; sudah ada jarak nyata 6px.
- Fasad retak hero 1 tetap hitam pekat (diterima r3). "UK Rassvet
  sanctions Wed" di DATE CHECK tetap terbelah baris 3-4. Koin emas
  panel 7 tetap sebagian tertutup THU. Badge/pill overlay di atas
  ilustrasi sesuai desain (m14, diterima r4).

## Fix round 5 (feedback user langsung 4 Des 14:01 WIB + 2 screenshot crop juara) - 4 Des 2026 ~14:05-14:20 WIB

Perintah user: (1) berita tanpa gambar (ALSO ON, teks saja) perlu
garis selang-seling seperti juara; (2) garis panjang HANYA untuk
memisahkan tengah dan bawah, hapus rule gold 184 dan rule biru 434,
sisakan hanya rule biru di atas ALSO ON. Alasan user: tengah dan
atas sudah terpisah oleh kotak masing-masing (kartu putih hero +
panel + gutter).

### Yang dipelajari dari juara (screenshot 29 Nov, @mals620)
Screenshot juara 1 (ALSO ON + DATE CHECK, 538x136, di-zoom 2x):
daftar ALSO ON juara memakai shading baris selang-seling (zebra
striping), BUKAN garis horizontal antar baris. Band selang-seling
berwarna tan muda, menjangkau semua kolom, tiap band setinggi satu
baris. Prinsip yang ditiru: tiap item teks dipisah oleh latar
selang-seling. Bukan meniru plek warna juara. Screenshot juara 2
(detail badge/panel) hanya referensi tambahan, tidak ada perubahan
badge di ronde ini.

### Perubahan 1 - ALSO ON garis selang-seling (striping)
- Konstanta baru STRIPE = (236, 229, 208). Luminansi ~229 vs CREAM
  ~242 (selisih ~13, setara kontras kartu putih vs krem di ronde 4
  yang terbukti kelihatan). Cukup gelap untuk kelihatan di full-size,
  cukup terang untuk tidak menambah dark fraction (lum 229 jauh di
  atas 60).
- draw_bottom: sebelum loop item, untuk tiap baris ganjil (row % 2
  == 1) digambar band STRIPE selebar penuh ALSO ON (ax..ax+aw,
  tinggi 12px = pitch baris, y = Y_BOTTOM + 20 + row*12). Baris
  genap tetap CREAM. Band digambar sebelum teks supaya glyph duduk
  di atas band. 13 baris, 6 band stripe (baris 1,3,5,7,9,11).
- Isi ALSO ON TIDAK diubah (25 headline, 0 dipendekkan, source/tag
  rata kanan tetap). DATE CHECK tidak diberi striping (paragraf,
  bukan daftar item).

### Perubahan 2 - hapus rule gold 184 dan biru 434
- build(): dihapus `cv.fill_rect(MARGIN, 184, CONTENT_W, 3, GOLD)`
  dan `cv.fill_rect(MARGIN, 434, CONTENT_W, 3, TIER_BLUE)`.
- DISISAKAN hanya `cv.fill_rect(MARGIN, Y_BOTTOM + 2, CONTENT_W, 3,
  TIER_BLUE)` (y=726), pemisah tengah (panel) dan bawah (ALSO ON +
  DATE CHECK).
- Konstanta GOLD dan TIER_BLUE tetap dipakai di tempat lain
  (masthead kicker, badge/pill/kicker panel, rule bawah), jadi
  tidak dihapus. Komentar build()/draw_hero()/draw_panel() yang
  menyebut rule sebagai tepi tier diperbarui.
- Geometri sambungan (diukur dari piksel r4 sebelum hapus): kartu
  putih hero berakhir y=437, ilustrasi panel mulai y=438 (tidak ada
  celah krem di antaranya); rule biru 434-436 sebelumnya menimpa
  tepi bawah kartu hero. Timeline berakhir ~y=183 (krem), hero
  mulai y=188. Sesudah hapus, batas hero-panel dibawa oleh
  perubahan warna (putih hero ke ilustrasi panel berwarna) +
  perubahan kolom (3 kartu lebar ke 5 kartu sempit); batas
  timeline-hero dibawa oleh perubahan warna (krem ke ilustrasi
  hero berwarna).

### Verifikasi piksel (diukur, bukan klaim)
- Dark fraction lum<60: 19,96% (dari 19,93% r4), di bawah 21%.
  lum<80: 23,18%. Stripe nyaris tidak menambah gelap.
- Rule: y=184-186 CREAM di x=100/500/900 (gold HILANG); y=434-436
  WHITE di x=100/500/900 (biru HILANG, kini putih kartu hero);
  y=726-728 TIER_BLUE di x=100/500/900 (rule tengah-bawah ADA).
- Striping ALSO ON (x=512, gutter antar kolom, tengah tiap band):
  baris genap 0,2,4,6,8,10,12 = CREAM (247,242,228); baris ganjil
  1,3,5,7,9,11 = STRIPE (236,229,208). Selang-seling persis.
- Sambungan hero-panel (x=100): putih y=430-437 (kartu hero),
  ilustrasi panel mulai y=438 (sky hangat 244,226,190). Tidak ada
  rule, tidak ada celah krem; batasnya transisi putih ke ilustrasi.

### Verifikasi visual (dilihat sendiri)
- Full-size 1024x1024: striping ALSO ON kelihatan (baris ganjil
  tan, genap krem), tiap item teks terpisah. Rule biru 726 jelas di
  atas ALSO ON, satu-satunya garis panjang. Hero dan panel tetap
  terbaca sebagai tier yang beda (3 kartu besar ke 10 kartu kecil,
  kolom berubah). Masthead, numbers strip, timeline, DATE CHECK,
  footer utuh.
- Crop 2x ALSO ON (0,720,1024,910): band selang-seling jelas di
  kedua kolom; 25 headline lengkap (0 dipendekkan); source/tag rata
  kanan; rule biru 726 kelihatan di atas header ALSO ON.
- Crop 3x sambungan hero-panel (0,400,1024,480): dek + sumber hero
  di atas putih, ilustrasi panel 4-8 (dome, bar chart, perahu,
  grafik, gedung) langsung di bawahnya. TIDAK ADA rule biru lagi.
  Batas terbaca lewat perubahan warna (putih ke ilustrasi) dan
  perubahan kolom (3 ke 5). Penilaian jujur: batas ini LEBIH HALUS
  daripada versi ber-rule; tier tetap tidak menyatu (kartu dan
  kolom berubah), tapi pemisahnya kini dibawa kartu sendiri, persis
  seperti yang diperintahkan user. TIDAK dikembalikan rule-nya
  (perintah user eksplisit); dicatat di sini sebagai penilaian.
- Crop 3x sambungan timeline-hero (0,160,1024,210): teks timeline
  di krem, ilustrasi hero (sky + badge 1/2/3 + tag THU) langsung
  di bawahnya. Batas terbaca lewat perubahan warna (krem ke
  ilustrasi). Gold rule 184 HILANG, tidak ada garis.
- Crop 2x masthead: ekor "y" "Thursday" jelas di atas strip "38
  STORIES", celah 5px tetap (tidak regresi). Subhead + rule merah
  2px di bawahnya utuh (itu rule subhead, bukan rule tier, tidak
  dihapus).
- Crop 2x panel row 1: panel 4-8 bersih, headline/dek/sumber
  lengkap, B1 tetap tertutup (tidak ada glyph bersentuhan).
  Headline panel 8 tetap "Nvidia Huang" (m12 diterima).
- Crop 2x bawah (0,900,1024,1024): DATE CHECK 4 baris lengkap
  ("UK Rassvet sanctions" tetap terbelah baris 3-4, diterima);
  footer 2 baris + HOW SURE + region bar "38 STORIES - 10
  REGIONS: EUROPE 6 - EAST ASIA 3 - SOUTH ASIA 3 - SE ASIA 3 -
  OCEANIA 2 - MIDDLE EAST 6 - AFRICA 4 - NORTH AMERICA 7 - LATIN
  AMERICA 3 - WORLD 1" lengkap (jumlah 38, rekonsiliasi persis).
- Perbandingan dengan juara 1: pemisah antar item teks kini setara
  prinsipnya (band selang-seling per baris, menjangkau semua
  kolom). Bedanya: juara 3 kolom, kita 2 kolom; juara band-nya
  sedikit lebih kontras (perkiraan visual, screenshot juara
  di-downscale sehingga pengukuran pikselnya tidak konklusif).

### Uji deterministik
- 2 run di venv tanpa PIL (python3 -P -s, MAKEFUN_OUTPUT_DIR ke dir
  kosong): exit 0, byte-identical.
- sha256 baru: 7529295aa61d3da57e3607285677b5456e7232d1dd628ad017d4ce9e2b661563
- Ukuran: 195.718 byte (dari 193.731, striping +2KB), 1024x1024,
  PNG valid (SOI/EOI ada, decode zlib penuh 3.146.752 byte),
  di bawah 1 MiB.
- main.py tetap stdlib-only (os/struct/sys/zlib), 1.253 baris,
  0 em/en dash di semua file.

### Catatan yang masih terbuka (bukan blocker)
- Batas hero-panel kini lebih halus tanpa rule biru 434 (lihat
  penilaian di atas). Tier tetap terbaca lewat kartu + kolom, tapi
  kalau user merasa masih kabur, perbaikan yang aman adalah celah
  krem 4-6px antar tier (geser Y_PANELS1 ke bawah), BUKAN
  mengembalikan rule tanpa perintah.
- Batas timeline-hero kini tanpa gold rule 184; dibawa oleh
  ilustrasi hero. Sama seperti di atas, terbaca tapi lebih halus.
- Fasad retak hero 1 tetap hitam pekat (diterima r3). "UK Rassvet
  sanctions Wed" di DATE CHECK tetap terbelah baris 3-4. Koin emas
  panel 7 tetap sebagian tertutup THU. Badge/pill overlay di atas
  ilustrasi sesuai desain (m14, diterima r4). Border LINE halus
  (m15, diterima r5).

## Fix round 6 (feedback user langsung 4 Des 14:11 WIB + 3 screenshot crop) - 4 Des 2026 ~14:20-14:45 WIB

Perintah user: "Ya kasih celah krem antar tier. Ini masih keliatan
nyambung." User SETUJU saran builder + Goldfish r6 (celah krem antar
tier, BUKAN mengembalikan rule). Tiga screenshot crop user
menunjukkan titik yang masih keliatan nyambung: (1) panel baris 1 ke
baris 2, (2) panel ke ALSO ON, (3) hero ke panel. Celah 6px dari
ronde 4 di batas panel baris 1-2 masih dirasa nyambung oleh user di
tampilan full-size, jadi ronde ini menaikkan celah jadi 10px di
batas hero-panel dan panel baris 1-2, dan menambahkan celah 12px di
batas timeline-hero.

### Perubahan
- Tinggi ilustrasi dikecilkan untuk memberi ruang celah, teks
  digeser naik mengikuti ilustrasi (bukan dipotong):
  - Hero: ilustrasi 120px ke 110px (tinggi kartu 250 ke 240).
    Teks hero naik 10px: kicker y+124, headline y+148, dek y+197,
    sumber y+230, stat pill y+110-22.
  - Panel: ilustrasi 52px ke 48px (tinggi kartu 140 ke 136).
    Teks panel naik 4px: kicker y+60, headline y+76, dek y+112,
    sumber y+136, stat pill y+48-18.
  - 48px adalah batas bawah ilustrasi panel: bar climate tertinggi
    (h=48, nilai 0,77) mencapai tepat y+0 di h=48; di h=44 bar itu
    akan meluber 1px di atas ilustrasi. Tidak diturunkan lagi.
- Posisi tier digeser ke bawah seperlunya:
  - Y_HEROES 188 ke 194 (+6)
  - Y_PANELS1 438 ke 444 (+6)
  - Y_PANELS2 584 ke 590 (+6)
  - Y_BOTTOM 724 ke 730 (+6)
  - Y_DATECHECK 904 ke 910 (+6)
  - Y_FOOTER 970 ke 976 (+6)
- TIDAK diubah: urutan hero, 38 cerita, tag THU/WED, region bar,
  strip angka, timeline, isi DATE CHECK, isi ALSO ON, striping ALSO
  ON (r5), klausa konsekuensi hero (M3), bendera/fasad hero 1 (M4),
  headline panel 8 "Nvidia Huang" (m12 diterima), leading dek
  (13), posisi sumber (y+140 relatif ke kartu, kini y+136 karena
  kartu lebih pendek tapi jarak dek ke sumber tetap). Peta tetap
  HILANG (tidak dikembalikan). Rule gold 184 dan biru 434 tetap
  HILANG (tidak dikembalikan). Rule biru y=726 (kini y=732)
  tetap sebagai satu-satunya garis panjang tengah-bawah.
- Posisi angka di draw_hero/draw_panel kini relatif ke tinggi
  ilustrasi (ih) dan tinggi kartu (hh), bukan angka absolut, supaya
  perubahan tinggi tidak merusak layout: badge/pill/tag tetap di
  atas ilustrasi, kicker/headline/dek/sumber di bawah ilustrasi
  dengan jarak yang sama seperti sebelumnya.

### Lebar celah krem antar tier (diukur dari piksel, bukan klaim)
- (a) Timeline ke hero: 12px krem. Tinta timeline berakhir y=181,
  krem y=182-193, ilustrasi hero mulai y=194. Terukur di kolom
  x=300 dan x=700.
- (b) Hero ke panel: 10px krem. Kartu putih hero berakhir y=433,
  krem y=434-443, ilustrasi panel mulai y=444. Terukur di kolom
  x=100 (putih 430-433, krem 434-443, ilustrasi 444+).
- (c) Panel baris 1 ke baris 2: 10px krem. Kartu putih baris 1
  berakhir y=579, krem y=580-589, ilustrasi baris 2 mulai y=590.
  Terukur di kolom x=100 dan x=300 (baris 1 tinta berakhir 579,
  krem 580-589, ilustrasi 590).
- (d) Panel ke ALSO ON: 6px krem + rule biru 3px. Kartu putih
  panel berakhir y=725, krem y=726-731, rule TIER_BLUE y=732-734,
  krem y=735+, header ALSO ON di y=740. Terukur di kolom x=100.
- Empat celah ini JELAS KELIHATAN di tampilan full-size 1024px
  (crop-zoom tiap batas menunjukkan band krem nyata, bukan cuma
  1-2px yang hanya terukur). Bandingkan dengan screenshot user:
  titik yang user tunjuk (hero-panel 0px, panel baris 1-2 6px,
  panel-ALSO ON) kini semuanya terpisah jelas oleh krem.

### Verifikasi piksel (diukur, bukan klaim)
- Dark fraction lum<60: 19,33% (dari 19,96% r5), di bawah 21%.
  lum<80: 22,44%. Celah krem sedikit menurunkan dark fraction
  (lebih banyak krem, tidak ada tambahan gelap).
- Footer: tinta terakhir (region bar) di y=1019, tepi bawah 1024,
  slack 4px, tidak ada yang terpotong. DATE CHECK tinta terakhir
  di y=973, footer mulai y=976, celah 2px (sebelumnya 3px, 1px
  lebih rapat tapi tetap ada celah, tidak menyentuh).
- Panel 5 bar climate: piksel non-putih tertinggi di y=444
  (tepat di tepi atas ilustrasi panel, bukan di atasnya). Bar
  merah tertinggi di y=444. Tidak meluber ke celah krem di atasnya.
- B1 tetap tertutup: panel 4 kolom x=100, tinta dek berakhir
  y=564, putih y=565-579, krem mulai y=580. Tidak ada glyph dek
  yang bersentuhan dengan baris sumber.
- Rule: y=184-186 CREAM (gold tetap hilang), y=434-436 KREM
  (biru 434 tetap hilang, kini celah krem hero-panel), y=732-734
  TIER_BLUE (rule tengah-bawah ADA, satu-satunya garis panjang).
- Striping ALSO ON utuh (baris ganjil STRIPE, genap CREAM).

### Verifikasi visual (dilihat sendiri)
- Full-size 1024x1024: empat celah krem kelihatan jelas di
  full-size. Masthead, numbers strip, timeline, 3 hero, 10 panel,
  ALSO ON, DATE CHECK, footer utuh. Struktur lengkap.
- Crop-zoom 4 batas antar tier (timeline-hero, hero-panel, panel
  baris 1-2, panel-ALSO ON): tiap crop menunjukkan band krem nyata
  yang memisah tier. Batas hero-panel (yang paling dikeluhkan user
  di screenshot 3) kini 10px krem, tidak lagi putih ketemu
  ilustrasi langsung.
- Crop 2x hero 1: bendera Ukraina biru-kuning di atap mall, fasad
  retak hitam, 2 kolom asap, badge "4 KILLED" utuh, dek 2 baris
  dengan klausa konsekuensi terbaca, sumber "BBC - REUTERS" +
  "CONFIRMED" bersih. Ilustrasi 110px tetap terbaca penuh.
- Crop 3x panel 5: bar chart naik (kuning ke merah) utuh, bar
  merah tertinggi sampai tepat di tepi atas ilustrasi (tidak
  meluber), termometer kelihatan, pill "+2.05C" utuh, headline
  "November first month past 2C" lengkap, dek "El Nino
  strongest." lengkap, sumber "COPERNICUS - WMO" + "REPORTED"
  bersih.
- Crop full-size vs screenshot user: titik yang user tunjuk di
  ketiga screenshot kini terpisah jelas oleh celah krem. Tidak ada
  lagi batas 0px antar tier.

### Uji deterministik
- 2 run di venv tanpa PIL (python3 -P -s, MAKEFUN_OUTPUT_DIR ke dir
  kosong): exit 0, byte-identical.
- sha256 baru: 1cdc4170e64b8c7adc0c0167d1525dd4c696215619e82e2d2430480a6ee71363
- Ukuran: 195.337 byte (dari 195.718, celah krem + kartu lebih
  pendek), 1024x1024, PNG valid (signature PNG benar, decode penuh
  1.048.576 piksel, dimensi 1024x1024), di bawah 1 MiB.
- main.py tetap stdlib-only (os/struct/sys/zlib), 0 em/en dash di
  semua file.
- Preview baru: ~/workspace/makefun/tmp-workspace/
  news-image-20261203-entry-r6.png (sha sama dengan di atas).

### Catatan yang masih terbuka (bukan blocker)
- Footer slack 4px (tinta terakhir 1019, tepi 1024) lebih rapat
  dari r5 (slack ~10px) karena semua tier geser +6 ke bawah.
  Tidak ada yang terpotong, tapi kalau ada ronde 7 yang geser ke
  bawah lagi, footer harus diperiksa dulu.
- DATE CHECK ke footer celah 2px (dari 3px r5). Tetap ada celah,
  tidak menyentuh.
- Fasad retak hero 1 tetap hitam pekat (diterima r3). "UK Rassvet
  sanctions Wed" di DATE CHECK tetap terbelah baris 3-4. Koin emas
  panel 7 tetap sebagian tertutup THU. Badge/pill overlay di atas
  ilustrasi sesuai desain (m14, diterima r4). Border LINE halus
  (m15, diterima r5).

## Fix round 7 (feedback user langsung 4 Des 14:21 WIB) - 4 Des 2026 ~14:45-14:55 WIB

Perintah user: "Mesti tebalin dikit garis kotaknya." Garis border
kotak di sekitar kartu hero + panel terlalu tipis (1px LINE dari
ronde 4). Ronde ini menaikkan border dari 1px ke 2px saja.

### Perubahan
- draw_hero + draw_panel: border kiri/kanan dari
  `fill_rect(x - 1, y, 1, h, LINE)` dan
  `fill_rect(x + w, y, 1, h, LINE)` menjadi
  `fill_rect(x - 2, y, 2, h, LINE)` dan
  `fill_rect(x + w, y, 2, h, LINE)`.
- Warna LINE tetap (214, 206, 188). Ketebalan 2px saja, sesuai
  "dikit"; tidak naik ke 3px.
- Tepi dalam border tetap di x-1 / x+w (sama seperti sebelumnya),
  jadi piksel tambahan 1px masuk ke gutter 12px, bukan ke teks
  atau ilustrasi. Celah krem horizontal antar kartu menyempit dari
  12px ke 10px (8px krem murni di antara dua border yang
  bersebelahan), tetap kelihatan jelas.
- TIDAK diubah: urutan hero, 38 cerita, tag THU/WED, region bar,
  strip angka, timeline, DATE CHECK, ALSO ON striping, rule biru
  y=732, klausa konsekuensi hero (M3), bendera/fasad hero 1 (M4),
  leading dek (13), posisi sumber (y+140 relatif, kini y+136 /
  y+230 karena kartu lebih pendek tapi jarak sama). Peta tetap
  HILANG. Rule gold 184 dan biru 434 tetap HILANG.

### Verifikasi piksel (diukur, bukan klaim)
- Border 2px: hero 1 kiri kolom 14-15 LINE, kolom 13 CREAM,
  kolom 16 isi kartu (bukan LINE); kanan kolom 338-339 LINE,
  kolom 336-337 isi kartu, kolom 340 CREAM. Panel 1 kiri kolom
  14-15 LINE, kanan kolom 204-205 LINE. Terukur di y=250, 300,
  400 (hero) dan y=500, 550 (panel). Tepat 2px, tepi dalam tidak
  berubah, tidak ada overlap teks/ilustrasi.
- Gutter horizontal antar kartu: y=300, kolom 338-339 border
  hero 1, kolom 340-347 CREAM (8px), kolom 348-349 border hero 2.
  Tidak tertutup border.
- Celah krem antar tier (ronde 6) UTUH: timeline-hero krem
  y=182-193 (12px, hero mulai 194); hero-panel krem y=434-443
  (10px, panel mulai 444); panel baris 1-2 krem y=580-589 (10px,
  baris 2 mulai 590); panel-ALSO ON krem y=726-731 (6px) + rule
  TIER_BLUE y=732-734.
- Dark fraction lum<60: 19,31% (sama persis dengan r6, 19,31%
  terukur ulang), di bawah 21%. Border 2px tidak menambah piksel
  gelap (LINE lum ~205, jauh di atas 60).

### Verifikasi visual (dilihat sendiri)
- Full-size 1024x1024: tiap kartu hero + panel kini punya tepi
  yang lebih tegas, terbaca sebagai kotak sendiri, tapi tidak
  berat. Celah krem antar tier tetap jelas, ALSO ON striping,
  DATE CHECK, footer, masthead utuh.
- Crop 2x sambungan hero-panel (0,400,1024,480): border sisi
  kartu kelihatan sebagai garis tipis di tiap tepi, sumber hero
  bersih, celah krem 10px di bawah kartu hero tetap jelas.
- Crop 3x hero 1 (0,194,360,330): border kiri/kanan 2px kelihatan
  di gutter krem, bendera + fasad retak + 2 asap + badge
  "4 KILLED" utuh, tidak ada border yang menyentuh ilustrasi.
- Penilaian jujur: 2px kelihatan lebih tegas dari 1px di
  full-size, tapi tetap garis ringan karena warna LINE pucat
  (214,206,188). Kalau user mau kotak yang jauh lebih kentara,
  jalannya adalah warna border lebih gelap atau 3px, bukan
  sekadar menebalkan lagi; itu keputusan baru, tidak dilakukan
  di ronde ini.

### Uji deterministik
- 2 run di venv tanpa PIL (python3 -P -s, MAKEFUN_OUTPUT_DIR ke dir
  kosong): exit 0, byte-identical.
- sha256 baru: fc315a2ecea3dc6377423708cfa833aa066777b5fe853c55b4b22c749aa9c824
- Ukuran: 195.365 byte (dari 195.337, border 2px +28 byte),
  1024x1024, PNG valid (signature PNG benar, decode penuh
  1.048.576 piksel, dimensi 1024x1024), di bawah 1 MiB.
- main.py tetap stdlib-only (os/struct/sys/zlib), 0 em/en dash di
  semua file.
- Preview baru: ~/workspace/makefun/tmp-workspace/
  news-image-20261203-entry-r7.png (sha sama dengan di atas).

### Catatan yang masih terbuka (bukan blocker)
- Footer slack 4px dan DATE CHECK ke footer celah 2px (dari r6,
  tidak berubah di ronde ini). Tidak ada yang terpotong.
- Fasad retak hero 1 tetap hitam pekat (diterima r3). "UK Rassvet
  sanctions Wed" di DATE CHECK tetap terbelah baris 3-4. Koin emas
  panel 7 tetap sebagian tertutup THU. Badge/pill overlay di atas
  ilustrasi sesuai desain (m14, diterima r4).
