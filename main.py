import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("GEMINI_API_KEY environment variable not found. Please set it before running the application.")

client = genai.Client(api_key=api_key)

def main():
    # Parser
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt")
    # Add new optional verbose flag
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`
    # Prepare the messages
    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]
    # Call the API (This creates the 'response' variable)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages
    )

    # Handle the verbose flag first
    if args.verbose:
        print(f"User prompt: {args.prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    # This stays outside the if-block so it always prints
    print(response.text)

if __name__ == "__main__":
    main()


