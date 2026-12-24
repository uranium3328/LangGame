#Пимпорт
import random
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import time

#Очень важное уточнение
recognizer = sr.Recognizer()
translator = Translator()

#Красивые менюшки
menu_lang = input( """
_________________
| LangGame v1   |
| Выберите язык:|
| en            |
| fr            |
|_______________|
$: """).strip().lower()

menu_level = input( """
__________________
| LangGame v1    |
| Простой(easy)  |
| Средний(medium)|
| Сложный(hard)  |
|________________|
$: """).strip().lower()

#КФГ
duration = 5  # секунды записи
sample_rate = 44100

#Словарь
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

#Радном пока не будет 5
words = words_by_level[menu_level] * 2
random.shuffle(words)

#Процесс
def process():
    #Предисловие
    
    errors=0
    score=0

    for word in words:

        #Процесс2
        print("Произнесите слово: " + word)
        recording = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="int16")
        sd.wait()  #ждём
        wav.write("output.wav", sample_rate, recording)
        print("Запись завершена, теперь распознаём...")

        #Загрузка
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        #Связь
        try:
            text = recognizer.recognize_google(audio, language=menu_lang)
            translated = translator.translate(word, dest=menu_lang).text.lower()
            print("Ты сказал:", text, "А надо", translated)
            if text.lower() == translated:
                score += 1
            else:
                errors += 1
        #Причина тряски
        except sr.UnknownValueError:             #Не понял
            print("Не понял. В общем нет не правильно..\n")
            errors += 1
        except sr.RequestError as e:             #НетNet
            print(f"Ошибка сервиса: {e}\n")

        #Гейм овер
        if errors == 3:
            print('Ну давай еще раз.')
            time.sleep(3)
            process()
            break
        elif score == 5:
            win = input('Молодец. Еще раз играть бушь?? y/n ')
            if win == "y":
                process()
                break
            elif win == "n":
                print('Всем спасибо, всем пока.')
                break

#Вызов
process()

#I love Python
#можно было использовать ansyncio не ставя legacy-cgi и старую версию googletrans
