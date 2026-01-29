from typing import Any, List, Optional
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatResult, ChatGeneration

class MockLLM(BaseChatModel):
    """
    A Mock LLM that simulates responses for testing purposes 
    to bypass OpenAI API quota limits.
    """
    model_name: str = "mock-model"
    temperature: float = 0.0

    def _generate(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        run_manager: Any = None,
        **kwargs: Any,
    ) -> ChatResult:
        # Extract last message
        last_message = messages[-1].content if messages else ""
        prompt_text = str(last_message)
        
        response_text = "MOCK ANALYSIS RESPONSE"
        
        # Simple keyword matching to provide context-aware mock responses
        if "verify" in prompt_text.lower() or "verification" in prompt_text.lower():
            response_text = (
                "VERIFICATION REPORT:\n"
                "The document has been successfully verified as a valid financial statement.\n"
                "It contains clear sections regarding revenue, assets, and liabilities."
            )
        elif "risk" in prompt_text.lower():
            response_text = (
                "RISK ASSESSMENT:\n"
                "1. Market Risk: High volatility expected in the tech sector.\n"
                "2. Operational Risk: Supply chain constraints may impact delivery.\n"
                "3. Financial Risk: Debt-to-equity ratio is within acceptable limits."
            )
        elif "investment" in prompt_text.lower():
            response_text = (
                "INVESTMENT RECOMMENDATION: HOLD\n"
                "While the company shows strong revenue growth, current market conditions suggest caution.\n"
                "Long-term outlook remains positive based on R&D investment."
            )
        else:
            response_text = (
                "FINANCIAL ANALYSIS SUMMARY:\n"
                "Revenue: $25.5 Billion (Up 15% YoY)\n"
                "Net Income: $2.1 Billion\n"
                "The company demonstrates strong fiscal discipline and growth potential."
            )
        
        message = AIMessage(content=response_text)
        generation = ChatGeneration(message=message)
        return ChatResult(generations=[generation])

    @property
    def _llm_type(self) -> str:
        return "mock"
