
import os
import json
from dotenv import load_dotenv
from groq import Groq

# Import Python order management tools
from order_tools import (
    get_order_details,
    cancel_order,
    request_refund
)

# Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Please check your .env file."
    )

# Initialize Groq client
client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"


# Define available AI tools
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_order_details",
            "description": "Track customer order details using order ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "Customer order ID"
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "cancel_order",
            "description": "Cancel an eligible processing order.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "Customer order ID"
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "request_refund",
            "description": "Request a refund for a delivered order.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "Customer order ID"
                    }
                },
                "required": ["order_id"]
            }
        }
    }
]


# Connect AI tools with Python functions
tool_functions = {
    "get_order_details": get_order_details,
    "cancel_order": cancel_order,
    "request_refund": request_refund
}


# Main AI Agent function
def chat_with_agent(user_message):

    messages = [
        {
            "role": "system",
            "content": """
            You are an E-Commerce Order Management AI Agent.

            Your responsibilities:
            1. Track customer orders.
            2. Cancel eligible orders.
            3. Submit refund requests.

            Rules:
            - Identify order IDs from customer messages.
            - Use the correct Python tool for each request.
            - Never invent order details.
            - Always explain actual tool results.
            - Ask for an order ID if it is missing.
            - Never claim an action succeeded unless the tool confirms it.
            """
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    # First Groq API call
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    response_message = response.choices[0].message

    # Check whether AI requested a tool
    if response_message.tool_calls:

        messages.append(response_message)

        # Execute requested Python tools
        for tool_call in response_message.tool_calls:

            function_name = tool_call.function.name

            arguments = json.loads(
                tool_call.function.arguments
            )

            if function_name in tool_functions:

                result = tool_functions[function_name](
                    **arguments
                )

            else:

                result = {
                    "error": "Unknown tool requested"
                }

            # Send actual tool result back to AI
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })

        # Second Groq API call
        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages
        )

        return final_response.choices[0].message.content

    # Return normal AI response
    return response_message.content
