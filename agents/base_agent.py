# agents/base_agent.py
from langfuse.decorators import observe
from langfuse import Langfuse

# Initialize once
langfuse = Langfuse(
    public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
    secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
)

class BaseAgent:
    """All agents inherit from this"""
    
    @observe()  # This decorator automatically traces the function
    async def execute(self, task: str, context: dict) -> str:
        """
        Every agent call is now automatically traced.
        Langfuse will log:
        - Start/end time
        - Input (task, context)
        - Output (result)
        - Exceptions (if any)
        - Token usage (if using OpenAI/Anthropic)
        """
        # Your agent logic here
        pass

    @observe()
    def call_llm(self, prompt: str, model: str) -> str:
        """
        Trace individual LLM calls.
        Langfuse will show you:
        - Exact prompt sent
        - Exact response received
        - Latency
        - Token count
        - Cost
        """
        result = your_llm_call(prompt, model)
        return result