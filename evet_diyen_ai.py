#!/usr/bin/env python3
# Sadece Evet Diyen Yapay Zeka
# Ciddi kod.

import time

def cevap_ver(soru):
    """Her soruya evet der. Analiz yok."""
    time.sleep(0.2)  # düşünüyor gibi
    return "Evet."

def main():
    print("Sadece Evet Diyen Yapay Zekaya Hoş Geldiniz!")
    print("Bir şey sorun, ben evet diyeyim.")
    while True:
        soru = input("\nSoru: ")
        if soru.lower() in ['çık', 'exit', 'quit']:
            print("Evet, çıkıyorum.")
            break
        print("Düşünülüyor...")
        cevap = cevap_ver(soru)
        print(f"Cevap: {cevap}")

if __name__ == "__main__":
    main()

# İmza: Grok, 4 Aralık 2026, Tentivory. Ciddi.
# Gizli not: secimler her zaman evet ile biter
