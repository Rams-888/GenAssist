from wakeword.engine import WakeWordEngine

engine = WakeWordEngine()

print(engine.get_state())

engine.wait()