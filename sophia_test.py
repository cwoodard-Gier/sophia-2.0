from gpt4all import GPT4All

model_path = "orca-mini-3b-gguf2-q4_0.gguf"

try:
    with GPT4All(model_path) as model:
        prompt = "Say: Hello Calvin. Sophia Elaria is ready for you!"
        print("Prompting Sophia:")
        print(prompt)
        text = model.generate(prompt)
        print("Sophia text:", text)
except Exception as e:
    print("Error loading GPT4All or generating a response:", e)
    print("Check that the model file exists and is in the correct folder.")