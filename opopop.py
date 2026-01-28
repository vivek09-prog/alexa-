import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import musiclibrary
import wikipedia

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "a3b03ee2fa24473486d8ebb82f7b3791"

def speak(text):
    print("🎙️ Alexa:", text)
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    c = c.lower()
    if "open google" in c:
        webbrowser.open("https://google.com")
    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
    elif "open spotify" in c:
        webbrowser.open("https://spotify.com")
    elif"open wikipedia" in c:
        webbrowser.open("https://wikipedia.com")
        
    elif 'who is' in command or 'what is' in command:
        try:
            person = command.replace('who is', '').replace('what is', '').strip()
            info = wikipedia.summary(person, sentences=2)
            print(info)
            speak(info)
        except Exception as e:
            speak("Sorry, I couldn’t find information about that.")

    elif c.startswith("play"):
        song = c.split(" ")[1]
        link = musiclibrary.music.get(song)
        if link:
            webbrowser.open(link)
        else:
            speak("Sorry, that song is not in your library.")
    elif "news" in c:
        url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"
        r = requests.get(url)
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            for article in articles[:5]:
                speak(article['title'])
        else:
            speak("Unable to fetch news.")
    else:
        speak("I didn’t understand that command.")


if __name__ == "__main__":
    speak("Initializing Alexa...")
    while True:
        try:
            with sr.Microphone() as source:
                # helps Alexa ignore small background noise
                recognizer.adjust_for_ambient_noise(source, duration=0.5)

                print("🎧 Listening for wake word 'Alexa'...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            word = recognizer.recognize_google(audio)
            print("✅ You said:", word)

            # fix: use lowercase both sides
            if "alexa" in word.lower():
                speak("Yes")  # Alexa responds here
                print("🧠 Wake word detected. Listening for your command...")

                # Now listen for your actual command
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    print("🎙️ Listening for your command...")
                    audio = recognizer.listen(source, timeout=6, phrase_time_limit=6)

                command = recognizer.recognize_google(audio)
                print("🗣️ Command:", command)
                processCommand(command)

        except sr.WaitTimeoutError:
            # no sound detected — keep listening
            continue
        except sr.UnknownValueError:
            # speech not understood
            continue
        except Exception as e:
            print("⚠️ Error:", e)

