# Financial Planner CrewAI - Investment Education EXCLUSIVELY for Indian Women

> **⚠️ IMPORTANT: This system is designed EXCLUSIVELY for Indian women. All financial education, investment strategies, and guidance are specifically tailored for Indian women's unique circumstances, cultural context, and financial needs.**

A multi-agent AI system built with CrewAI that provides comprehensive financial education and investment guidance **exclusively** for Indian women seeking financial independence.

## 🌟 Features

This CrewAI system consists of **2 specialized AI agents** working together **exclusively for Indian women**:
1. **Financial Planner for Indian Women** - Creates comprehensive financial plans including budgeting and retirement planning specifically for Indian women
2. **Cultural Context Specialist for Indian Women** - Addresses unique challenges and opportunities exclusively for Indian women

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key
- (Optional) Serper Dev API key for enhanced web search capabilities

## 🚀 Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd ai_educator_agent
   ```

2. **Create and activate a virtual environment (recommended):**
   
   **On Windows:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
   
   **On macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
   
   You should see `(venv)` in your terminal prompt, indicating the virtual environment is active.

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   
   Create a `.env` file in the project root to store your API keys:
   
   **On Windows:**
   ```bash
   copy .env.example .env
   ```
   
   **On macOS/Linux:**
   ```bash
   cp .env.example .env
   ```
   
   Then edit the `.env` file and replace the placeholder values with your actual API keys:
   ```
   OPENAI_API_KEY=your_actual_openai_api_key_here
   SERPER_API_KEY=your_actual_serper_api_key_here  # Optional
   ```
   
   **Note:** 
   - `OPENAI_API_KEY` is **required** - Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
   - `SERPER_API_KEY` is **optional** but recommended - Get a free API key from [Serper Dev](https://serper.dev)

## 💡 Usage

### Basic Usage

Run the script directly:

```bash
python financial_planner_crew.py
```

When prompted, enter your question about investments, or press Enter for the default query.

### Example Queries (for Indian Women)

- "I'm a 30-year-old Indian working woman. How should I start investing for retirement?"
- "I'm an Indian woman and want to invest ₹5000 per month. What's the best strategy?"
- "How can I, as an Indian homemaker, achieve financial independence?"
- "What are the best tax-saving investment options for Indian women?"
- "I'm an Indian woman with limited income. How can I start investing?"

### Programmatic Usage

You can also import and use the crew in your own Python scripts:

```python
from financial_planner_crew import create_financial_planner_crew

# Create crew with custom query (exclusively for Indian women)
crew = create_financial_planner_crew(
    user_query="I'm an Indian woman and want to learn about SIP investments"
)

# Execute the crew
result = crew.kickoff()
print(result)
```


> This system is designed and optimized exclusively for Indian women. All financial education, investment strategies, and guidance are specifically tailored for Indian women's unique circumstances, cultural context, and financial needs.
