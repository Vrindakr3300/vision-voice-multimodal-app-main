import google.generativeai as genai
from dotenv import dotenv_values

config = dotenv_values(".env")
genai.configure(api_key=config["GOOGLE_API_KEY"])

print("Available Gemini models:\n")

for model in genai.list_models():
    if "generateContent" in model.supported_generation_methods:
        print(model.name)
