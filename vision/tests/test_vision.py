from vision.vision_manager import VisionManager

vision = VisionManager()

while True:

    question = input("\nAsk Vision : ")

    if question.lower() == "exit":
        break

    answer = vision.ask(question)

    print("\nVision Answer\n")

    print(answer)