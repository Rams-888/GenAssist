from activation.activation_engine import ActivationEngine

engine = ActivationEngine()

print(engine.is_activated("Karen open chrome"))

print(engine.is_activated("Open Chrome"))

print(engine.is_activated("Hey Karen search YouTube"))

print(engine.is_activated("Shutdown computer"))