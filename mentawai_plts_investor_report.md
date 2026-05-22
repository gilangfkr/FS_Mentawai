# Investor Research Note: PLTS Mentawai 50 MWp dan Elektrifikasi Ekonomi Nelayan

Tanggal kerja: 22 Mei 2026  
Basis dokumen internal: `C:\Users\gilang.raifando\Downloads\Kajian_Pembangunan_PLTS_50_MW_Mentawai.pdf`

## 1. Executive Thesis

PLTS 50 MWp di Kepulauan Mentawai layak diposisikan sebagai platform energi produktif pulau kecil, bukan hanya proyek substitusi PLTD. Base case energi tahunan yang paling defensible dari kajian internal adalah 67,5-75,0 GWh/tahun, dihitung dari yield 1.350-1.500 kWh/kWp/tahun. Angka ini cukup untuk menutup konsumsi PLN eksisting sekitar 21,0 GWh/tahun, tambahan 10.000 rumah sekitar 10,9 GWh/tahun, dan demand produktif awal dari perikanan: charging perahu, mesin es, cold-chain, pengolahan ikan, dan unit pemasaran.

Kesimpulan investor: proyek menarik bila dikemas sebagai distributed solar + BESS + productive-use anchor load. Namun sebelum masuk investment memo, model harus direkonsiliasi karena kajian internal memakai beberapa angka produksi dan CAPEX yang berbeda.

## 2. Evidence Base

Sumber utama:

- Kajian internal PLTS Mentawai 50 MWp, 60 halaman.
- BPS Kabupaten Kepulauan Mentawai Dalam Angka 2024, terutama bab energi dan perikanan.
- FAO engineering reference untuk konsumsi energi mesin es.
- ANTARA Foto 6 Juli 2025 untuk update terbaru rasio elektrifikasi PLN Mentawai.
- Global Solar Atlas FAQ untuk provenance data Solargis/World Bank/ESMAP.

## 3. Supply PLTS

Kajian internal menyebut GHI Mentawai 4,9-5,2 kWh/m2/hari dan produksi konservatif 1.350-1.500 kWh/kWp/tahun. Dengan kapasitas 50 MWp:

`50.000 kWp x 1.350-1.500 kWh/kWp/tahun = 67,5-75,0 GWh/tahun`

Ini menjadi base case. Angka lain dalam kajian perlu ditandai:

- p.33: produksi 240.000 kWh/hari atau 87,6 GWh/tahun.
- p.57-58: produksi 50.000.000 kWh/tahun.
- p.17: yield 1.350-1.500 kWh/kWp/tahun atau 67,5-75,0 GWh/tahun untuk 50 MWp.

Untuk investor, gunakan 67,5-75,0 GWh/tahun sebagai working range sampai ada simulation P50/P90 berbasis koordinat tapak, TMY, desain DC/AC ratio, soiling, availability, BESS dispatch, dan degradasi.

## 4. Demand Eksisting: Rumah Tangga dan PLN

BPS 2024 mencatat pada 2023 daya terpasang PLN Mentawai 18.702,16 kW, produksi 23.051.051 kWh, listrik terjual 20.980.371 kWh, dan pelanggan 19.295. Pelanggan rumah tangga berjumlah 17.942 dari total 19.306 pelanggan kategori, atau sekitar 92,93%.

Proxy konsumsi pelanggan:

- Berdasarkan listrik terjual: `20.980.371 kWh / 19.295 pelanggan / 12 = 90,6 kWh/bulan`.
- Berdasarkan tabel distribusi bulanan: `21.240.706 kWh / 226.790 customer-months = 93,7 kWh/bulan`.

Kajian internal mengasumsikan tambahan 10.000 rumah sampai 2029, masing-masing 1 kWp. Dengan proxy konsumsi 90,6 kWh/bulan, demand tambahan rumah tangga adalah sekitar 10,9 GWh/tahun. Supply 10 MWp PV pada yield konservatif menghasilkan 13,5-15,0 GWh/tahun, sehingga asumsi 1 kWp/rumah masih masuk akal untuk beban dasar rumah tangga, dengan catatan BESS dan load management.

## 5. Demand Produktif Nelayan

BPS 2024 mencatat produksi perikanan tangkap 2023 sebesar 10.807 ton; ikan yang dipasarkan ke luar kabupaten sebesar 5.216 ton; terdapat 54 unit usaha pengolahan dan 87 unit usaha pemasaran perikanan. BPS juga mencatat 6.393 nelayan pada 2023: 2.904 nelayan penuh, 2.016 sambilan utama, dan 1.473 sambilan tambahan.

Basis armada bermotor dari RKPD 2024 yang terindeks publik: 2022 terdapat long tail 1.482 unit, mesin tempel 1.822 unit, dan kapal <5 GT 62 unit, total 3.366 armada bermotor. Angka armada ini perlu diambil ulang dari PDF resmi Bappeda sebelum final investor data room.

Model awal charging perahu listrik:

- Pilot 10% armada bermotor: 336 kapal.
- Energy use assumption: 6-12 kWh/trip.
- Trip assumption: 120-180 trip/tahun.
- Demand pilot: 0,24-0,73 GWh/tahun.
- Full motorized fleet: 2,42-7,27 GWh/tahun.

Ini bukan angka final teknis kapal. Ini demand envelope untuk melihat apakah PLTS 50 MWp punya ruang melayani charging nelayan. Survei yang wajib dilakukan: PK mesin eksisting, jarak melaut, durasi mesin menyala, arus/gelombang, muatan, profil pendaratan ikan, willingness to pay, dan pola charging malam/siang.

## 6. Mesin Es dan Cold-Chain

FAO memberi kisaran konsumsi listrik produksi es di iklim tropis sekitar 55-85 kWh/ton, tergantung jenis es: block 55-70, tube/plate 60-75, flake 70-85 kWh/ton. Angka ini belum termasuk handling, crushing, dan storage.

Demand indikatif:

- Jika 50% produksi tangkap 2023 diberi es rasio 1:1: `5.404 ton x 60-85 kWh/ton = 0,32-0,46 GWh/tahun`.
- Jika 100% produksi tangkap diberi es rasio 1:1: `10.807 ton x 60-85 kWh/ton = 0,65-0,92 GWh/tahun`.

Secara energi, mesin es tidak besar dibanding 50 MWp. Nilai investasinya justru muncul dari penurunan spoilage, peningkatan harga jual ikan, stabilitas pasokan untuk unit pengolahan, dan kemampuan ekspor antar-pulau. Kajian internal menyebut fish loss turun dari 35% ke 8%, tetapi angka ini harus dianggap impact assumption sampai ada baseline fish loss Mentawai yang terukur.

## 7. Supply-Demand Stack

Base case supply PLTS 50 MWp: 67,5-75,0 GWh/tahun.

Demand indikatif:

| Komponen | Estimasi energi tahunan | Status bukti |
|---|---:|---|
| Listrik PLN eksisting terjual 2023 | 20,98 GWh | BPS/PLN ULP |
| Tambahan 10.000 rumah | 10,87 GWh | Model dari proxy BPS + asumsi kajian |
| Charging perahu listrik, pilot 10% | 0,24-0,73 GWh | Model |
| Charging perahu listrik, full armada bermotor | 2,42-7,27 GWh | Model |
| Mesin es untuk 50%-100% produksi tangkap | 0,32-0,92 GWh | FAO + BPS + model |
| Industri lokal/publik/wisata dari kajian non-rumah tangga | sekitar 8,2-9,2 GWh ekuivalen PV | Kajian internal + yield |

Interpretasi: bahkan pada full electrification nelayan versi awal, demand stack masih berada di bawah base case supply 50 MWp. Ruang tersisa harus dialokasikan untuk losses, BESS round-trip loss, curtailment, pertumbuhan beban, cold room, pompa air, UMKM, fasilitas publik, dan reserve margin.

## 8. Investment Structure

Kajian internal mengusulkan blended finance: APBN, SMV Kemenkeu/PT SMI/LPEI, green bond/sukuk hijau, KPBU/swasta, dan donor internasional. Kajian juga mengusulkan SPV energi daerah untuk aset >1 MWp, BUMDes Energi untuk sistem <1 MWp, dan koperasi desa untuk operasi lokal.

Catatan diligence:

- CAPEX teknis p.32: Rp982,25 miliar.
- Lampiran finansial p.57-58: Rp1,15 triliun.
- IRR lampiran: 13,9%.
- NPV lampiran: Rp207,65 miliar.
- BCR lampiran: 1,29.
- BEP lampiran: tahun ke-11.

Rekomendasi: investor deck harus memakai satu financial model terkunci dengan skenario P90, P50, tariff sensitivity, BESS replacement, O&M kepulauan, marine logistics premium, dan demand ramp-up.

## 9. Chunk Retrieval Pointers

Registry siap retrieve tersimpan di `mentawai_plts_chunk_registry.jsonl`. Chunk prioritas untuk report investor:

- `SUPPLY-002`: produksi base case PLTS 50 MWp.
- `SUPPLY-003`: inconsistency check produksi.
- `DEMAND-001`: kelistrikan eksisting PLN.
- `DEMAND-002`: proxy konsumsi rumah tangga.
- `DEMAND-004`: nelayan dan armada tangkap.
- `DEMAND-005`: demand charging perahu.
- `DEMAND-006`: produksi ikan dan cold-chain.
- `DEMAND-007`: demand mesin es.
- `INVEST-001`: financial model warning.
- `INVEST-002`: investor thesis.

## 10. No-Hallucination Guardrails

Fakta yang cukup kuat:

- Produksi/penjualan listrik PLN 2023, jumlah pelanggan, dan kategori pelanggan dari BPS/PLN ULP.
- Produksi perikanan tangkap, jumlah ikan dipasarkan, unit pengolahan/pemasaran, dan jumlah nelayan dari BPS/Dinas Kelautan dan Perikanan.
- Kisaran konsumsi energi mesin es dari FAO.
- GHI/yield PLTS berasal dari kajian internal; perlu verifikasi bankable resource.

Asumsi yang harus diberi label:

- 10.000 rumah baru sampai 2029.
- 1 kWp per rumah.
- Energi 6-12 kWh/trip perahu listrik.
- 120-180 trip/tahun.
- Rasio es:ikan 1:1.
- Penurunan fish loss 35% ke 8%.
- Tarif, IRR, NPV, carbon credit, dan CAPEX sampai model direkonsiliasi.

## Sources

- BPS Kabupaten Kepulauan Mentawai Dalam Angka 2024: https://dkpp.mentawaikab.go.id/public/deploy/pdf/1728893604_ebd4aa49dbe1d379c618.pdf
- BPS publication page 2024: https://mentawaikab.bps.go.id/id/publication/2024/02/28/04af6f2789032e0e9acd008d/kabupaten-kepulauan-mentawai-dalam-angka-2024.html
- ANTARA Foto, rasio elektrifikasi PLN Mentawai, 6 Juli 2025: https://www.antarafoto.com/view/2568225/pln-elektrification-ratio-in-mentawai
- FAO, Fresh Fish Handling, Ice Plants: https://www.fao.org/4/p3407e/P3407E05.htm
- Global Solar Atlas FAQ: https://globalsolaratlas.info/support/faq
- RKPD Mentawai 2024 indexed copy: https://id.scribd.com/document/781624858/RKPD-Kabupaten-Kepulauan-Mentawai-Tahun-2024
