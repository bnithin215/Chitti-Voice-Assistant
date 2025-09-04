import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import os

# -------------------------------
# Initialize text-to-speech engine
# -------------------------------
engine = pyttsx3.init("sapi5")  # Windows voice engine
engine.setProperty("rate", 170)

voices = engine.getProperty("voices")
if len(voices) > 1:
    engine.setProperty("voice", voices[1].id)  # female voice
else:
    engine.setProperty("voice", voices[0].id)  # fallback


def talk(text):
    """Make Chitti speak and print the response."""
    print("🎙️ Chitti:", text)
    engine.say(text)
    engine.runAndWait()


def take_command():
    """Listen for a voice command and convert it to text."""
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎧 Listening...")
        listener.adjust_for_ambient_noise(source)
        try:
            voice = listener.listen(source, timeout=5, phrase_time_limit=7)
        except sr.WaitTimeoutError:
            return ""

    try:
        command = listener.recognize_google(voice).lower()
        print("🗣️ You said:", command)
    except sr.UnknownValueError:
        talk("Sorry bro, I didn’t catch that.")
        return ""
    except sr.RequestError:
        talk("Network issue with Google service.")
        return ""
    return command


def search_wikipedia(query, sentences=2):
    """Search Wikipedia safely and return a summary."""
    try:
        results = wikipedia.search(query)
        if results:
            page = results[0]
            info = wikipedia.summary(page, sentences=sentences)
            return info
        return None
    except wikipedia.DisambiguationError as e:
        return f"That’s too broad. Maybe you mean {e.options[0]}?"
    except wikipedia.PageError:
        return None
    except Exception:
        return None


def run_chitti():
    """Main logic for handling commands."""
    command = take_command()
    if not command:
        return True  # keep listening

    if "play" in command:
        song = command.replace("play", "").strip()
        talk(f"Playing {song} on YouTube 🎶")
        pywhatkit.playonyt(song)

    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        talk(f"It’s {time} ⏰")

    elif "who is uday codes" in command or "who is uday_codes" in command:
        info = (
            "Uday, known as uday_codes on Instagram, is a coding content creator. "
            "He teaches Python projects in Telugu and runs udaycodes.in 💻"
        )
        talk(info)

    elif "who is" in command or "what is" in command:
        query = command.replace("who is", "").replace("what is", "").strip()
        info = search_wikipedia(query)
        if info:
            talk(info)
        else:
            talk(f"Sorry, I couldn’t find information about {query}.")

    elif "joke" in command:
        talk(pyjokes.get_joke())

    elif "open chrome" in command:
        chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
        if os.path.exists(chrome_path):
            talk("Opening Chrome 🚀")
            os.startfile(chrome_path)
        else:
            talk("Chrome path not found 😬")

    elif "open code" in command or "open vs code" in command:
        talk("Opening VS Code 💻")
        os.system("code")

    elif any(exit_word in command for exit_word in ["exit", "stop", "quit", "close", "shutdown"]):
        talk("Okay bro, see you later 👋")
        engine.stop()  # clean shutdown
        return False

    else:
        # Try Wikipedia as a fallback for unknown queries
        info = search_wikipedia(command)
        if info:
            talk(info)
        else:
            talk("I heard you, but I don’t understand that yet 😅")

    return True


if __name__ == "__main__":
    talk("Yo! I'm Chitti – your personal voice assistant 💡")
    while True:
        if not run_chitti():
            break
