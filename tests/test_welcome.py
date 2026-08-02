from ui.welcome import show_welcome
from assistant.greeting import get_greeting

result = show_welcome(
    assistant_name="Karen",
    user_name="Rams",
    greeting=get_greeting()
)

print(result)