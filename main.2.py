import speech_recognition as sr
import pyttsx3
import time
import webbrowser
import musiclibrary
import requests
import wikipedia
import datetime
import pyjokes
recognizer=sr.Recognizer()
engine=pyttsx3.init()
newsapi =" pub_0809ad6a12c34f5e92c4eb9f78f44077"
#---------------voice function---------------
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    print("Alexa:", text)
    engine.say(text)
    engine.runAndWait()
    engine.stop()


#--------------command processor------------
def processCommand(c):
    if "open google" in c.lower():
        speak('Opening google')
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        speak('opening facebook')
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        speak('opening youtube')
        webbrowser.open("https://youtube.com")
    elif "open spotify" in c.lower():
        speak('opening spotify')
        webbrowser.open("https://spotify.com")
    elif "open linkedin" in c.lower():
        speak('opening linkedin')
        webbrowser.open("https://linkedin.com")
    elif "open instagram" in c.lower():
        speak('opening instagram')
        webbrowser.open("https://instagram.com")
    elif'joke' in c.lower():
        joke=pyjokes.get_joke()
        print(joke)
        speak(joke)
    elif"time" in c.lower():
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"curent time is{current_time}")
        print(f"curent time is{current_time}")
    elif "date" in c:
        current_date = datetime.datetime.now().strftime("%A, %d %B %Y")
        speak(f"Today's date is {current_date}")
        print(f"Today's date is {current_date}")

    
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        speak(f"playing {song}")
        webbrowser.open(link)
    elif "who is" in command or "what is" in command or "tell me about" in command:
        try:
            topic=(
                command.replace("who is"," ")
                .replace("what is"," ")
                .replace("tell me about"," ")
                .strip()
            )
            speak(f"searching about {topic}") 
            info=wikipedia.summary(topic, sentences=2)
            print(info)
            speak(info)
        except Exception as e:
            print(f"couldn't find about {topic}")
          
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

hour = datetime.datetime.now().hour
if hour < 12:
    speak("Good morning! initializing alexa")
elif hour < 18:
    speak("Good afternoon! initializing alexa")
else:
    speak("Good evening! initializing alexa")


#----------------main program-------------------
if __name__=="__main__":
    r = sr.Recognizer()
    # time.sleep(1)
    # engine=pyttsx3.init(driverName='sapi5')
    # voices = engine.getProperty('voices')
    # engine.setProperty('voice', voices[1].id)
    # engine.setProperty('rate',150)
    # engine.say('initializing alexa....')
    # engine.runAndWait()
    # engine.stop()
   
    # speak("initializing alexa....")
   #  print("recognizing....")
    while True:
      # litsen for the wake word "alexa"
     #obtain audioi from microphone
    

     try:
        with sr.Microphone() as source:
            print("🎧 Listening for wake word 'alexa'...")
            r.adjust_for_ambient_noise(source,duration=0.5)
            audio = r.listen(source,timeout=5,phrase_time_limit=3)

        word= r.recognize_google(audio)
        print('you said', word)

        if word.lower() == 'alexa':
           time.sleep(1.5)
           engine=pyttsx3.init(driverName='sapi5')
           voices = engine.getProperty('voices')
           engine.setProperty('voice', voices[1].id)
           engine.say("yess boss")
           engine.runAndWait()
           engine.stop()
           print("🧠 alexa Activated")
           #litsen for the command
           with sr.Microphone() as source:
             speak("🎙️ at your service...")
             audio = r.listen(source)
             command = r.recognize_google(audio)
             print("✅ Command:", command)
             processCommand(command)



     except Exception as e:
       print("error; {0}".format(e))


        