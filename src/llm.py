import os
import time

from openai import OpenAI
from anthropic import Anthropic


class LLM:

    def __init__(self, provider="openai"):

        self.provider = provider.lower()

        self.usage = {
            "provider": self.provider,
            "model": None,
            "calls": 0,
            "input_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
            "last_call": None,
        }

        if self.provider == "openai":

            self.client = OpenAI(
                api_key=os.environ["OPENAI_API_KEY"]
            )

            self.usage["model"] = "gpt-5-mini"

        elif self.provider == "anthropic":

            self.client = Anthropic(
                api_key=os.environ["ANTHROPIC_API_KEY"]
            )

            self.usage["model"] = "claude-sonnet-4-6"

        else:

            raise ValueError(
                f"Unsupported LLM provider: {provider}"
            )

    def generate(self, prompt):

        start_time = time.perf_counter()

        if self.provider == "openai":

            response = self.client.responses.create(
                model="gpt-5-mini",
                input=prompt
            )

            output_text = response.output_text

            input_tokens = response.usage.input_tokens
            output_tokens = response.usage.output_tokens
            total_tokens = response.usage.total_tokens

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

            output_text = response.content[0].text

            input_tokens = response.usage.input_tokens
            output_tokens = response.usage.output_tokens

            total_tokens = (
                input_tokens + output_tokens
            )

        else:

            raise ValueError(
                f"Unsupported LLM provider: {self.provider}"
            )

        elapsed_ms = (
            time.perf_counter() - start_time
        ) * 1000

        self.usage["calls"] += 1
        self.usage["input_tokens"] += input_tokens
        self.usage["output_tokens"] += output_tokens
        self.usage["total_tokens"] += total_tokens

        self.usage["last_call"] = {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": total_tokens,
            "latency_ms": round(elapsed_ms, 2),
        }

        return output_text

    def get_usage(self):

        return self.usage.copy()