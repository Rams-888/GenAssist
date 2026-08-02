import time

from conversation.conversation_manager import ConversationManager

manager = ConversationManager(timeout=5)

manager.start()

while True:

    if manager.is_active():

        print("Conversation Active")

    else:

        print("Waiting...")

        break

    time.sleep(1)