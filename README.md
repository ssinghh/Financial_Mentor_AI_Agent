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

## 🎯 What the System Provides

The multi-agent system provides:

1. **Financial Assessment** - Understanding your current situation and goals
2. **Investment Strategy** - Tailored investment recommendations for Indian markets
3. **Financial Planning** - Budgeting, savings, emergency funds, and retirement planning
4. **Cultural Guidance** - Addressing unique challenges for Indian women
5. **Action Plan** - Step-by-step roadmap with motivation and milestones

## 📚 Investment Topics Covered

- Mutual Funds and SIPs (Systematic Investment Plans)
- Equity investments and stock market basics
- Fixed deposits and debt instruments
- PPF (Public Provident Fund), EPF, NPS
- Tax-saving investments (Section 80C, 80D, etc.)
- Gold and real estate investments
- Emergency fund planning
- Retirement planning
- Insurance needs (health, life, term)

## 🔧 Configuration

You can customize the system by modifying `financial_planner_crew.py`:

- **LLM Model**: Change the model in the `ChatOpenAI` initialization
- **Agents**: Modify agent roles, goals, and backstories
- **Tasks**: Customize task descriptions and expected outputs
- **Process**: Change from `Process.sequential` to `Process.hierarchical` if needed

## 📝 Notes

- **This system is EXCLUSIVELY designed for Indian women.** All agents, tasks, and recommendations are specifically tailored for Indian women's unique circumstances.
- The system uses GPT-4o-mini by default for cost efficiency. You can upgrade to GPT-4 for better results.
- Serper Dev API is optional but recommended for real-time financial information.
- The system is designed to be culturally sensitive and empowering, with all content specifically relevant to Indian women's financial journey.
- All investment strategies, financial planning, and cultural guidance are tailored exclusively for Indian women.

## 🤝 Contributing

Feel free to extend this system with additional agents or features:
- Add a tax specialist agent
- Include a real estate investment advisor
- Add a cryptocurrency education agent (with appropriate risk warnings)
- Create specialized agents for different life stages

## ⚠️ Disclaimer

This is an educational tool and should not be considered as professional financial advice. Always consult with a certified financial advisor before making investment decisions.

## 📄 License

This project is open source and available for educational purposes.

---

**Empowering Indian Women EXCLUSIVELY Through Financial Education** 💪💰

> This system is designed and optimized exclusively for Indian women. All financial education, investment strategies, and guidance are specifically tailored for Indian women's unique circumstances, cultural context, and financial needs.
