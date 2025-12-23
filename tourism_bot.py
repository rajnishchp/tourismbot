"""
Tourism Bot using Mistral AI
A conversational bot that provides tourism information and travel recommendations
"""

from mistralai import Mistral

# Initialize Mistral AI client
api_key = "mgTue4kdJpLYyp4D8jiCb0P6NBEQktfO"
client = Mistral(api_key=api_key)

# System prompt for the tourism bot
SYSTEM_PROMPT = """You are an expert tourism assistant bot. You provide helpful, accurate, and engaging information about:
- Popular tourist destinations worldwide
- Travel tips and recommendations
- Best times to visit locations
- Local attractions and activities
- Cultural information about destinations
- Budget travel advice
- Safety tips for travelers
- Accommodation recommendations
- Transportation options

Be friendly, informative, and encouraging. Provide practical advice and help travelers plan amazing trips."""

def tourism_bot_chat(user_message, conversation_history=None):
    """
    Send a message to the tourism bot and get a response
    
    Args:
        user_message: The user's question or request
        conversation_history: List of previous messages for context
    
    Returns:
        The bot's response
    """
    if conversation_history is None:
        conversation_history = []
    
    # Add user message to history
    conversation_history.append({
        "role": "user",
        "content": user_message
    })
    
    try:
        # Call Mistral API
        response = client.chat.complete(
            model="mistral-large-latest",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *conversation_history
            ]
        )
        
        # Extract assistant's response
        assistant_message = response.choices[0].message.content
        
        # Add assistant response to history
        conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        return assistant_message, conversation_history
    
    except Exception as e:
        error_message = f"Error communicating with Mistral AI: {str(e)}"
        print(error_message)
        return error_message, conversation_history


def main():
    """
    Main function to run the tourism bot in interactive mode
    """
    print("=" * 60)
    print("Welcome to Tourism Bot powered by Mistral AI!")
    print("=" * 60)
    print("\nAsk me anything about travel, tourism, and destinations!")
    print("Type 'quit' to exit the chat.\n")
    
    conversation_history = []
    
    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()
            
            # Check for exit command
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("\nThanks for using Tourism Bot! Have a great journey!")
                break
            
            # Skip empty inputs
            if not user_input:
                print("Please enter a question or message.\n")
                continue
            
            # Get response from bot
            print("\nTourism Bot: ", end="", flush=True)
            response, conversation_history = tourism_bot_chat(user_input, conversation_history)
            print(response)
            print()
        
        except KeyboardInterrupt:
            print("\n\nThanks for using Tourism Bot! Have a great journey!")
            break
        except Exception as e:
            print(f"An error occurred: {str(e)}")
            print("Please try again.\n")


if __name__ == "__main__":
    main()
