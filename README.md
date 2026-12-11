# geometryqu — Lab Geometri Al-Qur'an

[![Validate Lab](https://github.com/Sayyidaladam/geometryqu/actions/workflows/validate.yml/badge.svg)](https://github.com/Sayyidaladam/geometryqu/actions/workflows/validate.yml)

Lab publik untuk membaca susunan Al-Qur'an sebagai pola: **komposisi cincin**
(kiasmus) di dalam surah, **sarang lebah 114 surah**, dan **tujuh lapis
munasabah** antar-surah.

**Lab live:** https://sayyidaladam.github.io/geometryqu/

## Isi lab

- **Penjelajah model** — 51 model pilihan dari prototipe riset (165 model):
  cincin Farrin, Cuypers, Qureshi, dkk. dan struktur sekuensial Islahi,
  masing-masing dengan atribusi sumber dan status validasinya.
- **Diagram busur & bukti pasangan** — cincin digambar sebagai lingkaran;
  klaim pasangan cermin dapat diuji langsung pada potongan ayatnya.
- **Alat banding dua skema** — dua model berdampingan, termasuk dua bacaan
  berbeda untuk surah yang sama (mis. Al-Kahf cincin vs. Al-Kahf Islahi).
- **Sarang lebah** — 114 surah dalam 19 sel heksagon menurut tujuh kelompok
  Islahi, dengan cakupan bingkai Marasid al-Matali' al-Suyuti (92/114).
- **Peta kaitan munasabah** — rantai 113 kaitan antar-surah (al-Burhan
  al-Gharnathi; Tanasuq al-Durar al-Suyuti) dalam satu peta interaktif.
- **Lapis validasi** — metodologi tiga langkah kenaikan status model,
  dataset yang dapat diunduh (JSON/CSV), dan cara mengutip lab.

## Bahasa

Antarmuka dan seluruh isi model tersedia dalam tiga bahasa —
**Indonesia · English · العربية** (RTL penuh untuk Arab) — melalui pengalih
bahasa di bagian atas halaman. Konsistensi terjemahannya dijaga oleh
`scripts/check_i18n.py` yang berjalan di CI pada setiap push.

## Kejujuran status

Setiap model berlabel **TERVALIDASI**, **TERVALIDASI (atribusi)**, **DRAF**,
atau **DIPERSELISIHKAN**, dan label hanya naik setelah sumber primernya dibaca
langsung. Ringkasan kaitan pada peta munasabah masuk bertahap seiring
ekstraksinya; kaitan yang belum terisi ditandai apa adanya di halaman.

## Sitasi

> Al Adam, Ahmad Sayyid. *geometryqu — Lab Geometri Al-Qur'an: komposisi
> cincin, sarang lebah 114 surah, dan lapis munasabah.*
> https://sayyidaladam.github.io/geometryqu/ (status model per Desember 2026).

## Terkait

Lab ini adalah pintu baca publik dari prototipe geometri **Lab Korpus
Al-Qur'an** — lihat repositori
[nazm-corpus](https://github.com/Sayyidaladam/nazm-corpus) untuk standar,
dossier, dan keputusan validasi lengkapnya.

## Catatan bacaan & riset UCR

- [Catatan bacaan UCR — klaster Qur'an](riset/catatan-bacaan-ucr-quran.md) — Klar (ed.), El-Awa, Mir; relevansinya ke geometryqu dan nazm-corpus.
- [Bibliografi UCR — klaster Qur'an](riset/bibliografi-ucr-quran.bib) — BibTeX 3 entri.
- [Skema field 'amud (tema poros) per surah](riset/amud-tema-poros.md) — gelombang pertama 6 surah berstatus draf.

## Lisensi

Repo ini berlisensi ganda menurut komponennya:

- **Kode** (index.html dan skrip) — [MIT License](LICENSE).
- **Konten & data** (teks riset, terjemahan, dan dataset model yang dapat
  diunduh) — [CC BY 4.0](LICENSE): boleh dipakai dan dibagikan dengan
  atribusi kepada Ahmad Sayyid Al Adam dan tautan ke lab ini.

Teks lengkap kedua lisensi ada di berkas [LICENSE](LICENSE).
