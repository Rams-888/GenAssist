from activation.command_processor import CommandProcessor

processor = CommandProcessor()

commands = [

    "Karen open Chrome",

    "Hey Karen search Google for Python",

    "Karen type Hello World",

    "Hey Karen open downloads"

]

for command in commands:

    print()

    print("Input :", command)

    print("Output:", processor.extract_command(command))