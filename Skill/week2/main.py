
import os
from dotenv import load_dotenv

from llm_client import GeminiProvider, OllamaProvider, LLMClient


# Load environment variables from .env
load_dotenv()


def main():

    print("===== Provider Agnostic LLM Client =====")
    print("1. Gemini")
    print("2. Ollama")

    choice = input("Choose your provider (1 or 2): ").strip()

    if choice == "1":
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            print("Error: GEMINI_API_KEY not found in .env file.")
            return

        provider = GeminiProvider(api_key)

    elif choice == "2":
        provider = OllamaProvider()

    else:
        print("Invalid choice. Please select 1 or 2.")
        return

    client = LLMClient(provider)

    prompt = input("\nEnter your prompt: ")

    try:
        response = client.generate(prompt)
        print("\n===== LLM Response =====")
        print(response)

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    main()

