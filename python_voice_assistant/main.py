import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print(command)
        return command.lower()

    except:
        return ""

import datetime

def run():

    speak("Hello I am your voice assistant")

    while True:

        command = listen()

        if command == "":
            continue

        print("You said:", command)

        if "hello" in command:
            speak("Hello")

        elif "time" in command:
            current = datetime.datetime.now().strftime("%I:%M %p")
            speak("The time is " + current)

        elif "date" in command or "today" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            print(today)
            speak(today)
        elif "search" in command:
            query = command.replace("search", "")
            pywhatkit.search(query)
            speak("Searching")

        elif "exit" in command:
            speak("Goodbye")
            break

        else:
            speak("Please say again")