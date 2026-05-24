import speech_recognition as sr
import pyttsx3
import webbrowser
import time

# Ovoz berish dvigatelini sozlash
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('rate', 150) # Gapirish tezligi

def gapirish(matn):
    print("Murod:", matn)
    engine.say(matn)
    engine.runAndWait()

def buyruqni_tingla():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        # Atrofdagi shovqinni hisobga olish
        r.adjust_for_ambient_noise(source, duration=1)
        print("Murod fonda eshitmoqda... (Buyruq bering)")
        try:
            # Ovozni eshitadi
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            # Ovozni matnga aylantiradi (O'zbek yoki rus tilida)
            buyruq = r.recognize_google(audio, language="uz-UZ").lower()
            print("Siz aytdingiz:", buyruq)
            return buyruq
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            return ""
        except Exception:
            return ""

# Asosiy cheksiz sikl - siz o'yinda bo'lsangiz ham ishlayveradi
gapirish("Murod ishga tushdi. Men fonda sizni eshityapman.")

while True:
    gap = buyruqni_tingla()
    
    if gap:
        # 1. YouTube buyrug'i
        if "yutub" in gap or "youtube" in gap:
            gapirish("Yutubni ochyapman")
            webbrowser.open("https://www.youtube.com")
            
        # 2. Google buyrug'i
        elif "gugl" in gap or "google" in gap:
            gapirish("Googleni ochyapman")
            webbrowser.open("https://www.google.com")
            
        # 3. Salomlashish
        elif "salom" in gap or "murod" in gap:
            gapirish("Eshitaman boshliq, buyruq bering.")
            
        # 4. Dasturni to'xtatish
        elif "o'ch" in gap or "to'xta" in gap:
            gapirish("Xo'p bo'ladi, men o'chyapman.")
            break
            
    # Kompyuter qizib ketmasligi uchun ozgina tanaffus
    time.sleep(1)