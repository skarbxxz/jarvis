import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import time
import smtplib

# engine = pyttsx3.init('sapi5') #to take inbuilt voice
# voices = engine.getProperty('voices')
# # print(voices[1].id)
# engine.setProperty('voice', voices[0].id)


def speak(audio):
    engine = pyttsx3.init('sapi5') #to take inbuilt voice
    voices = engine.getProperty('voices')
    # print(voices[1].id)
    engine.setProperty('voice', voices[0].id)
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("good morning, I am jarvis Sir. Please tell me how may I help you")

    elif hour>=12 and hour<18:
        speak("good afternoon, I am jarvis Sir. Please tell me how may I help you")

    else:
        speak("good evening, I am jarvis Sir. Please tell me how may I help you")
    

def takeCommand():
    #it takes microphone input from the user and returns string output
    r = sr.Recognizer()
    with sr.Microphone() as source:  #using sr.microphone(physical microphone on the computer) as source
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"user said: {query} \n")
    
    except Exception as e:
        # print(e)
        print("say that again please...")
        return "None"
    return query



def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('youremail@gmail.com', 'your-password')
    server.sendmail('youremail@gmail.com', to, content)
    server.close()



if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()
        print("DEBUG query:", repr(query))

        # print(query)

    # login for executing tasks based on query
        if 'wikipedia' in query:
            speak("searching wikipedia...")
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to wikipedia")
            speak(results)
        
        elif 'open youtube' in query:
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            webbrowser.open("google.com")

        elif 'open stackoverflow' in query:
            webbrowser.open("stackoverflow.com")

        elif 'play music' in query:
            # music_dir = 'path with double backslash'
            songs = os.listdir(music_dir)
            print(songs)
            os.startfile(os.path.join(music_dir,songs[0]))

        elif 'the time' in query:
            time.sleep(0.2)
            print("Time condition matched!") 
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print("DEBUG Time:", strTime)
            speak(f"Sir, the time is {strTime}")
            time.sleep(0.5)

        elif 'open code' in query:
            codePath = "C:\\Users\\LENOVO\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'email to Arbaaz' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "yourEmail@gmail.com"
                sendEmail(to, content)
                speak("Email has been sent")
            except Exception as e:
                print(e)
                speak("Sorry Sir, I am not able to send this email")
        elif 'stop' or 'quit' in query:
            break
