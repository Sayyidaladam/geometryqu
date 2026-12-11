# Field 'Amud (Tema Poros) per Surah — Skema Anotasi

Quick win dari catatan bacaan UCR (11 Desember 2026), terutama Mustansir Mir tentang konsep nazm Amin Ahsan Islahi: setiap surah mempunyai tema sentral ('amud) yang mengikat bagian-bagiannya, dan nazm bekerja pada tiga level (dalam surah, antar-surah dalam kelompok, keseluruhan mushaf). Berkas ini menetapkan skema field-nya supaya anotasi tema poros bisa diisi bertahap tanpa mengarang data: baris yang belum dikaji ditandai eksplisit sebagai belum dianotasi.

Rujukan: `catatan-bacaan-ucr-quran.md` dan `bibliografi-ucr-quran.bib` di folder yang sama (Mir 1983; Klar ed. 2020; El-Awa 2002).

## Hierarki data (tiga level nazm)

```text
ayat < surah ('amud) < pasangan/kelompok surah < mushaf utuh
```

Field 'amud hidup di level surah. Relasi antar-surah (pasangan/kelompok) dan relasi antar-ayat (munasabah) adalah lapisan terpisah yang menunjuk ke field ini, bukan menggantikannya.

## Skema record per surah

| Field | Tipe | Wajib | Keterangan |
|---|---|---|---|
| `surah` | integer 1–114 | ya | Nomor surah dalam mushaf |
| `nama` | string | ya | Nama surah (transliterasi yang dipakai repo) |
| `amud` | string | tidak | Rumusan tema poros dalam satu kalimat; kosong berarti belum dianotasi |
| `amud_sumber` | string | bila `amud` terisi | Sumber rumusan: Islahi/Mir, tafsir lain, atau kajian sendiri — sebutkan persis |
| `amud_status` | enum | ya | `belum` / `draf` / `terverifikasi` |
| `pasangan` | integer atau null | tidak | Nomor surah pasangan menurut hipotesis pasangan surah, bila diklaim |
| `kelompok` | string atau null | tidak | Label kelompok surah menurut Islahi, bila diklaim |
| `catatan` | string | tidak | Bukti tekstual singkat: refrain, formula pembuka/penutup, pengulangan frasa (taksonomi penanda Klar) |

## Aturan pengisian

1. **Tidak ada 'amud tanpa sumber.** Setiap rumusan tema poros wajib membawa `amud_sumber`. Rumusan dari kajian sendiri ditulis apa adanya sebagai kajian sendiri, bukan disandarkan ke Islahi.
2. **Status jujur.** `draf` untuk rumusan yang belum diuji ke seluruh bagian surah; `terverifikasi` hanya setelah bagian-bagian surah dipetakan ke tema poros itu dan pengecualiannya dicatat.
3. **Penanda batas sebagai bukti.** Kolom `catatan` mengutamakan penanda yang dapat diperiksa (refrain, formula, pengulangan, tanda rukuk/'ain) mengikuti taksonomi Klar, bukan kesan umum.
4. **Hipotesis pasangan/kelompok dapat diuji.** Klaim `pasangan`/`kelompok` disimpan sebagai hipotesis berlabel sumber, supaya kelak bisa diuji komputasional (kemiripan tematik-leksikal antar-surah berurutan vs acak) tanpa mencampur klaim dan bukti.
5. **Skema pembagian bersaing disimpan, bukan ditimpa.** Segmentasi historis (rukuk, 'ain) adalah lapisan anotasi alternatif; field 'amud tidak menghapusnya.

## Contoh record (format, bukan data final)

```json
{
  "surah": 18,
  "nama": "al-Kahf",
  "amud": "",
  "amud_sumber": "",
  "amud_status": "belum",
  "pasangan": null,
  "kelompok": null,
  "catatan": "Kasus uji segmentasi: bab El-Awa dalam Klar (ed.) 2020 membahas pembatas struktural surah ini; isi 'amud setelah bab itu dikaji."
}
```

## Langkah pengisian berikutnya

1. Isi `amud` untuk surah-surah yang sudah punya dossier/kajian di repo, dengan sumbernya.
2. Jadikan al-Kahf, al-An'am, al-Nisa', dan al-Qamar (studi kasus Klar) sebagai gelombang pertama, karena penanda batasnya sudah dipetakan pakar.
3. Setelah minimal satu kelompok surah lengkap, jalankan uji kemiripan antar-surah berurutan vs acak dan simpan hasilnya sebagai lapisan bukti terpisah.
