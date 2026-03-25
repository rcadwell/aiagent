import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions, call_function

# Local Imports
from prompts import system_prompt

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
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash", # Or your working model string
            contents=messages,
            config=types.GenerateContentConfig(
                tools=available_functions,
                system_instruction=system_prompt # Added missing comma here
            
            )
        )
        # Handle the verbose flag
        if args.verbose:
            print(f"User prompt: {args.prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        # Append the model's candidates to messages
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        

        # 2. Check for and handle function calls
        if response.function_calls:
            function_response = []
            for function_call in response.function_calls:
                result = call_function(function_call, args.verbose)
                if not result.parts:
                    raise RuntimeError(f"No parts in response for {function_call.name}")
                if not result.parts[0].function_response:
                    raise RuntimeError(f"No function response for {function_call.name}")
                if not result.parts[0].function_response.response:
                    raise RuntimeError(f"Empty response for {function_call.name}")
                if args.verbose:
                    print(f"-> {result.parts[0].function_response.response}")
                function_response.append(result.parts[0])
            # The .args property is a dictionary of the arguments the AI wants to use

            # Append function results to messages so the model sees them next iteration
            messages.append(types.Content(role="user", parts=function_response))
            

        else:
            print("Final response:")
            print(response.text)
            return
    
    print("Maximum iterations reached")
    sys.exit(1)



if __name__ == "__main__":
    main()


