import openai
import os

# === SETUP (read from environment variables, safer for sharing) ===
openai.api_type = "azure"
openai.api_base = os.environ.get("AZURE_API_BASE", "https://YOUR-RESOURCE-NAME.openai.azure.com/")
openai.api_version = os.environ.get("AZURE_API_VERSION", "2023-03-15-preview")
openai.api_key = os.environ.get("AZURE_OPENAI_KEY", "YOUR_KEY")

engine = os.environ.get("AZURE_ENGINE", "gpt-35-turbo")

prompt = input("Enter your prompt for Sophia (default: Hello from Azure Sophia!):\n") or "Hello from Azure Sophia!"

try:
    response = openai.ChatCompletion.create(
        engine=engine,  # Replace with your deployed engine/model name if needed
        messages=[{"role": "user", "content": prompt}]
    )
    print("Azure reply:", response.choices[0].message['content'])
except Exception as e:
    print("Error querying Azure OpenAI:", e)
    print("Check your endpoint, API key, model deployment, and internet connection.")