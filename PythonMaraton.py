import time

# ==========================================
# 1. KARAKTER OLUŞTURMA VE BAŞLANGIÇ DEĞERLERİ
# ==========================================
karakter_adi = input("Adınızı giriniz: ").title()
ogrenilecek_dil = input("Öğrenmek İstediğiniz Dili ve Seviyenizi giriniz (Örn: Almanca B2): ").title()

# Her şey sıfırdan, tertemiz başlıyor!
toplam_yazilim_saati = 0.0
toplam_dil_kelimesi = 0
toplam_spor_sayisi = 0

toplam_xp = 0
seviye = 1

print(f"\n⚔️ {karakter_adi} için RPG Görev Takip Sistemi Başlatıldı! ⚔️")
print("--------------------------------------------------")

# ==========================================
# 2. GÖREV DÖNGÜSÜ (FOR DÖNGÜSÜ)
# ==========================================
gorevler = [
    ("Python Pratiği Yapmak", 100),
    (f"{ogrenilecek_dil} Çalışması (10 Kelime + Cümle)", 100),
    ("Spor Yapmak", 100)
]

for gorev_adi, gorev_xp in gorevler:
    print(f"\n⚡ Mevcut Görev: {gorev_adi}")
    secim = input("Bu görevi tamamladın mı? (evet/hayır): ").lower()

    if secim == "evet":
        print("Sistem işleniyor... Görev tamamlanıyor...")

        # Yüklenme simülasyonu
        sayac = 0
        while sayac < 2:
            print("⏳ XP ve Veriler İşleniyor...")
            time.sleep(0.75)
            sayac += 1

        toplam_xp += gorev_xp
        print(f"✅ Tebrikler! {gorev_xp} XP kazandın.")

        # Görev tamamlandıkça sayaçları doğrudan güncelliyoruz
        if "Python" in gorev_adi:
            bugun_saat = int(input("Bugün kaç saat Python çalıştınız?: "))
            toplam_yazilim_saati += bugun_saat
        elif "Çalışması" in gorev_adi:
            toplam_dil_kelimesi += 10
        elif "Spor" in gorev_adi:
            toplam_spor_sayisi += 1

    else:
        print("❌ Görev atlandı. İlerleme kaydedilemedi.")

# ==========================================
# 3. YAZILIM RÜTBE VE İLERLEME MOTORU
# ==========================================
if toplam_yazilim_saati < 50:
    yazilim_rutbe = "Yazılımcı Olmak İsteyen Kişi"
    yazilim_hedef_saat = 50
elif toplam_yazilim_saati < 150:
    yazilim_rutbe = "Developer"
    yazilim_hedef_saat = 150
elif toplam_yazilim_saati < 350:
    yazilim_rutbe = "Mid-Level Developer"
    yazilim_hedef_saat = 350
else:
    yazilim_rutbe = "Senior Developer"
    yazilim_hedef_saat = 500

# Bir sonraki rütbeye giden yüzde hesabı
yazilim_yuzde = (toplam_yazilim_saati / yazilim_hedef_saat) * 100

# ==========================================
# 4. GÜNÜN SONU VE BÜYÜK GELİŞİM RAPORU
# ==========================================
print("\n==================================================")
print(f"📊 {karakter_adi.upper()} İÇİN GÜNÜN SONU RAPORU:")
print(f"✨ Günlük Kazanılan XP: {toplam_xp}")

if toplam_xp >= 200:
    seviye += 1
    print(f"🎉 TEBRİKLER! Günlük Disiplin Sayesinde Seviye Atladın! Yeni Seviyen: {seviye}")

print("--------------------------------------------------")
print("📈 BÜYÜK GELİŞİM TABLOSU:")
# İşte tam istediğin o format: Mevcut Rütbe -> İlerleme/Hedef Saat (%Yüzde)
print(f"💻 [YAZILIM] : {yazilim_rutbe} -> {toplam_yazilim_saati:.1f}/{yazilim_hedef_saat} Saat (%{yazilim_yuzde:.1f})")
print("==================================================")