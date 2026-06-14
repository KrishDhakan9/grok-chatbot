from groq import Groq


class ChatBot:
    def __init__(self, api_key):
        self.client = Groq(api_key=api_key)
        self.messages = []

    def get_response(self, user_input):
        self.messages.append(
            {"role": "user", "content": user_input}
        )

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=self.messages
        )

        answer = response.choices[0].message.content

        self.messages.append(
            {"role": "assistant", "content": answer}
        )

        return answer