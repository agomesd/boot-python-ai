import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("GEMINI_API_KEY not set")

client = genai.Client(api_key=api_key)
model = "gemini-2.5-flash"


def main():
    parser = argparse.ArgumentParser(description="AI-Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    gen_content = client.models.generate_content(model=model, contents=messages)
    if gen_content.usage_metadata == None:
        raise RuntimeError("Failed to generate content from promt")

    prompt_token_count = gen_content.usage_metadata.prompt_token_count
    candidates_token_count = gen_content.usage_metadata.candidates_token_count

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_token_count}")
        print(f"Response tokens: {candidates_token_count}")

    print("Response:")
    print(gen_content.text)


if __name__ == "__main__":
    main()
