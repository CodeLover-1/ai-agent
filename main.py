import argparse
import os
import json
import sys
from call_function import available_functions, call_function
from prompts import system_prompt
from dotenv import load_dotenv
from openai import OpenAI


def main():
    load_dotenv()

    api_key = os.environ.get("OPENROUTER_API_KEY")

    parser = argparse.ArgumentParser(description="AI Agent")
    parser.add_argument(
        "user_prompt",
        type=str,
        help="The prompt to send to the AI"
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose output"
    )

    args = parser.parse_args()

    if api_key is None:
        raise RuntimeError(
            "OPENROUTER_API_KEY environment variable is not set."
        )

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    
    for _ in range(20):
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
            temperature=0,
        )

        message = response.choices[0].message

        # Add the assistant's response to conversation history
        messages.append(message)

        # If there are no tool calls, the agent is finished
        if not message.tool_calls:
            print(f"Final response:\n{message.content}")
            break

        # Execute each requested function
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)

            if not result_message["content"]:
                raise Exception("Tool call returned an empty result")

            # Add the function result to conversation history
            messages.append(result_message)

            if args.verbose:
                print(f"-> {result_message['content']}")

    else:
        print("Error: Maximum iterations reached without a final response.")
        sys.exit(1)


if __name__ == "__main__":
    main()
