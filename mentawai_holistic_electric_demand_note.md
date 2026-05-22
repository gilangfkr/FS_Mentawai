# Holistic Electric Demand Dissection - Kepulauan Mentawai

Tanggal kerja: 22 Mei 2026

## Metode Ringkas

Model ini memecah demand listrik Mentawai menjadi tujuh kelompok:

1. Demand PLN eksisting 2023.
2. Tambahan rumah tangga/elektrifikasi 10.000 rumah.
3. Charging motor penggerak perahu nelayan.
4. Mesin es dan cold-chain awal.
5. Fasilitas publik: lapas/kantor/sekolah/puskesmas.
6. Industri lokal: pengolahan ikan, pisang, kelapa.
7. Wisata dan UMKM.

Data eksisting memakai BPS/PLN dan Dinas Kelautan Perikanan. Demand yang belum punya meter aktual diperlakukan sebagai skenario. Alokasi per pulau memakai proxy yang sederhana: pelanggan PLN untuk demand eksisting, populasi untuk rumah tangga dan fasilitas publik, produksi perikanan untuk charging/cold-chain/industri, dan alokasi model untuk wisata.

## Ringkasan Sistem

| Komponen | Estimasi Demand |
|---|---:|
| PLN eksisting 2023 | 20,98 GWh/tahun |
| Tambahan 10.000 rumah | 10,87 GWh/tahun |
| Charging perahu nelayan, full armada bermotor | 2,42-7,27 GWh/tahun |
| Mesin es untuk produksi tangkap | 0,65-0,92 GWh/tahun |
| Fasilitas publik | 3,06 GWh/tahun |
| Industri lokal | 3,56 GWh/tahun |
| Wisata dan UMKM | 2,85 GWh/tahun |
| Total sebelum reserve | 44,40-49,52 GWh/tahun |

Dengan yield PLTS 1.350-1.500 kWh/kWp/tahun, total demand ini setara kebutuhan sekitar 29,6-36,7 MWp sebelum reserve, atau 34,0-42,2 MWp jika diberi reserve 15%. Ini berarti rencana 50 MWp masih memiliki ruang untuk BESS losses, pertumbuhan demand, cold-room tambahan, pompa air, dan ekspansi usaha produktif.

## Pecahan Per Pulau

| Pulau | Demand sebelum reserve | Kebutuhan PLTS dengan 15% reserve | Rekomendasi alokasi dari 50 MWp |
|---|---:|---:|---:|
| Siberut | 16,87-18,84 GWh/tahun | 12,9-16,0 MWp | 17 MWp |
| Sipora | 15,56-17,04 GWh/tahun | 11,9-14,5 MWp | 15 MWp |
| Pagai Utara | 7,97-9,24 GWh/tahun | 6,1-7,9 MWp | 8 MWp |
| Pagai Selatan | 4,00-4,40 GWh/tahun | 3,1-3,7 MWp | 4 MWp |
| Cadangan sistem/ekspansi | - | - | 6 MWp |
| Total | 44,40-49,52 GWh/tahun | 34,0-42,2 MWp | 50 MWp |

## Interpretasi Investor

Siberut adalah prioritas equity dan latent demand karena populasi terbesar dan output perikanan terbesar. Sistem sebaiknya modular multi-node karena beban tersebar di Siberut Selatan, Barat Daya, Tengah, Utara, dan Barat.

Sipora adalah prioritas anchor load karena pelanggan PLN eksisting paling besar, pusat pemerintahan, serta basis wisata/UMKM. Pulau ini cocok menjadi demonstrator awal untuk smart microgrid, BESS, dan dashboard investor.

Pagai Utara, termasuk Sikakap dalam model alokasi ini, penting sebagai hub logistik dan perikanan. Fokus desain: charging perahu, mesin es, cold room, pasar ikan, dan layanan pelabuhan.

Pagai Selatan memiliki demand lebih kecil tetapi penting untuk pemerataan akses dan resiliency. Pendekatan terbaik adalah PLTS desa modular dengan targeted productive-use nodes.

## Catatan Validasi

- Sikakap dialokasikan ke Pagai Utara untuk model ini; perlu verifikasi GIS/village-level sebelum final.
- Demand PLN per kecamatan belum tersedia; angka per pulau memakai proxy jumlah pelanggan.
- Demand perahu listrik perlu survei PK mesin, jarak melaut, durasi operasi, arus, muatan, dan pola charging.
- Demand mesin es belum mencakup cold room, storage auxiliaries, dan distribusi dingin.
- Demand wisata adalah assumption allocation, bukan data meter aktual.

## File Terstruktur

- `mentawai_holistic_electric_demand_by_island.json`
- `mentawai_holistic_electric_demand_by_island.csv`
