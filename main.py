import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from tools import available_functions

# Local Imports
from prompts import system_prompt
from tools import available_functions  # Change this to import the grouped tools list

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise RuntimeError("GEMINI_API_KEY environment variable not found.")

client = genai.Client(api_key=api_key)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]

    # Fixed: Indentation, comma, and using the 'tools' variable
    response = client.models.generate_content(
        model="gemini-flash-latest", # Or your working model string
        contents=messages,
        config=types.GenerateContentConfig(
            tools=available_functions,
            system_instruction=system_prompt # Added missing comma here
            
        )
    )
    # 2. Check for and handle function calls
    if response.function_calls:
        for function_call in response.function_calls:
            # The .args property is a dictionary of the arguments the AI wants to use
            print(f"Calling function: {function_call.name}({function_call.args})")

    elif response.text:
        print(response.text)

    # Handle the verbose flag
    if args.verbose:
        print(f"User prompt: {args.prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()


