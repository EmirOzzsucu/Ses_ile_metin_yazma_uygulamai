🎤 Konuşmayı Yazıya Döndürme Uygulaması

Bu uygulama, mikrofondan alınan sesi anlık olarak yazıya dönüştürür ve istenirse metni sesli okuyabilir (TTS).
Ayrıca kaydetme, kopyalama, arama, otomatik kaydetme gibi birçok ek özellik içerir.

🚀 Özellikler

🎙 Gerçek zamanlı konuşma tanıma (Google Speech Recognition API ile)

💾 Kaydetme (Word .docx veya .txt formatında)

⏱ Otomatik kaydetme (tarih/saat etiketli dosya)

🧹 Metni temizleme

📋 Panoya kopyalama

🔍 Metin içinde arama (kelimeyi sarı ile vurgular)

⏱ Zamanlı dinleme modu (ör. 30 saniye boyunca dinle)

🔊 Sesli okuma (TTS) – kaydedilen metni tekrar seslendirme

⌨️ Klavye kısayolları (hızlı kullanım için)

🛠 Kullanılan Teknolojiler

Python 3.x

Tkinter → GUI arayüz

SpeechRecognition → Konuşmayı yazıya dönüştürme

Pyttsx3 → Metni sese dönüştürme (TTS)

python-docx → .docx dosyaları kaydetme

datetime → Dosya adlandırma için zaman damgası


# Gerekli kütüphaneleri yükle
pip install speechrecognition pyttsx3 python-docx


⚠️ Not: pyaudio kurulumu için sisteminize uygun derleme yapmanız gerekebilir:

Windows: pip install pipwin && pipwin install pyaudio

Linux/macOS: brew install portaudio veya apt-get install portaudio19-dev


python main_gui.py


Uygulama açıldığında mikrofon erişimine izin verin.

🎹 Klavye Kısayolları
Kısayol	İşlev
Ctrl + B	Dinlemeyi başlat
Ctrl + D	Dinlemeyi durdur
Ctrl + S	Dosya kaydet
Ctrl + A	Otomatik kaydet
Ctrl + T	Metni temizle
Ctrl + C	Panoya kopyala
Ctrl + F	Metin içinde ara
Ctrl + M	30 sn dinle
Ctrl + O	Sesli oku (TTS)
📂 Dosya Kaydetme

.docx → Word belgesi olarak kaydeder

.txt → Düz metin olarak kaydeder
