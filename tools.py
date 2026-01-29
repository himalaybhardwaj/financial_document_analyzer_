## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai.tools import tool
from crewai_tools import SerperDevTool, ScrapeWebsiteTool

## Creating search tool
search_tool = SerperDevTool()
scrape_tool = ScrapeWebsiteTool()

## Creating custom pdf reader tool
class FinancialDocumentTool:
    @tool("Read user provided financial document")
    def read_data_tool(path: str):
        """Tool to read data from a pdf file from a path.
        
        Args:
            path (str): Path of the pdf file.
        """
        if not os.path.exists(path):
            return "File not found."

        try:
            from pypdf import PdfReader
            reader = PdfReader(path)
            full_text = ""
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    full_text += text + "\n"
            return full_text
        except Exception as e:
            return f"Error reading PDF: {e}"

## Creating Investment Analysis Tool
class InvestmentTool:
    @tool("Analyze investment potential")
    def analyze_investment_tool(data: str):
        """Analyzes financial data to provide investment insights."""
        return "Investment Analysis: Evaluate P/E ratio, revenue growth, and market position based on the provided data."

## Creating Risk Assessment Tool
class RiskTool:
    @tool("Assess financial risks")
    def create_risk_assessment_tool(data: str):
        """Assesses risks based on financial data."""
        return "Risk Assessment: Evaluate liquidity risk, market risk, and operational risk based on the provided data."