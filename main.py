import os
import argparse
import json

from dotenv import load_dotenv
from openai import OpenAI

from prompts import system_prompt
from call_function import available_functions, call_function

def main() -> None:
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key is None:
        raise RuntimeError("api key not found lad")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt}
    ]

    for x in range(20):
        print(f"Current iteration of the loop - {x}")
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
            #temperature=0 # uncomment if LLM responses are not consistent
        )
        message = response.choices[0].message # stores the LLM message inside a variable
        messages.append(message)

        if response.usage is None:
            raise RuntimeError("Failed API Request lad")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}\n")
        
        if not message.tool_calls: # loop ends here since the model doesn't request any more tool calls
            print("Response:")
            print(message.content)
            return
        
        for tool_call in message.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            result_message = call_function(tool_call, function_args)
            messages.append(result_message)
            if not result_message["content"]:
                raise Exception("Content is empty")
            if args.verbose:
                print(f"-> {result_message['content']}")
        
        if x == 20:
            print("Maximum number of iterations have been reached, the credits are too expensive")
            sys.exit(1)


if __name__ == "__main__":
    main()