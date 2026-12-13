# Pedigree Tree 🧬

Pustaka Python ringan tanpa dependensi eksternal (*zero-dependency*) untuk mencatat silsilah indukan multi-generasi, melacak nomor ring/ID, serta menghitung estimasi tanggal penetasan pada penangkaran burung maupun hewan ternak.

## Fitur Utama
- **Pelacakan Silsilah Multi-Generasi:** Menyusun pohon keluarga dari indukan (F0) hingga keturunan (F1, F2, dst.).
- **Kalkulator Penetasan:** Menghitung otomatis perkiraan tanggal menetas berdasarkan tanggal bertelur dan masa inkubasi spesies.
- **Ekspor JSON:** Memudahkan integrasi data silsilah ke aplikasi web, spreadsheet, atau database.

## Cara Penggunaan

```python
from pedigree import Animal, BreedingRecord

# Mendaftarkan indukan
jantan = Animal(ring_id="RING-001", name="Bima", gender="M")
betina = Animal(ring_id="RING-002", name="Sinta", gender="F")

# Mencatat anakan
anakan = Animal(
    ring_id="RING-003",
    name="Gatotkaca",
    gender="M",
    sire=jantan,
    dam=betina
)

print(anakan.get_lineage())

# Menghitung estimasi menetas (misal masa inkubasi 14 hari)
record = BreedingRecord(pair_code="KDG-A1", sire=jantan, dam=betina)
print("Estimasi menetas:", record.estimate_hatch_date("2026-12-01", incubation_days=14))
