def main():
    olcumler = []
    while True:
        giris = input("Oksijen yüzdesi veya bitti: ").strip()
        if giris.lower() == "bitti":
            if len(olcumler) >= 3:
                break
            print("En az 3 ölçüm gerekli.")
            continue
        try:
            deger = float(giris.replace(",", "."))
        except ValueError:
            print("Geçersiz ölçüm")
            continue
        if not 0 <= deger <= 100:
            print("Geçersiz ölçüm")
            continue
        olcumler.append(deger)

    ortalama = sum(olcumler) / len(olcumler)
    en_dusuk = min(olcumler)
    en_yuksek = max(olcumler)
    print(f"Toplam ölçüm: {len(olcumler)}")
    print(f"Ortalama oksijen: {ortalama:.2f}")
    print(f"En düşük: {en_dusuk}, saat {olcumler.index(en_dusuk) + 1}")
    print(f"En yüksek: {en_yuksek}, saat {olcumler.index(en_yuksek) + 1}")
    tehlikeli = [deger for deger in olcumler if deger < 19]
    print("Tehlikeli ölçümler:", tehlikeli)

    en_uzun = 0
    seri = 0
    for deger in olcumler:
        if deger >= 19:
            seri += 1
            en_uzun = max(en_uzun, seri)
        else:
            seri = 0
    print("19 ve üstünde en uzun süre:", en_uzun, "saat")
    son_uc = olcumler[-3:]
    if son_uc[0] > son_uc[1] > son_uc[2]:
        print("UYARI: Oksijen düşüşte!")
    for saat, deger in enumerate(olcumler, 1):
        print(f"{saat}. saat | {deger:.1f} | {'#' * int(deger // 5)}")
    if ortalama < 19:
        print("İSTASYONU TAHLİYE EDİN!")


if __name__ == "__main__":
    main()
