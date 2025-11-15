"""
Harf Kurtarma Operasyonu (Calc & Hang)
Adam Asmaca + Hesap Makinesi + Bonus Sistemi
"""

import random
import json
from colorama import Fore, init

init(autoreset=True)


ASMACA = [
    """
       ------
       |    |
            |
            |
            |
            |
    =========
    """,
    """
       ------
       |    |
       O    |
            |
            |
            |
    =========
    """,
    """
       ------
       |    |
       O    |
       |    |
            |
            |
    =========
    """,
    """
       ------
       |    |
       O    |
      /|    |
            |
            |
    =========
    """,
    """
       ------
       |    |
       O    |
      /|\\   |
            |
            |
    =========
    """,
    """
       ------
       |    |
       O    |
      /|\\   |
      /     |
            |
    =========
    """,
    """
       ------
       |    |
       O    |
      /|\\   |
      / \\   |
            |
    =========
    """
]

def skor_yukle(dosya="skorlar.json"):
    try:
        with open(dosya, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


def skor_kaydet(skorlar, dosya="skorlar.json"):
    try:
        with open(dosya, "w", encoding="utf-8") as f:
            json.dump(skorlar, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print("Skor kaydedilemedi:", e)


def skor_tablosu_goster(skorlar):
    print("\n==== YÜKSEK SKORLAR ====")
    if not skorlar:
        print("Henüz kayıt yok.")
        return
    sirali = sorted(skorlar, key=lambda x: x["skor"], reverse=True)
    for i, s in enumerate(sirali[:5], start=1):
        print(f"{i}. {s['isim']} - {s['skor']} puan")
    print("========================\n")


def kelime_sec():
    kelimeler = {
        "Meyve": ["elma", "armut", "muz", "portakal", "kiraz", "çilek"],
        "Hayvan": ["kedi", "köpek", "aslan", "fil", "zebra", "yılan"],
        "Teknoloji": ["bilgisayar", "internet", "telefon", "robot", "kodlama"]
    }
    kategori = random.choice(list(kelimeler.keys()))
    kelime = random.choice(kelimeler[kategori])
    return kategori, kelime


def kelime_gizle(kelime, tahminler):
    return " ".join([harf if harf in tahminler else "_" for harf in kelime])


def hesap_makinesi(bonus):
    print(Fore.CYAN + "\n--- HESAP MAKİNESİ MODU ---")
    print("Örnek: 5 + 3   |   Çıkmak için: çık\n")

    while True:
        giris = input("İşlem girin: ").strip()

        if giris.lower() in ["çık", "cik", "q", "exit"]:
            print("Hesap makinesinden çıkılıyor.\n")
            return bonus

        parcalar = giris.split()
        if len(parcalar) != 3:
            print(Fore.RED + "Format hatalı! Örnek: 4 * 2")
            continue

        a, islem, b = parcalar

        try:
            a = float(a)
            b = float(b)
        except:
            print(Fore.RED + "Geçersiz sayı!")
            continue

        if islem == "+":
            sonuc = a + b
        elif islem == "-":
            sonuc = a - b
        elif islem == "*":
            sonuc = a * b
        elif islem == "/":
            if b == 0:
                print(Fore.RED + "Sıfıra bölünemez!")
                continue
            sonuc = a / b
        else:
            print(Fore.RED + "Hatalı işlem türü!")
            continue

        print(Fore.GREEN + f"Sonuç: {sonuc}")
        bonus += 5
        print(Fore.GREEN + "✔ 5 bonus kazandınız!\n")



def oyun():
    kategori, kelime = kelime_sec()
    tahminler = []
    hak = 6
    toplam_hak = 6
    bonus = 0

    print(Fore.CYAN + "\n*** Harf Kurtarma Operasyonu (Calc & Hang) ***")
    print("Kelime tahmin oyununa hoş geldiniz!\n")

    while True:
        print(Fore.YELLOW + ASMACA[toplam_hak - hak])

        gizli = kelime_gizle(kelime, tahminler)
        print(f"Kelime: {gizli}")
        print(f"Kalan hak: {hak}")
        print("Tahmin edilen harfler:", ", ".join(tahminler) if tahminler else "Henüz yok")
        print(f"Bonus puan: {bonus}")

        if "_" not in gizli:
            print(Fore.GREEN + "\nTebrikler, kelimeyi buldunuz!")
            puan = bonus + hak * 5
            print(Fore.GREEN + f"Toplam puan: {puan} puan.")
            return puan

        if hak == 0:
            print(Fore.RED + "\nHaklarınız bitti! Oyun kaybedildi.")
            print(Fore.RED + f"Doğru kelime: {kelime}")
            return bonus

        giris = input("\nHarf tahmin edin (veya 'calc', 'hint', 'çık'): ").lower().strip()

        if giris in ["çık", "exit", "q"]:
            print("Oyun sonlandırıldı.")
            return bonus

        if giris == "calc":
            bonus = hesap_makinesi(bonus)
            continue

        if giris == "hint":
            if bonus >= 15:
                bonus -= 15
                print(Fore.MAGENTA + f"İpucu → Kategori: {kategori}")
            else:
                print(Fore.RED + "Yeterli bonus yok! (Gerekli: 15)")
            continue

        if len(giris) != 1 or not giris.isalpha():
            print(Fore.RED + "Sadece bir harf girin!")
            continue

        if giris in tahminler:
            print(Fore.YELLOW + "Bu harfi zaten denediniz!")
            continue

        tahminler.append(giris)

        if giris in kelime:
            print(Fore.GREEN + "Doğru tahmin!")
            bonus += 10
        else:
            print(Fore.RED + "Yanlış tahmin!")
            hak -= 1



def main():
    puan = oyun()
    isim = input("Adınızı girin: ")
    tablo = skor_yukle()
    tablo.append({"isim": isim, "skor": puan})
    skor_kaydet(tablo)
    skor_tablosu_goster(tablo)


if __name__ == "__main__":
    main()
