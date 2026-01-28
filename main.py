import speech_recognition as sr
import pyttsx3
import webbrowser
import wikipedia
import time
import threading
import musiclibrary

# ---------------- Voice Function ----------------
def speak(text):
    """Speak text without blocking mic."""
    def _speak():
        engine = pyttsx3.init()
        engine.setProperty('rate', 170)
        engine.setProperty('volume', 1.0)
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[0].id)  # female (change to 0 for male)
        engine.say(text)
        engine.runAndWait()
        engine.stop()

    time.sleep(0.4)  # allow mic to release
    threading.Thread(target=_speak).start()


# ---------------- Command Processor ----------------
def processCommand(command):
    command = command.lower()

    if 'open google' in command:
        webbrowser.open('https://google.com')
        speak("Opening Google")

    elif 'open youtube' in command:
        webbrowser.open('https://youtube.com')
        speak("Opening YouTube")

    elif 'open instagram' in command:
        webbrowser.open('https://instagram.com')
        speak("Opening Instagram")

    elif 'open spotify' in command:
        webbrowser.open('https://spotify.com')
        speak("Opening Spotify")
    elif command.startswith("play"):
        song = command.split(" ")[1]
        link = musiclibrary.music.get(song)
        if link:
            webbrowser.open(link)
        else:
            speak("Sorry, that song is not in your library.")

    elif 'who is' in command or 'what is' in command or 'tell me about' in command:
        try:
            topic = (
                command.replace('who is', '')
                .replace('what is', '')
                .replace('tell me about', '')
                .strip()
            )
            speak(f"Searching about {topic}")
            info = wikipedia.summary(topic, sentences=2)
            print(info)
            speak(info)
        except Exception:
            speak("Sorry, I could not find information about that.")

    else:
        speak("Sorry, I didn't understand that command.")


# ---------------- Main Program ----------------
if __name__ == "__main__":
    recognizer = sr.Recognizer()
    speak("Initializing Jarvis...")

    while True:
        try:
            with sr.Microphone() as source:
                print("🎧 Listening for wake word 'Jarvis'...")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)

            word = recognizer.recognize_google(audio)
            print("You said:", word)

            if word.lower() == "jarvis":
                speak("Yes")
                print("🧠 Jarvis Activated")

                with sr.Microphone() as source:
                    print("🎙️ Listening for your command...")
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)

                command = recognizer.recognize_google(audio)
                print("✅ Command:", command)
                processCommand(command)

        except sr.UnknownValueError:
            print("❌ Could not understand audio")

        except sr.RequestError:
            print("⚠️ Network error or API issue")

        except Exception as e:
            print(f"⚠️ Error: {e}")
