import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from functions.sp import system_prompt
from google.genai import types
from functions.call_function import call_function, available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("API key not found")
client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`
messages = [types.Content(role="user",parts=[types.Part(text=args.user_prompt)])]


for _ in range(20):
    response = client.models.generate_content(
      model="gemini-2.5-flash",
      contents=messages,#args.user_prompt#"Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
      config=types.GenerateContentConfig(
        tools = [available_functions],
        system_instruction=system_prompt,
        temperature = 0
      )
    )
    if response.candidates:
        for c in response.candidates:
            messages.append(c.content)
    rum = response.usage_metadata
    function_results = []
    if rum is None:
        raise RuntimeError("Failed to fetch metadata")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {rum.prompt_token_count}")
        print(f"Response tokens: {rum.candidates_token_count}")
    if response.function_calls == None or len(response.function_calls) == 0:
        print(response.text)
        break
    for fc in response.function_calls:
        print(f"Calling function: {fc.name}({fc.args})")
        cf = call_function(fc)
        if not cf.parts:
            raise Exception("No parts returned from function call")
        fr = cf.parts[0].function_response
        if fr == None:
            raise Exception("Unknown error")
        fr_ = fr.response
        if fr_ == None:
            raise Exception("No response found")
        function_results.append(cf.parts[0])
        if args.verbose:
            print(f"-> {fr_}")
    print(function_results)
    messages.append(types.Content(role="user", parts=function_results))
    if _ >= 19:
        print("Reached max allowed iterations.")
        sys.exit(1)

def main():
    print("Hello from aiagent!")

if __name__ == "__main__":
    main()
