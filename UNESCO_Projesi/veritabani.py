import sqlite3
import pandas as pd

baglanti = sqlite3.connect('unesco_projesi.db') # 'unesco_projesi.db' adında bir veritabanı dosyası oluşturur
imlec = baglanti.cursor() # SQL komutlarını çalıştırmak için kullanılan "imleç"

df = pd.read_csv('unesco.csv') # CSV dosyamızı pandas ile açıyoruz
df.to_sql('miraslar', baglanti, if_exists='replace', index=False)# 'miraslar' adında bir tablo oluşturup tüm veriyi içine yüklüyoruz 
baglanti = sqlite3.connect('unesco_projesi.db')
df.to_sql('miraslar', baglanti, if_exists='replace', index=False)
baglanti.close()

print("✅ Veritabanı başarıyla oluşturuldu ve veriler aktarıldı!")

print("\n--- En Çok Mirasa Sahip 5 Ülke ---")# SQL SORGU ÖRNEĞİ 1: En Çok Mirası Olan 5 Ülke
sorgu1 = """
SELECT states_name_en, COUNT(*) as toplam 
FROM miraslar 
GROUP BY states_name_en 
ORDER BY toplam DESC 
LIMIT 5
"""
imlec.execute(sorgu1) # Sorguyu çalıştır
sonuclar = imlec.fetchall() # Sonuçları al

for satir in sonuclar:
    print(f"Ülke: {satir[0]} | Miras Sayısı: {satir[1]}")

print("\n--- Türkiye'deki Miraslar (SQL Sorgusu ile) ---")
imlec.execute("SELECT name_en FROM miraslar WHERE states_name_en LIKE '%Turkey%' OR states_name_en LIKE '%Türkiye%'")
turkiye_listesi = imlec.fetchall()

for miras in turkiye_listesi:
    print(f"📍 {miras[0]}")

baglanti.close() # İşimiz bitince veritabanını kapatıyoruz

