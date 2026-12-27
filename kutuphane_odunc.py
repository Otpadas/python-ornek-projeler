def main():
    rafta = ["Simyacı", "Kürk Mantolu Madonna", "Suç ve Ceza", "1984", "Sefiller", "Dune"]
    oduncte = []
    while True:
        print("\n1- Raftaki kitaplar\n2- Kitap ödünç al\n3- Kitap iade et")
        print("4- Kitap bağışla\n5- Ara\n6- İstatistik\n7- Çıkış")
        secim = input("Seçim: ").strip()
        if secim == "1":
            for kitap in sorted(rafta):
                print(kitap)
        elif secim == "2":
            kitap = input("Kitap adı: ").strip()
            if kitap in oduncte:
                print("Bu kitap şu an başkasında")
            elif kitap not in rafta:
                print("Kütüphanede böyle bir kitap yok")
            elif len(oduncte) >= 3:
                print("En fazla 3 kitap ödünç alabilirsiniz.")
            else:
                rafta.remove(kitap)
                oduncte.append(kitap)
        elif secim == "3":
            kitap = input("İade edilecek kitap: ").strip()
            if kitap in oduncte:
                oduncte.remove(kitap)
                rafta.append(kitap)
            else:
                print("Bu kitap ödünç listesinde yok.")
        elif secim == "4":
            kitap = input("Yeni kitap adı: ").strip()
            if kitap and kitap not in rafta and kitap not in oduncte:
                rafta.append(kitap)
            else:
                print("Kitap eklenemedi.")
        elif secim == "5":
            kelime = input("Aranacak kelime: ").strip().casefold()
            bulundu = False
            for liste, yer in [(rafta, "Rafta"), (oduncte, "Ödünçte")]:
                for kitap in liste:
                    if kelime in kitap.casefold():
                        print(kitap, "-", yer)
                        bulundu = True
            if not bulundu:
                print("Kitap bulunamadı.")
        elif secim == "6":
            tum_kitaplar = rafta + oduncte
            en_uzun = max(tum_kitaplar, key=len) if tum_kitaplar else "-"
            print(f"Rafta: {len(rafta)}, Ödünçte: {len(oduncte)}")
            print(f"En uzun isimli kitap: {en_uzun}, Toplam: {len(tum_kitaplar)}")
        elif secim == "7":
            if oduncte:
                print("İade edilmemiş kitaplarınız var:")
                for kitap in oduncte:
                    print(kitap)
            break
        else:
            print("Geçersiz seçim")


if __name__ == "__main__":
    main()
