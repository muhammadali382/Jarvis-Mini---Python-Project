import ctypes
import requests
import speech_recognition as sr
import webbrowser
import pyttsx3
import os
from openai import OpenAI
# OpenAI Client
client = OpenAI(api_key="Ysk-proj-VLXGGMVxtxsGywUlc0OYFAEdrNhPHif9V66T-xfU9AuKeCCyn9DDg2Yrfp-Bpcmiix8H5l7VS0T3BlbkFJDjtp_SCsDkEDI08v5pX_OBxbzpYk80oe-pFSxf5Mr8IC5ooUejBVLWZmjHHxSL_8QPEKzdb4kA")

# Naat dictionary
naat = {
    "first": "https://www.youtube.com/watch?v=KliEFgPTqP0",
    "second": "https://www.youtube.com/watch?v=mcGwc17shho",
    "third": "https://www.youtube.com/watch?v=owne2QTSQGM",
    "fourth": "https://www.youtube.com/watch?v=6T_WwznS-pU",
    "fifth": "https://www.youtube.com/watch?v=CHct33IIJ0g"
}

# Suppress ALSA warnings (Linux)
ERROR_HANDLER_FUNC = ctypes.CFUNCTYPE(None, ctypes.c_char_p, ctypes.c_int,
                                       ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p)

def py_error_handler(filename, line, function, err, fmt):
    pass

c_error_handler = ERROR_HANDLER_FUNC(py_error_handler)
asound = ctypes.cdll.LoadLibrary("libasound.so.2")
asound.snd_lib_error_set_handler(c_error_handler)

# Initialize TTS
engine = pyttsx3.init()

# News API
newsapi = "6776da5ea05e4afe8e3940ecb71d1dd7"
#Speack Function
def speak(text):
    engine.say(text)
    engine.runAndWait()

#OpenAi Speack Function
def openAiSpeak(c: str) -> str:
    response = client.responses.create(
        model="gpt-5.4",
        input=c
    )
    return response.output_text

#Process inbuilt-commands
def process(c):
    if "open google" in c.lower():
        webbrowser.open_new_tab("https://google.com")

    elif "open youtube" in c.lower():
        webbrowser.open_new_tab("https://www.youtube.com/")

    elif "open stackoverflow" in c.lower():
        webbrowser.open_new_tab("https://stackoverflow.com/")

    elif "open linkedin" in c.lower():
        webbrowser.open_new_tab("https://www.linkedin.com/")

    elif c.lower().startswith("play"):
        play = c.lower().split(" ")[1]
        var = naat.get(play)
        if var:
            webbrowser.open_new_tab(var)
        else:
            speak("Not found")

    elif "news" in c.lower():
        r = requests.get(
            f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
        )
        if r.status_code == 200:
            data = r.json()
            articles = data.get("articles", [])
            for article in articles:
                speak(article["title"])

    else:
        print(openAiSpeak(c))

#Jarvis function
def run_jarvis():
    speak("Initializing Jarvis")

    r = sr.Recognizer()
    r.energy_threshold = 300
    r.pause_threshold = 1.8

    while True:
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=0.5)
                print("Listening...!")
                audio = r.listen(source, timeout=2, phrase_time_limit=3)

            word = r.recognize_google(audio)

            if word.lower() == "jarvis":
                speak("Ya")

                with sr.Microphone() as source:
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    print("Jarvis active...")
                    audio = r.listen(source)

                command = r.recognize_google(audio)
                process(command)

            print("You said:", word)

        except sr.WaitTimeoutError:
            print("No speech detected...")
        except sr.UnknownValueError:
            print("Could not understand audio")
        except sr.RequestError as e:
            print("API error:", e)

run_jarvis()