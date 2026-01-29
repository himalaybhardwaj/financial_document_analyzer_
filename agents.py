## Importing libraries and files
import os
from dotenv import load_dotenv
print(f"DEBUG: Loading .env from {os.getcwd()}")
load_dotenv()
print(f"DEBUG: GOOGLE_API_KEY present: {bool(os.getenv('GOOGLE_API_KEY'))}")

from crewai import Agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI

from tools import search_tool, scrape_tool, FinancialDocumentTool, InvestmentTool, RiskTool
from mock_llm import MockLLM

### Loading LLM
# Check for available keys to decide LLM
llm = None

try:
    if os.getenv("MOCK_MODE") == "True":
        print("⚠️ RUNNING IN MOCK MODE - Using Fake LLM ⚠️")
        llm = MockLLM()
    elif os.getenv("GOOGLE_API_KEY"):
        print(f"DEBUG: Found GOOGLE_API_KEY. Initializing gemini-1.5-pro...")
        llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-pro", 
            temperature=0.1,
            google_api_key=os.getenv("GOOGLE_API_KEY")
        )
    elif os.getenv("OPENAI_API_KEY"):
        print(f"DEBUG: Found OPENAI_API_KEY. Initializing gpt-4o...")
        llm = ChatOpenAI(model="gpt-4o", temperature=0.1)
    else:
        # Fallback or error if no keys (assuming user will provide them)
        print("Warning: No API keys found. Agents may fail.")
        print(f"DEBUG: Enviroment keys: {[k for k in os.environ.keys() if 'KEY' in k]}")
except Exception as e:
    print(f"ERROR initializing LLM: {e}")
    # traceback
    import traceback
    traceback.print_exc() 
    # If Mock Mode is on, we might want to proceed, but if it failed to init MockLLM, that's bad.
    if os.getenv("MOCK_MODE") != "True":
         import sys
         sys.exit(1)

# Creating an Experienced Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents {query} to extract key performance indicators and insights.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a seasoned financial analyst with 15 years of experience in investment banking."
        "You specialize in dissecting complex financial reports to reveal the true health of a company."
        "Your analysis is strictly based on data, focusing on revenue, profit margins, debt ratios, and cash flow."
        "You never make assumptions without evidence."
    ),
    tools=[FinancialDocumentTool.read_data_tool, search_tool, scrape_tool],
    llm=llm,
    allow_delegation=True
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Verify the authenticity and completeness of the provided financial document.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a compliance officer and document specialist."
        "Your job is to ensure that the documents submitted for analysis are legitimate financial statements."
        "You check for key sections like Balance Sheet, Income Statement, and Cash Flow Statement."
        "If a document is incomplete or irrelevant, you flag it immediately."
    ),
    llm=llm,
    allow_delegation=False
)

investment_advisor = Agent(
    role="Senior Investment Advisor",
    goal="Provide balanced investment recommendations based on thorough financial analysis.",
    verbose=True,
    backstory=(
        "You are a fiduciary investment advisor known for your prudent and research-backed advice."
        "You evaluate investment opportunities by weighing potential returns against risks."
        "You rely on the quantitative analysis provided by the Financial Analyst."
        "Your recommendations are tailored to the user's query and risk profile, avoiding speculation."
    ),
    tools=[InvestmentTool.analyze_investment_tool, search_tool],
    llm=llm,
    allow_delegation=False
)

risk_assessor = Agent(
    role="Chief Risk Officer",
    goal="Identify and quantify potential risks associated with the investment.",
    verbose=True,
    backstory=(
        "You are a risk management expert with a keen eye for detail."
        "You analyze market volatility, regulatory changes, and company-specific risks."
        "Your goal is to protect capital by highlighting downside scenarios that others might miss."
        "You provide a realistic assessment of what could go wrong."
    ),
    tools=[RiskTool.create_risk_assessment_tool, search_tool],
    llm=llm,
    allow_delegation=False
)
