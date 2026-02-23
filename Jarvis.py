import speech_recognition as srE
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import os
import sys

def talk(text):
    """Refined talk function to prevent the engine from hanging"""
    print(f"Jarvis: {text}")
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id) 
    engine.setProperty('rate', 180)
    
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        listener.adjust_for_ambient_noise(source, duration=1)
        listener.pause_threshold = 1
        try:
            voice = listener.listen(source, timeout=5, phrase_time_limit=8)
            print("Recognizing...")
            command = listener.recognize_google(voice, language='en-in')
            print(f"User said: {command}")
            return command.lower()
        except Exception as e:
            talk("I am waiting for your command, Sir.")
            return "none"

def run_jarvis():
    command = take_command()
    
    if command == "none":
        return

    if 'play' in command:
        song = command.replace('play', '')
        talk(f"Playing {song}")
        pywhatkit.playonyt(song)
        
    elif 'time' in command:
        current_time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"The time is {current_time}")
        
    elif 'who is' in command or 'what is' in command:
        query = command.replace('who is', '').replace('what is', '')
        talk(f"Searching for {query}")
        try:
            info = wikipedia.summary(query, sentences=1)
            talk(info)
        except:
            talk("I couldn't find a specific page for that.")

    elif 'open notepad' in command:
        talk("Opening Notepad.")
        os.system('notepad.exe')

    elif 'how are you' in command:
        talk("I am functioning perfectly. Thank you for asking.")

    elif 'exit' in command or 'stop' in command:
        talk("Goodbye Sir. Powering down.")
        sys.exit()

    else:
        talk(f"I heard you say {command}, but I don't know how to do that yet.")

if __name__ == "__main__":
    talk("System initialized. I am online.")
    while True:
        run_jarvis()