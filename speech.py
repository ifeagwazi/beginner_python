import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import time


def speak(text):
    print(text)
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    del engine

speaker = input("Turn on speaker? (Y/N): ")
print("\033[1A\033[2K", end="")
speak("Hi, I'm Aubrey. What do you want me to do for you today?")

if speaker.upper() == "Y":
    def listen():
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...", end="", flush=True)
            audio = recognizer.listen(source)
            print("\r" + " " * 20 + "\r", end="")

        try:
            command = recognizer.recognize_google(audio).lower()
            if "what" or "when" or "who" or "how" or "which" in command:
                print(f"User: " + command.capitalize() + "?")
                return command
            else:
                print(f"User: " + command.capitalize() + ".")
                return command

        except sr.UnknownValueError:
            speak("Sorry, I did not understand")
            return ""
        except sr.RequestError as e:
            print("Speech service error:", e)
            return ""

    command = listen()

    if "time" in command:
        time.sleep(1)
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_now}")

    elif "open youtube" in command:
        time.sleep(1)
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open google" in command:
        time.sleep(1)
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

elif speaker.upper() == "N":
    n_speaker = input("How can I assist you today?: ")

    if "time" in n_speaker:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time_now}")

    elif "open youtube" in n_speaker:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open google" in n_speaker:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

