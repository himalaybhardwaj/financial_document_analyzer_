## Importing libraries and files
from crewai import Task
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import search_tool, scrape_tool, FinancialDocumentTool, InvestmentTool, RiskTool

# Using the tool instance method properly in the tasks
# The agents already have tools, but we can specifying them here too if needed, 
# but usually agent tools are sufficient. We'll leave them to be consistent with CrewAI patterns.

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="""
    Analyze the provided financial document.
    User's specific query: {query}.
    File path: {file_path}.

    1. Read the financial document located at {file_path} using the FinancialDocumentTool.
    2. Extract key financial metrics (Revenue, Net Income, EPS, Debt-to-Equity, Cash Flow).
    3. Analyze the company's financial health, growth trends, and profitability.
    4. Address the specific user query provided above.
    """,

    expected_output="""
    A comprehensive financial analysis report containing:
    - Executive Summary
    - Key Financial Metrics Table
    - Analysis of Financial Health and Performance
    - Specific answers to the user's query
    - Sources cited from the document
    """,

    agent=financial_analyst,
    # In CrewAI v0.x, tools can be passed to tasks slightly differently depending on version,
    # but agents having tools is the primary way. We can duplicate for clarity.
    # tools=[FinancialDocumentTool.read_data_tool], 
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="""
    Based on the financial analysis, provide investment recommendations.
    Query: {query}
    
    1. Review the financial analyst's findings.
    2. Evaluate the investment potential (Buy/Hold/Sell) with clear reasoning.
    3. Assess the company's competitive position and market outlook.
    4. Provide a balanced view of upside potential and downside risks.
    """,

    expected_output="""
    An investment recommendation report including:
    - Investment Rating (Buy/Hold/Sell)
    - Detailed Rationale
    - Market Analysis
    - Target Price Analysis (if data available, otherwise qualitative valuation)
    """,

    agent=investment_advisor,
    # tools=[InvestmentTool.analyze_investment_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="""
    Conduct a detailed risk assessment for the company.
    Query: {query}

    1. Identify key risks (Market, Operational, Financial, Regulatory).
    2. Quantify the potential impact of these risks.
    3. Suggest mitigation strategies or things for investors to watch.
    """,

    expected_output="""
    A risk assessment matrix or report:
    - High Priority Risks
    - Medium/Low Priority Risks
    - Potential Warning Signs
    """,

    agent=risk_assessor,
    # tools=[RiskTool.create_risk_assessment_tool],
    async_execution=False,
)

    
verification = Task(
    description="""
    Verify that the document at {file_path} is a valid financial document suitable for analysis.
    check if it contains financial statements or relevant corporate data.
    """,

    expected_output="""
    A verification statement:
    - Status: Verified / Rejected
    - Document Type identified
    - Any missing critical sections
    """,

    agent=verifier,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False
)