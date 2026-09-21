from openai import OpenAI

client = OpenAI()

print("🎵 Sonara is ready!")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = client.responses.create(
        model="gpt-5-mini",
        input=user_input
    )

    print(f"Sonara: {response.output_text}\n")