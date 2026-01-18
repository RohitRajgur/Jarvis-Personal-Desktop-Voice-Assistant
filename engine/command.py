import speech_recognition as sr
import pyttsx3
import time
import sys
import webbrowser
import urllib.parse
import eel



def speak(text):
    engine = pyttsx3.init('sapi5')
    # print(f"🗣️ Jarvis says: {text}")
    voices=engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate',150)
    eel.DisplayMessage(text)
    engine.say(text)
    engine.runAndWait()

@eel.expose
def takecommand():
# def takecommand(timeout=5, phrase_time_limit=5):

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        eel.DisplayMessage("Listening...")
        r.pause_threshold= 1
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source, 10, 6)

    try:
        print('recognizing')
        eel.DisplayMessage("Recognizing...")
        query = r.recognize_google(audio,language='en-in')
        print(f'User Said:{query}')
        eel.DisplayMessage(query)
        time.sleep(2)
    except Exception as e:
        return " "
    return query.lower()

@eel.expose
def allCommands():
    try:
        query=takecommand()
        if"open" in query:
            from engine.features import openCommand
            openCommand(query)
        elif"on youtube" in query or "youtube" in query or "yt" in query:
            from engine.features import PlayYoutube
            PlayYoutube(query)
        else:
            print("not run")
    except:
        print("Error")
        
    eel.ShowHood()


# continuosly listen for jarvis word
# @eel.expose
# def allCommands():
#     while True:
#         try:
#             query = takecommand()
#             if not query.strip():
#                 continue

#             # Check for hotword first
#             if "jarvis" in query:  # replace with your hotword
#                 print("Hotword detected! Jarvis is now awake.")
#                 eel.DisplayMessage("Hotword detected! Jarvis is now awake.")

#                 # Now listen for the actual command
#                 command = takecommand()
#                 if not command.strip():
#                     continue

#                 if "open" in command:
#                     from engine.features import openCommand
#                     openCommand(command)
#                 elif "on youtube" in command or "youtube" in command or "yt" in command:
#                     from engine.features import PlayYoutube
#                     PlayYoutube(command)
#                 else:
#                     print("Command not recognized:", command)

#         except Exception as e:
#             print("Error:", e)

#         eel.ShowHood()
