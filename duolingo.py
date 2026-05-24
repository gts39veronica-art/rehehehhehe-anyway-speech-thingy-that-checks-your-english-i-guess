import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import time
import random
duration = 5  # секунды записи
sample_rate = 44100
max_errors=3
score=0
errors=0
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}
print("Welcoem to the game called Try to Translate the Word")
print("Choose level: easy, medium, hard")
level=input(">>>").strip().lower()
while level not in words_by_level:
    print("Level not found. Try typing it again.")
    level=input(">>>").strip().lower()
word_list=words_by_level[level]
random.shuffle(word_list)
print(f"\n Challenge level: {level.capitalize()}")
print("You will see a word in Russian. Your objective is to translate it to English.")
time.sleep(2)
recognizer = sr.Recognizer()
translator=Translator()
for word in word_list:
    print(f"\n word: {word}")
    print("Говори...")
    recording = sd.rec(
    int(duration * sample_rate), # длительность записи в сэмплах
    samplerate=sample_rate,      # частота дискретизации
    channels=1,                  # 1 — это моно
    dtype="int16")               # формат аудиоданных
    sd.wait()  # ждём завершения записи
    wav.write("output.wav", sample_rate, recording)
    print("Recording is complete. Translating...")
    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
        recor = recognizer.recognize_google(audio, language="en-US").lower()
        print("Ты сказал:", recor)
        translated = translator.translate(word, src='ru',dest='en')  # здесь 'en' — это английский
        print("🌍 Перевод на английский:", translated)
        if recor==translated:
            score+=1
            print("Correct! +1 point")
        else:
            errors+=1
            print("Incorrent! +1 error")
        if errors>=max_errors:
            print("Game over! You've reached the error limit.")
            break
    except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
        print("Не удалось распознать речь.")
        error+=1
        if errors>=max_errors:
            print("Game over! You've reached the error limit.")
            break
    except sr.RequestError as e:             # - если нет интернета или API недоступен
        print(f"Ошибка сервиса: {e}")
        break
print(f"Game over! Your score: {score}")