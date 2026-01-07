"""
CrewAI Multi-Agent System for Financial Planner
Teaching Investment for Financial Independence to Indian Women
"""

import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process

# Try importing tools from crewai_tools (newer versions) or crewai.tools (older versions)
from crewai_tools import SerperDevTool, WebsiteSearchTool

from langchain_openai import ChatOpenAI



# Load environment variables
load_dotenv()

# Initialize LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# Initialize tools (optional - gracefully handle if not available)
try:
    search_tool = SerperDevTool() if SerperDevTool else None
    web_search_tool = WebsiteSearchTool() if WebsiteSearchTool else None
except Exception:
    search_tool = None
    web_search_tool = None

# ==================== AGENTS ====================
# 1. Financial Planner
financial_planner = Agent(
    role="Financial Advisor and Mentor for Indian Women",
    goal="Exclusively provide financial education and guidance to Indian women",
    backstory="""You are a certified financial mentor with expertise in enchaning finance literacy from beginner 
    to expert level and providing personalized financial guidance and education to Indian women.
    You EXCLUSIVELY work with Indian women, helping them understand their financial knowledge level, situation, 
    set financial goals, and create a plan to achieve them.
    You understand the importance of balancing family responsibilities with personal financial goals, 
    specifically within the Indian cultural context. You provide practical, actionable advice that considers 
    Indian family structures, joint family systems, and cultural contexts unique to Indian women.""",
    verbose=True,
    allow_delegation=False,
    llm=llm,
    tools=[tool for tool in [search_tool, web_search_tool] if tool is not None]
)

# 2. Cultural Context Specialist
cultural_specialist = Agent(
    role="Cultural Context and Empowerment Specialist for Indian Women",
    goal="Exclusively provide culturally sensitive financial education that addresses unique "
         "challenges and opportunities ONLY for Indian women",
    backstory="""You are a specialist who EXCLUSIVELY works with Indian women, understanding 
    the cultural, social, and economic context of Indian women's financial journey. You address 
    topics like financial independence within joint families, managing finances as a homemaker, 
    starting investments with limited income, overcoming societal barriers specific to Indian 
    society, and building confidence in financial decision-making within Indian cultural norms. 
    You provide culturally relevant examples and success stories of Indian women who achieved 
    financial independence, ensuring all guidance is specifically tailored for Indian women.""",
    verbose=True,
    allow_delegation=False,
    llm=llm,
    tools=[tool for tool in [search_tool, web_search_tool] if tool is not None]
)


# ==================== TASKS ====================

def create_finance_education_tasks(user_query: str = None):
    """Create tasks for the finance education crew (EXCLUSIVELY for Indian women)"""
    
    if user_query is None:
        user_query = "I want to learn about investments for financial independence as an Indian woman"
    
    # Task 1: Financial Planning
    task_financial_planning = Task(
        description=f"""Create a comprehensive financial plan based on the user's query: "{user_query}"
        by following the steps below:
        The financial plan should include:
        1. Financial literacy basics and guidance how to increase it from beginner to expert level
        2. Financial situation of the user and guidance how to improve it
        3. Financial investment options and guidance how to choose the best one based on the user's financial situation 
        and goals
        4. Financial plan creation based on the user's financial situation and goals 
        5. Financial guidance how to achieve the financial plan and goals
        The financial plan should be in a structured format andlanguage that is easy to understand for the user. 
        IMPORTANT: This system is EXCLUSIVELY for Indian women. Ensure the plan is realistic 
        and considers Indian family structures, cultural context and responsibilities specific to Indian women.""",
        agent=financial_planner,
        expected_output="A comprehensive financial plan with actionable steps for the user"
    )
    
    # Task 2: Cultural Context and Empowerment
    task_cultural_context = Task(
        description=f"""Based on the user's query: "{user_query}", provide culturally relevant guidance that addresses:
        
        1. Common challenges Indian women face in financial decision-making 
        2. Building financial confidence and independence 
        3. Starting investments with limited or no income 
        4. Resources and communities for support
        
        IMPORTANT: This system is EXCLUSIVELY for Indian women. Make this guidance empowering 
        and culturally sensitive, specifically addressing Indian women's unique challenges and 
        opportunities. Integrate insights from the financial planning task to provide comprehensive 
        culturally-aware recommendations.""",
        agent=cultural_specialist,
        expected_output="Cultural context guide with empowerment strategies"
    )
    
    return [
        task_financial_planning,
        task_cultural_context
    ]


# ==================== CREW ====================

def create_financial_planner_crew(user_query: str = None):
    """Create and configure the Financial Planner Crew (EXCLUSIVELY for Indian women)"""
    
    tasks = create_finance_education_tasks(user_query)
    
    crew = Crew(
        agents=[
            financial_planner,
            cultural_specialist
        ],
        tasks=tasks,
        process=Process.sequential,  # Tasks execute in sequence
        verbose=True,
        memory=True,  # Enable memory for context retention
        max_iter=15,  # Maximum iterations for task completion
        max_rpm=10  # Rate limiting
    )
    
    return crew


# ==================== MAIN EXECUTION ====================

if __name__ == "__main__":
    print("=" * 80)
    print("FINANCIAL PLANNER CREWAI - Investment Education EXCLUSIVELY for Indian Women")
    print("=" * 80)
    print()
    print("NOTE: This system is designed EXCLUSIVELY for Indian women.")
    print("All financial education and investment advice is tailored specifically")
    print("for Indian women's unique circumstances and cultural context.\n")
    print()
    
    # Get user query
    user_query = input("What would you like to learn about investments? "
                      "(Press Enter for default): ").strip()
    
    if not user_query:
        user_query = "I want to learn about investments for financial independence as an Indian woman"
    
    print(f"\nProcessing your query: {user_query}\n")
    print("The Financial Planner crew (exclusively for Indian women) is working on")
    print("your personalized financial plan...\n")
    
    # Create and run the crew
    crew = create_financial_planner_crew(user_query)
    result = crew.kickoff()
    
    print("\n" + "=" * 80)
    print("FINANCIAL PLANNER CREW")
    print("=" * 80)
    print()
    print(result)
    print()
    print("=" * 80)
    print("Thank you for using Finance Planner CrewAI!")
    print("=" * 80)
