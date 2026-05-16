import discord
from discord.ext import commands
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

# Bot Ayarları ve İzinler
intents = discord.Intents.default()
intents.message_content = True # Mesajları okuyabilmesi için şart
bot = commands.Bot(command_prefix='!', intents=intents)

# UNESCO Veritabanı Fonksiyonu (SQL ile veri çekme)
def veri_getir(sorgu):
    conn = sqlite3.connect('unesco_projesi.db')
    df_sql = pd.read_sql_query(sorgu, conn)
    conn.close()
    return df_sql

@bot.event
async def on_ready():
    print(f'Sistem hazır! Bot Giriş Yaptı: {bot.user}\nBotun özellikleri:\n-Tür')

# Türkiye Özeti 
@bot.command()
async def unesco_tr(ctx):
    df_tr = veri_getir("SELECT name_en FROM miraslar WHERE states_name_en LIKE '%Turkey%' OR states_name_en LIKE '%Türkiye%'")
    toplam = len(df_tr)
    mesaj = f"🇹🇷 **Türkiye'deki UNESCO Mirasları**\nŞu an listemizde toplam **{toplam}** adet miras alanı bulunuyor!"
    await ctx.send(mesaj)

# Grafik Gönderme 
@bot.command()
async def grafik(ctx):
    await ctx.send("📊 Grafik hazırlanıyor, lütfen bekleyin...")
    
    # Veriyi çekip grafik oluşturma
    df = pd.read_csv('unesco.csv')
    plt.figure(figsize=(8, 6))
    df['region_en'].value_counts().plot(kind='pie', autopct='%1.1f%%')
    plt.title('Dünya Mirasları Bölge Dağılımı')
    plt.ylabel('')
    
    # Grafiği resim olarak kaydet
    plt.savefig('gecici_grafik.png')
    plt.close()
    
    # Resmi Discord'a gönder
    with open('gecici_grafik.png', 'rb') as f:
        picture = discord.File(f)
        await ctx.send(file=picture)
    
    # Temizlik (Resmi siliyoruz)
    os.remove('gecici_grafik.png')

# Rastgele Miras Önerisi
@bot.command()
async def oner(ctx):
    conn = sqlite3.connect('unesco_projesi.db')
    imlec = conn.cursor()
    imlec.execute("SELECT name_en, states_name_en FROM miraslar ORDER BY RANDOM() LIMIT 1")
    miras = imlec.fetchone()
    conn.close()
    await ctx.send(f"🌍 **Keşfetmeye Ne Dersin?**\n**Miras Adı:** {miras[0]}\n**Ülke:** {miras[1]}")


bot.run("token")