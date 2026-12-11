# Catatan Bacaan UCR — geometryqu

Tiga referensi digital dari perpustakaan UC Riverside (UC Library Search), diakses dan diverifikasi terbuka dengan akun UCR pada 11 Desember 2026 untuk klaster geometryqu + nazm-corpus. Semua akses bersifat online langsung, tanpa permintaan fisik dan tanpa unduhan isi buku. Ringkasan di bawah adalah parafrase dari abstrak, pengantar, dan daftar isi yang ditampilkan platform penerbit/katalog; tidak ada kutipan langsung. Bibliografi BibTeX pendamping: `bibliografi-ucr-quran.bib` di folder yang sama.

Catatan kejujuran metadata: metadata yang tidak ditampilkan katalog/platform tidak dikarang; lihat catatan per judul.

---

## Klaster Qur'an — geometryqu + nazm-corpus

### 1. *Structural Dividers in the Qur'an*, ed. Marianna Klar (Routledge, 2020)

**Metadata.** Editor Marianna Klar; Routledge (Taylor & Francis), London; edisi 1, pertama terbit 2020, eBook 7 Oktober 2020; 320 halaman; eBook ISBN 9781003010456; DOI [10.4324/9781003010456](https://doi.org/10.4324/9781003010456); seri Routledge Studies in the Qur'an. Akses: Full Access di Taylor & Francis setelah login institusi UCR.
Katalog: https://search.library.ucr.edu/discovery/fulldisplay?docid=cdi_informaworld_taylorfrancisbooks_10_4324_9781003010456_version2&vid=01CDL_RIV_INST:UCR
Platform: https://www.taylorfrancis.com/books/edit/10.4324/9781003010456/structural-dividers-qur-marianna-klar

**Daftar isi.** Pengantar (Klar); 1. Pembacaan linear/turunnya wahyu (Sinai); 2. Pembatas struktural dalam Surah al-An'am (Zahniser); 3. Awal/akhir sebagai pembatas: Surah al-Nisa' (Klar); 4. Pembatas struktural dalam Surah al-Kahf (El-Awa); 5. Refrain dan formula pembuka dalam Surah al-Qamar (Cuypers); 6. Pola struktural dalam tafsir al-Biqa'i (Saleh); 7. Pengulangan frasa dalam tafsir Tabari (Klar); 8. Tanda penutup 'ain dalam mushaf India (Haq); 9. Tanda rukuk dalam mushaf Asia Selatan (Pink); 10. Tanda 'ayn (Elmaz); 11. Pembatas dalam terjemahan Pickthall (Gonzalez); 12. Konvensi pembagian dalam terjemahan modern (Hjelm).

**Argumen kunci.**
- Teks Qur'an dapat dibaca sebagai satuan-satuan retoris yang dibatasi penanda yang dapat dikenali, bukan sekadar rangkaian ayat.
- Penandanya beragam lintas zaman: refrain, formula pembuka, pengulangan frasa, sampai tanda fisik mushaf seperti rukuk dan 'ain. Struktur dengan demikian adalah fenomena tekstual sekaligus material dan resepsi.
- Studi kasusnya menunjukkan pembacaan struktural bekerja pada level surah utuh (al-An'am, al-Nisa', al-Kahf, al-Qamar) dan di dalam tradisi tafsir (al-Biqa'i, Tabari).
- Terjemahan modern mewarisi sekaligus menciptakan pembagian struktural; segmentasi teks tidak pernah netral.

**Konsep kunci:** structural dividers; satuan retoris; refrain sebagai penanda batas; tanda mushaf (rukuk, 'ain/'ayn).

**Cara pakai di repo.**
1. Taksonomi penanda batas (refrain, formula, pengulangan, tanda mushaf) menjadi skema fitur deteksi batas segmen di geometryqu, melengkapi deteksi simetri/ring composition yang sudah ada.
2. Bab El-Awa tentang al-Kahf dan bab Cuypers tentang al-Qamar menjadi kasus uji berlabel pakar untuk memvalidasi segmentasi otomatis nazm-corpus.
3. Bab tanda rukuk/'ain memberi lapisan anotasi historis: korpus menyimpan beberapa skema pembagian yang bersaing per surah, bukan satu segmentasi tunggal yang dianggap final.

### 2. *Textual Relations in the Qur'an*, Salwa M. S. El-Awa (disertasi PhD, SOAS, 2002)

**Metadata.** Disertasi PhD, School of Oriental and African Studies (SOAS), University of London, 2002; 303 halaman; bahasa Inggris; pembimbing M. A. S. Abdel Haleem; ISBN dan DOI tidak ditampilkan; nomor ProQuest 1978456253. Versi buku (Routledge, 2006) hanya tersedia fisik di UCR, jadi yang diakses adalah versi disertasinya.
Katalog: https://search.library.ucr.edu/discovery/fulldisplay?docid=cdi_proquest_journals_1978456253&vid=01CDL_RIV_INST:UCR
Platform: https://www.proquest.com/docview/1978456253

**Struktur.** Judul bab persis tidak ditampilkan di ProQuest. Menurut abstraknya: pengantar berisi tinjauan kajian koherensi Qur'an terdahulu; bab 1–2 landasan teori; bab 3–5 studi kasus Surah al-Ahzab, al-Qiyama, dan al-Talaq.

**Argumen kunci.**
- Koherensi Qur'an dapat dijelaskan dengan teori relevansi (relevance theory) dari pragmatik: pembaca menghubungkan bagian-bagian teks lewat inferensi relevansi, bukan hanya lewat penanda kohesi permukaan.
- Hubungan antar-bagian teks bekerja pada level ayat maupun surah; pola hubungan itulah yang membuat surah terasa utuh meski topiknya bergeser.
- Tiga studi kasus menunjukkan pergeseran topik yang tampak meloncat sebenarnya terikat relasi retoris yang dapat dipetakan.
- Kerangkanya menjembatani munasabah klasik dengan linguistik teks modern.

**Konsep kunci:** teori relevansi; relasi tekstual; koherensi vs kohesi; inferensi pembaca.

**Cara pakai di repo.**
1. Teori relevansi menjadi model skor untuk sisi graf nazm-corpus: bobot relasi antar-ayat dihitung dari kedekatan inferensial, bukan hanya kemiripan leksikal.
2. Analisis al-Ahzab, al-Qiyama, dan al-Talaq menjadi gold standard anotasi relasi untuk melatih dan mengevaluasi modul munasabah geometryqu.
3. Pembedaan kohesi permukaan vs koherensi inferensial menjadi dua lapisan fitur terpisah di korpus, sehingga pengguna dapat melihat mana kaitan yang ditandai teks dan mana yang disimpulkan pembaca.

### 3. *Thematic and Structural Coherence in the Qur'an: A Study of 'Islahi's Concept of 'Nazm'*, Mustansir Mir (disertasi PhD, University of Michigan, 1983)

**Metadata.** Disertasi PhD, University of Michigan, Amerika Serikat, 1983; 276 halaman; bahasa Inggris; ISBN, DOI, dan pembimbing tidak ditampilkan; nomor ProQuest 303177483. Versi buku *Coherence in the Qur'an* (1986) hanya tersedia fisik di UCR, jadi yang diakses adalah versi disertasinya.
Katalog: https://search.library.ucr.edu/discovery/search?vid=01CDL_RIV_INST%3AUCR&query=any%2Ccontains%2CCoherence%20in%20the%20Qur%27an%20Mustansir%20Mir
Platform: https://www.proquest.com/docview/303177483

**Struktur.** Judul bab persis tidak ditampilkan di ProQuest; abstraknya menguraikan tiga level nazm menurut Amin Ahsan Islahi sebagai kerangka analisis.

**Argumen kunci.**
- Islahi membaca Qur'an sebagai teks yang tertata (nazm) pada tiga level: di dalam surah, antar-surah dalam kelompok (surah groups), dan keseluruhan Qur'an sebagai satu kesatuan.
- Setiap surah mempunyai tema sentral ('amud) yang mengikat bagian-bagiannya; pasangan surah yang berurutan saling melengkapi.
- Kelompok-kelompok surah tersusun dengan pola yang berulang, sehingga urutan mushaf bukan acak melainkan arsitektur tematik.
- Mir menilai kekuatan sekaligus batas klaim Islahi dan menempatkannya dalam tradisi munasabah.

**Konsep kunci:** nazm; 'amud (tema poros); pasangan surah; kelompok surah.

**Cara pakai di repo.**
1. Tiga level nazm menjadi cetak biru hierarki data nazm-corpus: ayat < surah < pasangan/kelompok < mushaf utuh.
2. Konsep 'amud menjadi field anotasi tema poros per surah dan fitur pencarian tematik di geometryqu.
3. Hipotesis pasangan/kelompok surah diuji secara komputasional: ukur kemiripan tematik-leksikal antar-surah berurutan dibandingkan pasangan acak, lalu tampilkan hasilnya sebagai lapisan bukti, bukan klaim.

**Sintesis klaster Qur'an.** Tiga judul ini saling mengunci: Mir memberi arsitektur makro (tiga level nazm dan 'amud), Klar memberi taksonomi penanda batas mikro dan historis, El-Awa memberi mekanisme penghubungnya (relasi relevansi). Untuk geometryqu/nazm-corpus, ketiganya menyarankan model data berlapis: hierarki Mir sebagai struktur, penanda Klar sebagai fitur batas segmen, dan skor relasi El-Awa sebagai bobot graf munasabah — dengan skema pembagian historis (rukuk/'ain) disimpan sebagai lapisan alternatif, bukan ditimpa.

---

## Judul target yang tidak tersedia digital (tidak dimintakan fisiknya)

- Michel Cuypers, *The Composition of the Qur'an* (Bloomsbury, 2015) — rekaman UCR hanya menawarkan Interlibrary Loan.
- Raymond Farrin, *Structure and Qur'anic Interpretation* (2014) — hanya Interlibrary Loan.
- Salwa El-Awa, *Textual Relations in the Qur'ān* versi buku (Routledge, 2006) — hanya salinan fisik; diganti versi disertasinya (no. 2).
- Mustansir Mir, *Coherence in the Qur'an* versi buku (1986) — hanya fisik; diganti versi disertasinya (no. 3).
- Richard Susskind, *Tomorrow's Lawyers* — semua versi yang ditemukan hanya fisik; diganti *Liquid Legal* dan *Justice Apps* (no. 8–9).
