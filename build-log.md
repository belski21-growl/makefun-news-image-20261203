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
