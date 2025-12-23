"""
Advanced Tourism Bot Examples
Demonstrates various use cases for the tourism bot
"""

from tourism_bot import tourism_bot_chat

def run_example_queries():
    """
    Run a series of example tourism queries
    """
    print("=" * 70)
    print("TOURISM BOT - Example Queries")
    print("=" * 70)
    
    example_queries = [
        "What are the best time and places to visit Paris?",
        "I'm looking for budget-friendly destinations in Southeast Asia. Any suggestions?",
        "What are the top attractions to visit in Tokyo?",
        "I want to visit multiple countries in Europe. What's the best itinerary for 2 weeks?",
        "Tell me about the best beaches in the Caribbean",
        "What are some adventure activities I can do in Nepal?"
    ]
    
    conversation_history = []
    
    for i, query in enumerate(example_queries, 1):
        print(f"\n{'-' * 70}")
        print(f"Query {i}:")
        print(f"You: {query}")
        print(f"{'-' * 70}")
        
        response, conversation_history = tourism_bot_chat(query, conversation_history)
        print(f"Tourism Bot:\n{response}")
        
        print()  # Add spacing between responses


def run_conversation_demo():
    """
    Demonstrate a multi-turn conversation
    """
    print("\n" + "=" * 70)
    print("MULTI-TURN CONVERSATION DEMO")
    print("=" * 70)
    
    conversation_history = []
    
    # Conversation flow
    queries = [
        "I'm planning a trip to Thailand. What should I know?",
        "How long should I stay?",
        "What are the best local foods I should try?",
        "Any tips for traveling on a budget there?"
    ]
    
    for i, query in enumerate(queries, 1):
        print(f"\nTurn {i}")
        print(f"You: {query}")
        response, conversation_history = tourism_bot_chat(query, conversation_history)
        print(f"Tourism Bot: {response}\n")


if __name__ == "__main__":
    # Run example queries
    run_example_queries()
    
    # Run conversation demo
    # Uncomment the line below to run the conversation demo
    # run_conversation_demo()
