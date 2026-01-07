"""
Example usage of the Financial Planner CrewAI system
EXCLUSIVELY for Indian Women
"""

from financial_planner_crew import create_financial_planner_crew

def example_basic_usage():
    """Basic example of using the financial planner crew (exclusively for Indian women)"""
    
    # Example query for Indian women
    user_query = "I'm a 28-year-old Indian working woman earning ₹50,000 per month. " \
                 "I want to start investing ₹10,000 per month for financial independence. " \
                 "What should I do?"
    
    print("=" * 80)
    print("Example: Financial Planner CrewAI (EXCLUSIVELY for Indian Women)")
    print("=" * 80)
    print(f"\nQuery: {user_query}\n")
    
    # Create and run the crew
    crew = create_financial_planner_crew(user_query)
    result = crew.kickoff()
    
    print("\n" + "=" * 80)
    print("RESULT")
    print("=" * 80)
    print(result)


def example_homemaker_query():
    """Example for an Indian homemaker wanting to start investing"""
    
    user_query = "I'm an Indian homemaker with no regular income. " \
                 "I have some savings and want to learn about investments. " \
                 "How can I achieve financial independence?"
    
    print("=" * 80)
    print("Example: Indian Homemaker Investment Query (EXCLUSIVELY for Indian Women)")
    print("=" * 80)
    print(f"\nQuery: {user_query}\n")
    
    crew = create_financial_planner_crew(user_query)
    result = crew.kickoff()
    
    print("\n" + "=" * 80)
    print("RESULT")
    print("=" * 80)
    print(result)


if __name__ == "__main__":
    # Run basic example
    example_basic_usage()
    
    # Uncomment to run homemaker example
    # example_homemaker_query()
