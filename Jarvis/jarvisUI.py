import pyttsx3
import speech_recognition as sr
import webbrowser
import pyautogui
import time

# Speak function
def speak(text):
    """
    Convert text to speech and speak it aloud.

    Args:
        text (str): The text to be spoken by the assistant.

    Uses:
        - pyttsx3 (offline TTS engine) for speech synthesis.
    """
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()


def takeCommand():
    """
    Listen to the user's voice command and convert it to text.

    Returns:
        str: The recognized voice command in lowercase.
             Returns "None" if recognition fails.

    Uses:
        - speech_recognition for capturing and converting speech.
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
    except Exception as e:
        print("Say that again please...")
        return "None"
    return query.lower()


if __name__ == "__main__":
    """
    Main program loop for Jarvis voice assistant.
    
    Features:
        - Opens Google and YouTube with voice commands.
        - Performs Google searches with spoken queries.
        - Listens continuously until the user says 'stop' or 'quit'.
    """
    speak("Hello, I am Jarvis with UI automation. How may I help you?")
    while True:
        query = takeCommand()

        if 'open google' in query:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")
            time.sleep(3)  # Wait for page to load

        elif 'search' in query:
            speak("What should I search?")
            search_query = takeCommand()
            if search_query != "None":
                speak(f"Searching for {search_query}")
                webbrowser.open("https://www.google.com")
                time.sleep(3)
                pyautogui.typewrite(search_query)
                pyautogui.press('enter')

        elif 'open youtube' in query:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif 'stop' in query or 'quit' in query:
            speak("Goodbye, sir!")
            break
