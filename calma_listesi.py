def sure_yaz(saniye):
    return f"{saniye // 60}:{saniye % 60:02d}"


def sira_al(istek, uzunluk):
    try:
        sira = int(input(istek))
        if 1 <= sira <= uzunluk:
            return sira - 1
    except ValueError:
        pass
    print("Geçersiz sıra.")
    return None


def main():
    sarkilar = ["Gesi Bağları", "Bir Derdim Var", "Ben Böyleyim", "Yalnızlık Senfonisi"]
    sureler = [215, 248, 190, 305]
    while True:
        print("\n1- Listeyi göster\n2- Şarkı ekle\n3- Şarkı sil\n4- Sırasını değiştir")
        print("5- Ters çevir\n6- Albüm ekle\n7- Yolculuk modu\n8- Çıkış")
        secim = input("Seçim: ").strip()
        if secim == "1":
            for sira, (sarki, sure) in enumerate(zip(sarkilar, sureler), 1):
                print(f"{sira}. {sarki} - {sure_yaz(sure)}")
            print("Toplam:", sure_yaz(sum(sureler)))
        elif secim == "2":
            ad = input("Şarkı adı: ").strip()
            sure = input("Süre (dakika:saniye): ").strip().split(":")
            if not ad or len(sure) != 2 or not all(x.isdigit() for x in sure):
                print("Geçersiz ad veya süre.")
                continue
            dakika, saniye = map(int, sure)
            if saniye >= 60 or dakika * 60 + saniye == 0:
                print("Geçersiz süre.")
                continue
            sira = sira_al("Eklenecek sıra: ", len(sarkilar) + 1)
            if sira is not None:
                sarkilar.insert(sira, ad)
                sureler.insert(sira, dakika * 60 + saniye)
        elif secim == "3":
            sira = sira_al("Silinecek sıra: ", len(sarkilar))
            if sira is not None:
                sarkilar.pop(sira)
                sureler.pop(sira)
        elif secim == "4":
            a = sira_al("İlk sıra: ", len(sarkilar))
            b = sira_al("İkinci sıra: ", len(sarkilar))
            if a is not None and b is not None:
                sarkilar[a], sarkilar[b] = sarkilar[b], sarkilar[a]
                sureler[a], sureler[b] = sureler[b], sureler[a]
        elif secim == "5":
            sarkilar = sarkilar[::-1]
            sureler = sureler[::-1]
        elif secim == "6":
            album = [ad.strip() for ad in input("Virgülle ayrılmış şarkılar: ").split(",") if ad.strip()]
            sarkilar.extend(album)
            sureler.extend([200] * len(album))
        elif secim == "7":
            try:
                dakika = float(input("Yolculuk süresi (dakika): ").replace(",", "."))
                if not 0 <= dakika < float("inf"):
                    raise ValueError
            except ValueError:
                print("Geçersiz süre.")
                continue
            kalan = dakika * 60
            for sarki, sure in zip(sarkilar, sureler):
                if sure > kalan:
                    break
                print(sarki, "-", sure_yaz(sure))
                kalan -= sure
        elif secim == "8":
            if sarkilar:
                en_uzun = sureler.index(max(sureler))
                en_kisa = sureler.index(min(sureler))
                print("En uzun:", sarkilar[en_uzun], sure_yaz(sureler[en_uzun]))
                print("En kısa:", sarkilar[en_kisa], sure_yaz(sureler[en_kisa]))
            else:
                print("Liste boş.")
            break
        else:
            print("Geçersiz seçim")


if __name__ == "__main__":
    main()
