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
| `catatan` | string | tidak | Bukti tekstual singkat: sumpah, saj', paralelisme, penanda wacana (taksonomi penanda Klar) |

## Aturan pengisian

1. **Tidak ada 'amud tanpa sumber.** Setiap rumusan tema poros wajib membawa `amud_sumber`. Rumusan dari kajian sendiri ditulis apa adanya sebagai kajian sendiri, bukan disandarkan ke Islahi.
2. **Status jujur.** `draf` untuk rumusan yang belum diuji ke seluruh bagian surah; `terverifikasi` hanya setelah bagian-bagian surah dipetakan ke tema poros itu dan pengecualiannya dicatat.
3. **Penanda batas sebagai bukti.** Kolom `catatan` mengutamakan penanda yang dapat diperiksa (sumpah, saj', paralelisme, penanda wacana) mengikuti taksonomi Klar, bukan kesan umum.
4. **Hipotesis pasangan/kelompok dapat diuji.** Klaim `pasangan`/`kelompok` disimpan sebagai hipotesis berlabel sumber, supaya kelak bisa diuji komputasional (kemiripan tematik-leksikal antar-surah berurutan vs acak) tanpa mencampur klaim dan bukti.
5. **Skema pembagian bersaing disimpan, bukan ditimpa.** Skema segmentasi yang bersaing adalah lapisan anotasi alternatif bersumber; field 'amud tidak menghapusnya.

## Gelombang pertama (diisi 11 Desember 2026, status draf)

Enam surah studi kasus dalam Klar (ed.) 2020. Rumusan 'amud di bawah adalah **draf kajian sendiri**, disusun untuk diuji terhadap studi kasus bab-bab itu; ini **bukan** rumusan Islahi dan tidak boleh dikutip sebagai rumusan Islahi. Status semuanya `draf` sampai bagian-bagian surah dipetakan ke tema porosnya dan pengecualiannya dicatat. Pasangan/kelompok sengaja dikosongkan: klaim Islahi tentang itu belum diverifikasi dari sumbernya.

| Surah | 'Amud (draf) | Penanda/bukti awal | Studi kasus Klar |
|---|---|---|---|
| 3, Al 'Imran | Keteguhan iman menghadapi ujian, perdebatan Ahli Kitab, dan kekalahan perang | Struktur naratif surah sebagai kesatuan puitis | Reda, bab 2 |
| 4, al-Nisa' | Keadilan sosial: hak perempuan, yatim, dan tatanan komunitas yang adil | Surah Madaniyah panjang; baca dengan pertanyaan lapisan redaksional Sinai | Sinai, bab 10 |
| 5, al-Ma'idah | Memenuhi akad dan batas-batas hukum dalam relasi dengan Allah dan Ahli Kitab | Pembuka perintah memenuhi akad; penutup soal Isa dan meja hidangan | Sinai, bab 10 |
| 19, Maryam | Rahmat Allah yang bekerja lewat kelahiran ajaib dan pembelaan terhadap Maryam dan Isa | Struktur cincin pembuka surah; kisah kelahiran sebagai poros | Zahniser, bab 4 |
| 20, Taha | Wahyu sebagai pengingat yang menenangkan, bukan kesengsaraan; keteguhan Musa menghadapi Fir'aun | Penanda wacana dan relasi intertekstual antar-bagian | El-Awa, bab 7 |
| 96, al-'Alaq | Membaca dengan nama Tuhan Pencipta melawan kesombongan manusia yang merasa cukup | Struktur yang bersaing dalam satu surah pendek; pergeseran dari wahyu pertama ke penolakan | Zellentin, bab 3 |

Contoh record gelombang pertama:

```json
{
  "surah": 19,
  "nama": "Maryam",
  "amud": "Rahmat Allah yang bekerja lewat kelahiran ajaib dan pembelaan terhadap Maryam dan Isa",
  "amud_sumber": "Draf kajian sendiri, 11 Des 2026; diuji terhadap Zahniser dalam Klar (ed.) 2020, bab 4. Bukan rumusan Islahi.",
  "amud_status": "draf",
  "pasangan": null,
  "kelompok": null,
  "catatan": "Struktur cincin pembuka surah; kisah kelahiran ajaib sebagai poros naratif."
}
```

## Langkah pengisian berikutnya

1. Uji enam rumusan gelombang pertama ke seluruh bagian surahnya; naikkan status ke `terverifikasi` hanya bila pengecualiannya sudah dicatat.
2. Isi `amud` untuk surah-surah yang sudah punya dossier/kajian di repo, dengan sumbernya.
3. Verifikasi klaim pasangan/kelompok Islahi dari sumbernya sebelum mengisi field `pasangan`/`kelompok`; setelah minimal satu kelompok lengkap, jalankan uji kemiripan antar-surah berurutan vs acak dan simpan hasilnya sebagai lapisan bukti terpisah.
