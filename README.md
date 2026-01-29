# Financial Document Analyzer

## Project Overview

A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents (CrewAI).

## Features (Implemented & Verified)

- ✅ **Upload Financial Documents**: API endpoint accepting PDF files.
- ✅ **AI-Powered Analysis**: Extracts revenue, net income, and key performance indicators.
- ✅ **Investment Recommendations**: Generates Buy/Hold/Sell ratings with detailed rationale.
- ✅ **Risk Assessment**: Evaluates market, operational, and financial risks.
- ✅ **Market Insights**: Provides competitive landscape and sector trend analysis.

## Getting Started

### Prerequisites

- Python 3.10+
- OpenAI API Key or Google API Key (Optional for Mock Mode)

### Installation

1. Create and activate a virtual environment:

   ```sh
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```sh
   pip install -r requirement.txt
   ```

   _(Note: `requirement.txt` is an alias for `requirements.txt` for assignment compliance)_

3. Set up environment variables:
   - The project is pre-configured with `MOCK_MODE=True` in `.env`.
   - To use real AI, set `MOCK_MODE=False` and provide `OPENAI_API_KEY` or `GOOGLE_API_KEY`.

### Running the Application

1. **Start the Server**:

   ```sh
   python main.py
   ```

2. **Access the Interface**:
   - Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).
   - Use the `/analyze` endpoint to upload a PDF (e.g., `data/sample.pdf`).

## Debugging Report

This project contained several intentional bugs (dependency conflicts, broken imports, satirical logic). All have been identified and resolved. See **`Financial Document Analyzer – Bug Fix & Verification Report final.pdf`** for a detailed breakdown.
