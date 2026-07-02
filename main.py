from config import WELCOME_MESSAGE, EXIT_MESSAGE

from voice.speech import speak, listen
from ai.parser import parse_command
from automation.dispatcher import dispatch
from memory.memory import update, get


def main():

    speak(WELCOME_MESSAGE)

    while True:

        command = listen()

        if command == "":
            continue

        print("\nUser:", command)

        try:

            data = parse_command(command)

            print("\nAI Output:")
            print(data)

            update(data)

            print("\nMemory:")
            print(get())

            intent = data.get("intent", "").upper()

            if intent == "EXIT":

                speak(EXIT_MESSAGE)

                break

            success = dispatch(data)

            if success:
                speak("Done.")
            else:
                speak("Sorry, I don't know how to do that yet.")

        except Exception as e:

            print("Error:", e)

            speak("Something went wrong.")


if __name__ == "__main__":
    main()