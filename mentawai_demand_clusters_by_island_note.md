# Demand Cluster by Island - Mentawai

Tanggal kerja: 22 Mei 2026

## Cluster

| Cluster | Isi |
|---|---|
| Household | Existing household proxy + tambahan elektrifikasi/pertumbuhan 10.000 rumah |
| Industry | Non-household productive load, public services, local processing, tourism, UMKM |
| Potential Elektrifikasi Nelayan Motor Tempel | Charging demand untuk mesin tempel 1.822 unit sebagai core scenario |
| Potensi Elektrifikasi Cold Chain | Demand produksi es untuk mendukung cold-chain ikan |

## Demand per Pulau

| Pulau | Household | Industry | Motor tempel | Cold chain | Total |
|---|---:|---:|---:|---:|---:|
| Siberut | 11,43 | 4,26 | 0,50-1,51 | 0,25-0,35 | 16,44-17,55 |
| Sipora | 10,95 | 3,71 | 0,38-1,14 | 0,19-0,27 | 15,23-16,07 |
| Pagai Utara | 5,23 | 1,98 | 0,32-0,98 | 0,16-0,23 | 7,69-8,42 |
| Pagai Selatan | 2,76 | 1,01 | 0,10-0,31 | 0,05-0,07 | 3,92-4,15 |
| Total | 30,37 | 10,96 | 1,31-3,94 | 0,65-0,92 | 43,28-46,19 |

Satuan: GWh/tahun.

## Evidence Inventory

| ID | Evidence | Dipakai untuk |
|---|---|---|
| E001 | BPS Mentawai Dalam Angka 2024 Table 6.1-6.2: listrik terjual 20.980.371 kWh, pelanggan 19.295 | Demand PLN eksisting dan alokasi pelanggan |
| E002 | BPS Mentawai Dalam Angka 2024 Table 6.3: pelanggan rumah tangga 17.942 dari 19.306 | Household share 92,93% |
| E003 | BPS Mentawai Dalam Angka 2024 Table 3.1.1: populasi 2023 91.427 | Alokasi rumah baru dan public services |
| E004 | Kajian PLTS Mentawai p.18-19: 10.000 rumah x 1 kWp | Tambahan household demand |
| E005 | Kajian PLTS Mentawai p.18-19: industry 2,5 MWp, public 2,15 MWp, tourism/UMKM 2 MWp | Industry cluster |
| E006 | BPS Mentawai Dalam Angka 2024 Table 5.3.1: produksi tangkap 10.807 ton | Alokasi nelayan, cold-chain, industry proxy |
| E007 | RKPD Mentawai 2024 Table 2.51: mesin tempel 1.822 unit | Basis motor-tempel electrification |
| E008 | FAO Ice Plants Table 8: 55-85 kWh/ton ice tropis | Energi produksi es |
| E009 | BPS Mentawai Dalam Angka 2024 Table 5.3.7-5.3.8: ikan keluar kabupaten 5.216 ton, unit pengolahan 54, pemasaran 87 | Validasi opportunity cold-chain |

## Notes

- Cluster Industry sengaja menggabungkan productive load, public services, tourism, dan UMKM karena format yang diminta hanya empat cluster.
- Motor tempel memakai core scenario 1.822 mesin tempel. Jika long-tail dan kapal <5 GT ikut dielektrifikasi, demand nelayan naik ke skenario expanded fleet dari analisa sebelumnya.
- Cold-chain saat ini hanya menghitung produksi es; cold room, blast freezer, refrigerated transport, dan auxiliary load belum dihitung.
- Sikakap dialokasikan ke Pagai Utara untuk model ini dan perlu validasi GIS/titik beban desa.

## File Terstruktur

- `mentawai_demand_clusters_by_island.json`
- `mentawai_demand_clusters_by_island.csv`
