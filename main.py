import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
from config import MAX_ITERS

def main():
    load_dotenv()
    # Parse user input
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User_propmpt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    model = "gemini-2.5-flash"
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    api_key = os.environ.get("GEMINI_API_KEY")
    

    if not api_key:
        raise RuntimeError("API Key not found")
    
    client = genai.Client(api_key=api_key)
    
    for call in range(MAX_ITERS):

        resp = client.models.generate_content(
        model=model, 
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
                ),
        )

        if not resp.usage_metadata:
            raise RuntimeError("Gemini API response appears to be malformed")
        
        prompt_tokens = resp.usage_metadata.prompt_token_count
        resp_tokens = resp.usage_metadata.candidates_token_count
       
        if resp.candidates:
            for candidate in resp.candidates:
                if candidate.content:
                    messages.append(candidate.content)

        if args.verbose:    
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {resp_tokens}")
        #============================================================
        if resp.function_calls:
            function_results = []
            for function_call in resp.function_calls:
                function_call_result = call_function(function_call, args.verbose)
                
                if not function_call_result.parts:
                    raise RuntimeError("Function response has no parts")
                if not function_call_result.parts[0].function_response:
                    raise RuntimeError("Function response is empty")
                response = function_call_result.parts[0].function_response.response
                if not response:
                    raise RuntimeError("Function response is empty") 
                
                if args.verbose:
                    print(f"-> {response}")

                function_results.append(function_call_result.parts[0]) 

            messages.append(types.Content(role="user", parts=function_results))
            continue
        else: 
            print(resp.text)
            return
        #=============================================================
    else:
        print("Error: The model failed to produce a final response")
        exit(1)


if __name__ == "__main__":
    main()
