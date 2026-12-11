# Catatan Bacaan UCR — geometryqu

Tiga referensi digital dari perpustakaan UC Riverside (UC Library Search), diakses dan diverifikasi terbuka dengan akun UCR pada 11 Desember 2026 untuk klaster geometryqu + nazm-corpus. Semua akses bersifat online langsung, tanpa permintaan fisik dan tanpa unduhan isi buku. Ringkasan di bawah adalah parafrase dari abstrak, pengantar, dan daftar isi yang ditampilkan platform penerbit/katalog; tidak ada kutipan langsung. Bibliografi BibTeX pendamping: `bibliografi-ucr-quran.bib` di folder yang sama.

Catatan kejujuran metadata: metadata yang tidak ditampilkan katalog/platform tidak dikarang; lihat catatan per judul.

---

## Klaster Qur'an — geometryqu + nazm-corpus

### 1. *Structural Dividers in the Qur'an*, ed. Marianna Klar (Routledge, 2020)

**Metadata.** Editor Marianna Klar; Routledge (Taylor & Francis), London; edisi 1, pertama terbit 2020, eBook 7 Oktober 2020; 320 halaman; eBook ISBN 9781003010456; DOI [10.4324/9781003010456](https://doi.org/10.4324/9781003010456); seri Routledge Studies in the Qur'an. Akses: Full Access di Taylor & Francis setelah login institusi UCR.
Katalog: https://search.library.ucr.edu/discovery/fulldisplay?docid=cdi_informaworld_taylorfrancisbooks_10_4324_9781003010456_version2&vid=01CDL_RIV_INST:UCR
Platform: https://www.taylorfrancis.com/books/edit/10.4324/9781003010456/structural-dividers-qur-marianna-klar

**Daftar isi** (dikoreksi 11 Des 2026 terhadap daftar isi penerbit; versi awal catatan ini keliru menyebut isi babnya). 1. Structural Dividers in the Qur'an: Preliminary Remarks (Klar). Bagian I, struktur yang bersaing: 2. The Poetics of Surat Al 'Imran's Narrative Structure, Q 3 (Reda); 3. Beyond Ring Composition: Surat al-'Alaq, Q 96 (Zellentin); 4. The Miraculous Birth Stories in Surat Maryam, Q 19 (Zahniser). Bagian II, penanda struktural skala kecil: 5. Oaths in the Qur'an (Schmid); 6. A Preliminary Catalogue of Qur'anic Saj' Techniques (Klar); 7. Discourse Markers and Intertextual Relations: Surat Taha, Q 20 (El-Awa). Bagian III, surah komposit: 8. Introductory Oaths and Composite Surahs (Stewart); 9. Structural Coherence in the Qur'an (Abdel Haleem); 10. Redactional History of the Medinan Qur'an: Surat al-Nisa', Q 4, dan Surat al-Ma'idah, Q 5 (Sinai).

**Argumen kunci.**
- Teks Qur'an dapat dibaca sebagai satuan-satuan retoris yang dibatasi penanda yang dapat dikenali, bukan sekadar rangkaian ayat.
- Penandanya beragam skala: sumpah pembuka dan di tengah surah, saj' (ritme, rima, paralelisme morfologis), serta kata penghubung dan penanda wacana. Struktur dengan demikian bekerja dari level bunyi sampai level surah utuh.
- Studi kasusnya menunjukkan struktur yang bersaing dapat hidup berdampingan dalam satu surah (Al 'Imran, al-'Alaq, Maryam), dan surah Madaniyah panjang (al-Nisa', al-Ma'idah) perlu dibaca juga dengan pertanyaan redaksionalnya.
- Segmentasi teks tidak pernah netral: pendekatan yang berbeda menghasilkan pembagian yang berbeda, sehingga korpus harus menyimpan skema yang bersaing, bukan memaksakan satu.

**Konsep kunci:** structural dividers; struktur yang bersaing; sumpah sebagai penanda; saj'; penanda wacana; surah komposit.

**Cara pakai di repo.**
1. Taksonomi penanda batas (sumpah, saj', paralelisme, penanda wacana) menjadi skema fitur deteksi batas segmen di geometryqu, melengkapi deteksi simetri/ring composition yang sudah ada.
2. Studi kasus Reda (Al 'Imran), Zellentin (al-'Alaq), Zahniser (Maryam), dan El-Awa (Taha) menjadi kasus uji berlabel pakar untuk memvalidasi segmentasi otomatis nazm-corpus.
3. Gagasan struktur yang bersaing memberi prinsip anotasi: korpus menyimpan beberapa skema pembagian per surah beserta sumbernya, bukan satu segmentasi tunggal yang dianggap final.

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

**Sintesis klaster Qur'an.** Tiga judul ini saling mengunci: Mir memberi arsitektur makro (tiga level nazm dan 'amud), Klar memberi taksonomi penanda batas dari skala bunyi sampai surah utuh, El-Awa memberi mekanisme penghubungnya (relasi relevansi). Untuk geometryqu/nazm-corpus, ketiganya menyarankan model data berlapis: hierarki Mir sebagai struktur, penanda Klar sebagai fitur batas segmen, dan skor relasi El-Awa sebagai bobot graf munasabah — dengan skema pembagian yang bersaing disimpan sebagai lapisan alternatif bersumber, bukan ditimpa.

---

## Judul target yang tidak tersedia digital (tidak dimintakan fisiknya)

- Michel Cuypers, *The Composition of the Qur'an* (Bloomsbury, 2015) — rekaman UCR hanya menawarkan Interlibrary Loan.
- Raymond Farrin, *Structure and Qur'anic Interpretation* (2014) — hanya Interlibrary Loan.
- Salwa El-Awa, *Textual Relations in the Qur'ān* versi buku (Routledge, 2006) — hanya salinan fisik; diganti versi disertasinya (no. 2).
- Mustansir Mir, *Coherence in the Qur'an* versi buku (1986) — hanya fisik; diganti versi disertasinya (no. 3).
- Richard Susskind, *Tomorrow's Lawyers* — semua versi yang ditemukan hanya fisik; diganti *Liquid Legal* dan *Justice Apps* (no. 8–9).
