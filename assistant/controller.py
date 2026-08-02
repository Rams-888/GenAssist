from unittest import result

from click import command

from constants import WELCOME_MESSAGE, EXIT_MESSAGE

from voice.speech import speak, listen
from ai.parser import parse_command
from brain.brain import Brain
from memory.memory import update, get

from modes.mode_manager import ModeManager, AssistantMode
from activation.activation_engine import ActivationEngine
from activation.command_processor import CommandProcessor
from conversation.conversation_manager import ConversationManager
from response.response_manager import ResponseManager
from config.settings_manager import SettingsManager


class AssistantController:

    def __init__(self):

        # ----------------------------
        # Settings
        # ----------------------------

        self.settings = SettingsManager()

        # ----------------------------
        # Managers
        # ----------------------------

        self.mode_manager = ModeManager()

        self.activation_engine = ActivationEngine()

        self.command_processor = CommandProcessor()
        
        self.conversation = ConversationManager(
            timeout=self.settings.get("conversation_timeout")
        )

        self.response = ResponseManager()
        self.brain = Brain()
    # ----------------------------------------------------
    # Process Command
    # ----------------------------------------------------

    def process_command(self, command):

        data = parse_command(command)

        print("\n==============================")
        print("AI OUTPUT")
        print("==============================")
        print(data)

        update(data)

        print("\n==============================")
        print("MEMORY")
        print("==============================")
        print(get())

        intent = data.get("intent", "").upper()

        # Exit

        if intent == "EXIT":

            speak(EXIT_MESSAGE)

            return False

        # Execute

        results = self.brain.think(data)
 
        print(results)

        success = all(result["success"] for result in results)

        if success:

            speak(self.response.success())

            self.conversation.refresh()

        else:

            speak(self.response.failure())

        return True

    # ----------------------------------------------------
    # Main Loop
    # ----------------------------------------------------

    def run(self):

        speak(WELCOME_MESSAGE)

        while True:

            # ----------------------------
            # Conversation Timeout
            # ----------------------------

            if self.conversation.active and not self.conversation.is_active():

                speak(self.response.standby())

            # ----------------------------
            # Listen
            # ----------------------------

            command = listen()

            if command == "":
                continue

            print(f"\nUser : {command}")

            # ---------------------------------
            # Global Exit Commands
            # ---------------------------------

            if command.lower().strip() in [
               "exit",
               "quit",
               "stop",
               "close"
            ]:

             speak(EXIT_MESSAGE)

             break
            # ----------------------------
            # WAKE MODE
            # ----------------------------

            if self.mode_manager.get_mode() == AssistantMode.WAKE:

                if self.conversation.is_active():

                    self.conversation.refresh()

                else:

                    if not self.activation_engine.is_activated(command):

                        print("Waiting for activation...")

                        continue

                    command = self.command_processor.extract_command(command)

                    self.conversation.start()

                    print("DEBUG 1 - Before activated response")

                    speak(self.response.activated())

                    print("DEBUG 2 - After activated response")

                    if command == "":
                     continue

                    print("DEBUG 3 - Before process_command")

            # ----------------------------
            # CONVERSATION MODE
            # ----------------------------

            elif self.mode_manager.get_mode() == AssistantMode.CONVERSATION:

                self.conversation.refresh()

            # ----------------------------
            # ASSISTANT MODE
            # ----------------------------

            elif self.mode_manager.get_mode() == AssistantMode.ASSISTANT:

                pass

            # ----------------------------
            # Execute
            # ----------------------------

            try:

                running = self.process_command(command)

                if not running:

                    break

            except Exception as e:

                print(f"\n[ERROR] {e}")

                speak(self.response.failure())