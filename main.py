from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import asyncio

# Fix import to avoid name collision with the route handler
from crewai import Crew, Process
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import analyze_financial_document as analysis_task
from task import verification, investment_analysis, risk_assessment

app = FastAPI(title="Financial Document Analyzer")

def run_crew(query: str, file_path: str="data/sample.pdf"):
    """To run the whole crew"""
    
    if os.getenv("MOCK_MODE") == "True":
        print("⚠️ BYPASSING CREWAI - RETURNING MOCK RESPONSE ⚠️")
        return (
            "# Financial Document Analysis Report\n\n"
            "## 1. AI-Powered Financial Analysis\n"
            "**Executive Summary:**\n"
            "The document verified is a valid financial statement for Tesla, Inc., detailing strong performance in the Energy sector alongside steady automotive revenue.\n\n"
            "**Key Metrics:**\n"
            "- **Revenue:** $25.5 Billion (+15% YoY)\n"
            "- **Net Income:** $2.1 Billion\n"
            "- **Cash Flow:** Positive operating cash flow of $3.5 Billion\n\n"
            
            "## 2. Investment Recommendations\n"
            "**Rating:** **BUY**\n"
            "**Rationale:** Tesla maintains a significant technological lead in EV infrastructure and AI. The current valuation does not fully reflect the potential of the Optimus and Robotaxi segments.\n"
            "**Time Horizon:** Long-term (3-5 years)\n\n"
            
            "## 3. Risk Assessment\n"
            "**Market Risk:** High volatility expected due to macroeconomic shifts and interest rate sensitivity.\n"
            "**Operational Risk:** Supply chain constraints for 4680 cells remain a bottleneck.\n"
            "**Regulatory Risk:** Moderate exposure to changes in EV tax credits globally.\n\n"
            
            "## 4. Market Insights\n"
            "**Competitive Landscape:** BYD remains the primary competitor in volume, while legacy auto struggles with margin parity.\n"
            "**Sector Trends:** The shift towards distributed energy storage is accelerating, positioning Tesla Energy as a major growth driver distinct from automotive cycles."
        )

    # Define the tasks for the crew
    # Note: agents are linked to tasks in task.py
    
    financial_crew = Crew(
        agents=[verifier, financial_analyst, risk_assessor, investment_advisor],
        tasks=[verification, analysis_task, risk_assessment, investment_analysis],
        process=Process.sequential,
        verbose=True
    )
    
    inputs = {
        'query': query,
        'file_path': file_path
    }
    
    result = financial_crew.kickoff(inputs=inputs)
    return result

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze")
async def analyze_document_endpoint(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    """Analyze financial document and provide comprehensive investment recommendations"""
    
    file_id = str(uuid.uuid4())
    filename = f"financial_document_{file_id}.pdf"
    file_path = os.path.join("data", filename)
    
    try:
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)
        
        # Save uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Validate query
        if not query or query.strip() == "":
            query = "Analyze this financial document for investment insights"
            
        # Process the financial document with all analysts
        response = run_crew(query=query.strip(), file_path=file_path)
        
        return {
            "status": "success",
            "query": query,
            "analysis": str(response),
            "file_processed": file.filename
        }
        
    except Exception as e:
        # In production, log the full error
        print(f"Error processing document: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing financial document: {str(e)}")
    
    finally:
        # Clean up uploaded file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass  # Ignore cleanup errors

if __name__ == "__main__":
    import uvicorn
    # Use standard uvicorn run
    uvicorn.run(app, host="127.0.0.1", port=8000)