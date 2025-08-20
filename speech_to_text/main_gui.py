import tkinter as tk
from tkinter import scrolledtext, filedialog, messagebox, simpledialog
import threading
import speech_recognition as sr
from docx import Document
from datetime import datetime
import pyttsx3

# 🔹 Tanıyıcı
r = sr.Recognizer()
listening = False
all_text = []
stop_listening_bg = None  # background listener referansı

# 🔹 TTS Motoru
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)

# -------------------------------
# Fonksiyonlar
# -------------------------------
def save_text_file(filename):
    if filename.endswith(".txt"):
        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(all_text))
    elif filename.endswith(".docx"):
        doc = Document()
        for line in all_text:
            doc.add_paragraph(line)
        doc.save(filename)

def auto_save_file():
    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"Konusma_{now}.docx"
    save_text_file(filename)
    messagebox.showinfo("Kaydedildi", f"Otomatik kaydedildi: {filename}")

def callback(recognizer, audio):
    """Arka planda sürekli dinleme callback"""
    try:
        text = recognizer.recognize_google(audio, language="tr-TR")
        all_text.append(text)
        text_box.insert(tk.END, text + " ")   # satır satır değil, kelime kelime
        text_box.see(tk.END)
        counter_label.config(text=f"Cümle sayısı: {len(all_text)}")
    except sr.UnknownValueError:
        text_box.insert(tk.END, "[?] ")
    except sr.RequestError as e:
        text_box.insert(tk.END, f"[Google API Hatası: {e}] ")

def start_listening():
    global listening, stop_listening_bg
    if not listening:
        listening = True
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source)
        stop_listening_bg = r.listen_in_background(sr.Microphone(), callback)  # sürekli dinleme
        status_label.config(text="Durum: Dinleniyor")
        start_button.config(state=tk.DISABLED)
        stop_button.config(state=tk.NORMAL)

def stop_listening():
    global listening, stop_listening_bg
    if listening and stop_listening_bg:
        stop_listening_bg(wait_for_stop=False)  # background listener durdur
    listening = False
    status_label.config(text="Durum: Durduruldu")
    start_button.config(state=tk.NORMAL)
    stop_button.config(state=tk.DISABLED)

def save_file():
    filename = filedialog.asksaveasfilename(defaultextension=".docx",
                                            filetypes=[("Word files", "*.docx"),
                                                       ("Text files", "*.txt")])
    if filename:
        save_text_file(filename)
        messagebox.showinfo("Başarılı", f"Dosya kaydedildi: {filename}")

def clear_text():
    all_text.clear()
    text_box.delete("1.0", tk.END)
    counter_label.config(text="Cümle sayısı: 0")

def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append("\n".join(all_text))
    messagebox.showinfo("Kopyalandı", "Metin panoya kopyalandı!")

def search_text():
    query = simpledialog.askstring("Arama", "Aranacak kelimeyi girin:")
    if query:
        text_box.tag_remove("highlight", "1.0", tk.END)
        start_pos = "1.0"
        while True:
            start_pos = text_box.search(query, start_pos, stopindex=tk.END)
            if not start_pos:
                break
            end_pos = f"{start_pos}+{len(query)}c"
            text_box.tag_add("highlight", start_pos, end_pos)
            text_box.tag_config("highlight", background="yellow", foreground="black")
            start_pos = end_pos

def start_listening_with_timer(seconds=30):
    start_listening()
    root.after(seconds * 1000, stop_listening)

def read_text_aloud():
    if all_text:
        threading.Thread(target=lambda: engine.say("\n".join(all_text)) or engine.runAndWait(), daemon=True).start()
    else:
        messagebox.showwarning("Boş", "Henüz metin yok!")

# -------------------------------
# Tkinter GUI
# -------------------------------
root = tk.Tk()
root.title("Konuşmayı Yazıya Döndürme")
root.geometry("1100x750")
root.configure(bg="white")

# Metin kutusu
text_box = scrolledtext.ScrolledText(root, width=100, height=25, font=("Arial", 16))
text_box.pack(padx=20, pady=20)

status_label = tk.Label(root, text="Durum: Durduruldu", bg="white", fg="black", font=("Arial", 16, "bold"))
status_label.pack()
counter_label = tk.Label(root, text="Cümle sayısı: 0", bg="white", font=("Arial", 16))
counter_label.pack()

button_frame = tk.Frame(root, bg="white")
button_frame.pack(pady=20)

start_button = tk.Button(button_frame, text="🎙 Başlat (Ctrl+B)", command=start_listening, bg="black", fg="white", width=18, height=2, font=("Arial", 16))
start_button.pack(side=tk.LEFT, padx=10)

stop_button = tk.Button(button_frame, text="⏹ Durdur (Ctrl+D)", command=stop_listening, bg="black", fg="white", width=18, height=2, font=("Arial", 16), state=tk.DISABLED)
stop_button.pack(side=tk.LEFT, padx=10)

save_button = tk.Button(button_frame, text="💾 Kaydet (Ctrl+S)", command=save_file, bg="black", fg="white", width=18, height=2, font=("Arial", 16))
save_button.pack(side=tk.LEFT, padx=10)

auto_save_button = tk.Button(button_frame, text="⏱ Otomatik Kaydet (Ctrl+A)", command=auto_save_file, bg="black", fg="white", width=22, height=2, font=("Arial", 16))
auto_save_button.pack(side=tk.LEFT, padx=10)

clear_button = tk.Button(button_frame, text="🧹 Temizle (Ctrl+T)", command=clear_text, bg="black", fg="white", width=18, height=2, font=("Arial", 16))
clear_button.pack(side=tk.LEFT, padx=10)

copy_button = tk.Button(button_frame, text="📋 Kopyala (Ctrl+C)", command=copy_to_clipboard, bg="black", fg="white", width=18, height=2, font=("Arial", 16))
copy_button.pack(side=tk.LEFT, padx=10)

search_button = tk.Button(button_frame, text="🔍 Ara (Ctrl+F)", command=search_text, bg="black", fg="white", width=18, height=2, font=("Arial", 16))
search_button.pack(side=tk.LEFT, padx=10)

timer_button = tk.Button(button_frame, text="⏱ 30 sn Dinle (Ctrl+M)", command=lambda: start_listening_with_timer(30), bg="black", fg="white", width=22, height=2, font=("Arial", 16))
timer_button.pack(side=tk.LEFT, padx=10)

tts_button = tk.Button(button_frame, text="🔊 Sesli Oku (Ctrl+O)", command=read_text_aloud, bg="black", fg="white", width=18, height=2, font=("Arial", 16))
tts_button.pack(side=tk.LEFT, padx=10)

# -------------------------------
# Klavye Kısayolları
# -------------------------------
root.bind("<Control-b>", lambda e: start_listening())
root.bind("<Control-d>", lambda e: stop_listening())
root.bind("<Control-s>", lambda e: save_file())
root.bind("<Control-a>", lambda e: auto_save_file())
root.bind("<Control-t>", lambda e: clear_text())
root.bind("<Control-c>", lambda e: copy_to_clipboard())
root.bind("<Control-f>", lambda e: search_text())
root.bind("<Control-m>", lambda e: start_listening_with_timer(30))
root.bind("<Control-o>", lambda e: read_text_aloud())

root.mainloop()
