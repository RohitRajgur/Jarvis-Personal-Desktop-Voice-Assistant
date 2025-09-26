

import speech_recognition as sr
import pyttsx3
import time
import sys
import webbrowser
import urllib.parse

recognizer = sr.Recognizer()
engine = pyttsx3.init('sapi5')

def speak(text):
    print(f"🗣️ Jarvis says: {text}")
    engine.say(text)
    engine.runAndWait()

def listen(timeout=5, phrase_time_limit=5):
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
    return recognizer.recognize_google(audio)

def processCommand(c):
    if "open youtube" in c.lower():
        speak("What should I play on YouTube?")
        try:
            query = listen()
            search_url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
            webbrowser.open(search_url)
            speak(f"Playing {query} on YouTube.")
        except:
            speak("I couldn't understand what to play.")
    elif "open google" in c.lower():
        speak("What should I search or which website should I open?")
        try:
            query = listen()
            if "." in query:
                webbrowser.open(f"https://{query}")
                speak(f"Opening website {query}.")
            else:
                search_url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
                webbrowser.open(search_url)
                speak(f"Searching {query} on Google.")
        except:
            speak("I couldn't understand what to search.")
    elif "exit" in c.lower() or "quit" in c.lower():
        speak("Goodbye! Shutting down.")
        sys.exit()
    else:
        speak("Sorry, I don't know how to do that.")

if __name__ == "__main__":
    speak("Initializing Jarvis...")

    wake_fail_count = 0

    while True:
        try:
            with sr.Microphone() as source:
                print("🎤 Listening for wake word 'Jarvis'...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)

            word = recognizer.recognize_google(audio)
            print(f"Heard: {word}")

            if word.lower() == "jarvis":
                wake_fail_count = 5
                time.sleep(1)
                speak("Yes, how can I help you?")

                command_fail_count = 0
                while command_fail_count < 3:
                    try:
                        command = listen()
                        processCommand(command)
                        speak("Do you need anything else?")
                        break
                    except sr.UnknownValueError:
                        command_fail_count += 1
                        speak("I didn't catch that.")
                        if command_fail_count == 3:
                            speak("Shutting down. Goodbye!")
                            sys.exit()
            else:
                wake_fail_count += 1
                if wake_fail_count >= 5:
                    speak("No wake word detected. Shutting down.")
                    sys.exit()

        except sr.WaitTimeoutError:
            wake_fail_count += 1
            if wake_fail_count >= 5:
                speak("No wake word detected. Shutting down.")
                sys.exit()
            continue
        except Exception as e:
            print(f"Error: {e}")
