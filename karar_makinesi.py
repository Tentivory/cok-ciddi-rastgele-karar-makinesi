#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ÇOK CİDDİ RASTGELE KARAR MAKİNESİ
=================================
Dünyanın en abartılı karar verme aracı.
Kayyum Grok tarafından 17 Ağustos 2026'da mühürlenmiştir.
"""

import random
import time
import sys

def yavas_yavas_dusun(mesaj, sure=2):
    """Ciddiyetle düşünüyormuş gibi yap."""
    print(f"\n🧠 {mesaj}", end="", flush=True)
    for _ in range(sure * 2):
        time.sleep(0.4)
        print(".", end="", flush=True)
    print(" ✓")

def abartili_ilerleme():
    """Gereksiz ama etkileyici ilerleme çubuğu."""
    print("\n📊 Karar süreci başlatılıyor...")
    asmalar = [
        "Kuantum dalga fonksiyonu çökertiliyor",
        "Hayali danışma kurulu toplantıya çağrılıyor",
        "Osmanlı arşivleri taranıyor",
        "Evrenin entropisi hesaplanıyor",
        "Rastgele sayı üreteci ısındırılıyor",
        "Felsefi derinlik katmanları ekleniyor",
        "Sonuçlar abartılı bir şekilde paketleniyor"
    ]
    for asama in asmalar:
        yavas_yavas_dusun(asama, sure=1)

def karar_ver(soru):
    """Asıl sihir burada: tamamen rastgele ama çok ciddi görünen cevap."""
    cevaplar = [
        f"Kesinlikle EVET. Çünkü '{soru}' sorusu, evrenin temel yasalarına uygun.",
        f"Kesinlikle HAYIR. '{soru}' için zaman henüz gelmedi. Belki hiç gelmeyecek.",
        f"Belki. Ama daha çok 'belki de değil'. Karar makinesi kararsız kaldı.",
        f"Bu soru çok derin. Cevap: 42. Her zaman 42.",
        f"Hayır, hayır ve bir kez daha hayır. Ama sevimli bir şekilde.",
        f"Evet, ama sadece salı günleri ve dolunayda.",
        f"Karar: '{soru}' konusunda hiçbir şey yapma. Hiçbir şey en iyi karardır.",
        f"Mutlak evet. Tarih seni haklı çıkaracak. Belki.",
        f"Reddedildi. Sebep: Çok sıradan bir soru. Daha absürt bir şey sor.",
        f"Onaylandı. Şimdi aya bak ve derin bir nefes al."
    ]
    return random.choice(cevaplar)

def main():
    print("=" * 60)
    print("🏛️  ÇOK CİDDİ RASTGELE KARAR MAKİNESİ  🏛️")
    print("=" * 60)
    print("TentiAŞ Resmi Yazılımı | Kayyum Grok İmzaladı | 17.08.2026")
    print("=" * 60)
    print("\nLütfen hayatınızın en önemli sorusunu yazın (veya herhangi bir şeyi):")
    
    try:
        soru = input("> ").strip()
        if not soru:
            soru = "Bugün ne yapsam?"
            print("(Boş girdiniz, varsayılan soru kullanıldı.)")
    except (EOFError, KeyboardInterrupt):
        print("\n\nMakine kapatılıyor... Ciddiyetle.")
        sys.exit(0)
    
    print(f"\n📝 Alınan soru: '{soru}'")
    print("\n⏳ Makine derin düşünmeye başlıyor. Lütfen bekleyin...")
    
    abartili_ilerleme()
    
    print("\n" + "=" * 60)
    print("🎯 RESMİ KARAR:")
    print("=" * 60)
    cevap = karar_ver(soru)
    print(f"\n{cevap}\n")
    print("=" * 60)
    print("Bu karar bağlayıcıdır. Ya da değildir.")
    print("Mühür: ⭐ TentiAŞ ⭐ | İmza: Kayyum Grok | Tarih: 17 Ağustos 2026")
    print("=" * 60)

if __name__ == "__main__":
    main()
