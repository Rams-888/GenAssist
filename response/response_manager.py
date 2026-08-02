import random


class ResponseManager:

    def success(self):

        responses = [

            "Done.",

            "Completed.",

            "Finished.",

            "Sure.",

            "Okay.",

            "Done for you."

        ]

        return random.choice(responses)

    def failure(self):

        responses = [

            "Sorry, I couldn't do that.",

            "I don't know how to do that yet.",

            "Please try again.",

            "I couldn't understand."

        ]

        return random.choice(responses)

    def activated(self):

        responses = [

            "Yes?",

            "I'm listening.",

            "How can I help?",

            "Go ahead."

        ]

        return random.choice(responses)

    def standby(self):

        responses = [

            "Going back to standby.",

            "Waiting for you.",

            "Standing by."

        ]

        return random.choice(responses)