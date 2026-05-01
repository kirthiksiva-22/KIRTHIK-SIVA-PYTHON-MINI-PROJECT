import speech_recognition as sr
import datetime
import webbrowser
import os
import wikipedia
import random

#  Voice (gTTS)
from gtts import gTTS
from playsound import playsound

#  Speak function
def speak(text):
    print("Jarvis:", text)
    tts = gTTS(text=text, lang='en')
    filename = "jarvis_voice.mp3"
    tts.save(filename)
    playsound(filename)
    os.remove(filename)

#  Listen function
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except:
        return ""

#  AI-like response
def get_ai_response(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        return result
    except:
        responses = [
            "I couldn't find exact information. Let me search it for you.",
            "Searching Google for better results.",
            "I am still learning. Opening search results."
        ]
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return random.choice(responses)

#  Main logic
def run_jarvis():
    while True:
        command = listen()

        if "time" in command:
            time_now = datetime.datetime.now().strftime("%H:%M")
            speak(f"The time is {time_now}")

        elif "date" in command:
            date = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today is {date}")

        elif "open youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "search" in command:
            query = command.replace("search", "")
            speak(f"Searching for {query}")
            webbrowser.open(f"https://www.google.com/search?q={query}")

        elif "open notepad" in command:
            speak("Opening Notepad")
            os.system("notepad")

        elif "open calculator" in command:
            speak("Opening Calculator")
            os.system("calc")

        elif "exit" in command or "stop" in command or "shutdown" in command:
         speak("Shutting down. Goodbye!")
         exit()
         
        elif command != "":
            speak("Processing your request")
            response = get_ai_response(command)
            speak(response)

#  Wake word system
speak("Say Jarvis to start")

while True:
    wake = listen()
    if "jarvis" in wake:
        speak("Yes, how can I help you?")
        run_jarvis()
