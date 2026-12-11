import os

"""
Catatan kecil di balik review satu baris ini.

Beat pertama membuka dengan skor bintang, lalu memperkenalkan
robot vacuum yang diberi nama seolah anggota rumah yang merepotkan.
Beat kedua membalik keadaan lewat petir dan selimut, saat rumah
yang tadi dikeluhkan berubah jadi tempat berlindung.
Beat penutup mengunci nada sayangnya lewat kalimat rescue, jadi
keluhannya terasa seperti terima kasih yang menyamar.
"""


def saring_yelpan_anjing(kandidat_baris):
    """Pastikan baris review layak ditulis apa adanya."""
    if not kandidat_baris.strip():
        raise ValueError("baris review tidak boleh kosong")
    if "\n" in kandidat_baris or "\r" in kandidat_baris:
        raise ValueError("baris review harus tetap satu baris")
    if len(kandidat_baris) > 199:
        raise ValueError("baris review melebihi 199 karakter")
    return kandidat_baris

LINE = "2 stars: Gary the robot vacuum gets charged every night; my 'in a minute' lasts 47. But when thunder hits, he squeezes under my blanket. Turns out we're both rescues."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(saring_yelpan_anjing(LINE) + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
