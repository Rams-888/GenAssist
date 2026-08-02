import pyttsx3
import speech_recognition as sr

from constants import (
    VOICE_RATE,
    VOICE_VOLUME,
    LISTEN_TIMEOUT,
    PHRASE_TIME_LIMIT,
    AMBIENT_NOISE_DURATION
)

recognizer = sr.Recognizer()

engine = pyttsx3.init()

engine.setProperty("rate", VOICE_RATE)
engine.setProperty("volume", VOICE_VOLUME)

voices = engine.getProperty("voices")

if len(voices) > 1:
    engine.setProperty("voice", voices[1].id)


def speak(text):

    print(f"\nAssistant: {text}")

    engine.say(text)
    engine.runAndWait()


def listen():

    with sr.Microphone() as source:

        print("\n🎤 Listening...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=AMBIENT_NOISE_DURATION
        )

        try:

            audio = recognizer.listen(
                source,
                timeout=LISTEN_TIMEOUT,
                phrase_time_limit=PHRASE_TIME_LIMIT
            )

        except sr.WaitTimeoutError:

            return ""

    try:

        command = recognizer.recognize_google(audio)

        command = command.lower().strip()

        print(f"You: {command}")

        return command

    except sr.UnknownValueError:

        return ""

    except sr.RequestError:

        speak("Speech Recognition service unavailable.")

        return ""

    except Exception as e:

        print(e)

        return ""