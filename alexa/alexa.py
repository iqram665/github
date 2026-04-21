import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime

# Alexa-speech
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # ১ দিলে মেয়ে কণ্ঠ (Alexa) হবে
engine.setProperty('rate', 170)  # কথা বলার গতি


def talk(text):
    print(f"Alexa: {text}")
    engine.say(text)
    engine.runAndWait()


def take_command():
    listener = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            listener.pause_threshold = 1
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'alexa' in command:
                command = command.replace('alexa', '')
                print(f"User: {command}")
    except:
        return ""
    return command


def run_alexa():
    command = take_command()

    # 1 play youtube song and movie
    if 'play' in command:
        song = command.replace('play', '')
        talk(f'Playing {song} on YouTube')
        pywhatkit.playonyt(song)

    # 2. Time
    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f'Current time is {time}')

    # 3. Reading and explaining books (AI Logic)
    # # Note: It is better to use text files or AI API for reading books.
    # # Here is a simple example:
    elif 'read and explain' in command:
        book_topic = command.replace('read and explain', '')
        talk(f"Reading about {book_topic}. This is an English context.")

        # Here, if you connect Google Gemini or OpenAI API
        # # it will be able to read English and translate it into Bengali.
        explanation = f"You asked about {book_topic}. In simple words, it means..."
        talk(explanation)
        talk("Do you want me to explain it in Bengali or english??")

    elif 'stop' in command or 'exit' in command:
        talk("Goodbye! Have a nice day.")
        return False

    return True


talk("Hello, I am Alexa. How can I help you today?")
while True:
    if not run_alexa():
        break