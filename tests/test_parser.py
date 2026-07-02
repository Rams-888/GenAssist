from ai.parser import parse_command

while True:

    command = input("\nCommand : ")

    result = parse_command(command)

    print(result)