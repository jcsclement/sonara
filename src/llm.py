import os
from openai import OpenAI
from anthropic import Anthropic


class LLM:

    def __init__(self, provider="openai"):

        self.provider = provider.lower()

        if self.provider == "openai":
            self.client = OpenAI(
                api_key=os.environ["OPENAI_API_KEY"]
            )

        elif self.provider == "anthropic":
            self.client = Anthropic(
                api_key=os.environ["ANTHROPIC_API_KEY"]
            )

        else:
            raise ValueError(
                f"Unsupported LLM provider: {provider}"
            )

    def generate(self, prompt):

        if self.provider == "openai":

            response = self.client.responses.create(
                model="gpt-5-mini",
                input=prompt
            )

            return response.output_text

        elif self.provider == "anthropic":

            response = self.client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            return response.content[0].text