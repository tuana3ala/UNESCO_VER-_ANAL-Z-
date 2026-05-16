import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('unesco.csv') # verinin Python içindeki tablo hali 

# BÖLGELERE GÖRE DAĞILIM ( DAİRE  GRAFİĞİ )
plt.figure(figsize=(10, 7)) # Çizilecek grafik penceresinin boyutunu (en ve boy) ayarlar
df['region_en'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=140)# df['region_en'] sütunundaki değerleri sayar (.value_counts) ve pasta grafiği (.plot(kind='pie')) olarak hazırlar
plt.title('UNESCO Dünya Miraslarının Bölgelere Göre Dağılımı') # Grafiğin en üstüne başlık yazar
plt.ylabel('') # Grafiğin sol tarafındaki 'region_en' yazısını temizler
plt.show() # Grafiği gösteriri

# 1980 - 2024 ARASI YILLIK ARTIŞ
yillar = df[df['date_inscribed'] >= 1980]['date_inscribed'].value_counts().sort_index()# Kayıt yılı 1980'den büyük olanları ayırır, yılları sayar ve tarihe göre sıralar (.sort_index)
plt.figure(figsize=(12, 6)) # Yeni bir grafik penceresi oluşturur
yillar.plot(kind='line', marker='o', color='orange', linewidth=2)# Hazırlanan yıl verilerini çizgi grafiği (kind='line') olarak belirler, noktalar ekler (marker='o')
plt.title('1980-2024 Arası Yıllara Göre Eklenen Yeni Miras Sayısı')
plt.xlabel('Kayıt Yılı') # Alt eksenin ismini yazar
plt.ylabel('Miras Sayısı') # Yan eksenin ismini yazar
plt.show() # Grafiği gösteriri

# TÜRKİYE ANALİZİ
turkiye_miraslari = df[df['states_name_en'].str.contains('Türkiye|Turkey', na=False)]#Ülke ismi sütunun için 'Tüykiye' veya 'Turkey' geçen satırları bulup başka bir tablo oluşturur
print("-" * 30)
print(f"TÜRKİYE ANALİZİ")
print(f"Toplam Miras Sayısı: {len(turkiye_miraslari)}") # len() fonksiyonu tablonun kaç satırdan oluştuğunu yani miras sayısını bulur
print("-" * 30)
print("Kategori Dağılımı:")
print(turkiye_miraslari['category'].value_counts()) # kaçı Kültürel, kaçı Doğal onu sayıp yazdırır
print("-" * 30)
print(turkiye_miraslari[['name_en', 'date_inscribed']].to_string(index=False))# Sadece mirasın adını ve yılını içeren sütunları seçer ve yazdırır
