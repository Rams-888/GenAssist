from brain.brain import Brain


brain = Brain()

result = brain.think(
    {
        "intent": "OPEN_APPLICATION",
        "parameters": {
            "app": "notepad.exe"
        }
    }
)

print(result)