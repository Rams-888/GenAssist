import ollama


class ImageAnalyzer:

    def analyze(self, image_path, question):

        response = ollama.chat(

            model="llava",

            messages=[

                {
                    "role": "user",
                    "content": question,
                    "images": [image_path]
                }

            ]

        )

        return response["message"]["content"]