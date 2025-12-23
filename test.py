"""
Test script for Tourism Bot
Verifies the Mistral AI API connection and bot functionality
"""

import sys
from mistralai import Mistral
from config import MISTRAL_API_KEY, MODEL_NAME, SYSTEM_PROMPT

def test_api_connection():
    """
    Test the Mistral AI API connection
    """
    print("Testing Mistral AI API Connection...")
    print("-" * 50)
    
    try:
        client = Mistral(api_key=MISTRAL_API_KEY)
        
        # Send a simple test query
        response = client.chat.complete(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": "Say hello and introduce yourself as a tourism assistant."
                }
            ]
        )
        
        bot_response = response.choices[0].message.content
        
        print("✓ API Connection Successful!")
        print("-" * 50)
        print(f"Bot Response:\n{bot_response}")
        print("-" * 50)
        return True
    
    except Exception as e:
        print(f"✗ API Connection Failed: {str(e)}")
        return False


def test_tourism_query():
    """
    Test a tourism-related query
    """
    print("\nTesting Tourism Query...")
    print("-" * 50)
    
    try:
        from tourism_bot import tourism_bot_chat
        
        query = "What are the top 3 must-visit destinations in Europe?"
        print(f"Query: {query}")
        print("-" * 50)
        
        response, _ = tourism_bot_chat(query)
        print(f"Response:\n{response}")
        print("-" * 50)
        return True
    
    except Exception as e:
        print(f"✗ Tourism Query Test Failed: {str(e)}")
        return False


def main():
    """
    Run all tests
    """
    print("\n" + "=" * 50)
    print("TOURISM BOT - Test Suite")
    print("=" * 50)
    
    # Test API connection
    api_ok = test_api_connection()
    
    # Test tourism query
    query_ok = test_tourism_query()
    
    # Summary
    print("\n" + "=" * 50)
    print("Test Summary:")
    print("=" * 50)
    print(f"API Connection: {'PASSED' if api_ok else 'FAILED'}")
    print(f"Tourism Query: {'PASSED' if query_ok else 'FAILED'}")
    print("=" * 50)
    
    if api_ok and query_ok:
        print("\n✓ All tests passed! Tourism Bot is ready to use.")
        print("\nTo start the bot, run: python tourism_bot.py")
        return 0
    else:
        print("\n✗ Some tests failed. Please check your configuration.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
