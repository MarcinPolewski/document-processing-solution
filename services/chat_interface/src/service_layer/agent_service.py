from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from typing import Dict, Any, List, AsyncGenerator
from config import OpenAiConfig

class AgentService:
    def __init__(self, openai_config: OpenAiConfig):
        self._openai_config = openai_config
        self._agent = self._build_agent()

    def _build_agent(self):
        model = ChatOpenAI(
            model=self._openai_config.model_name,
            temperature=self._openai_config.temperature,
            api_key=self._openai_config.api_key,
            streaming=True  # Enable streaming
        )
        tools = []
        
        return create_react_agent(model=model, tools=tools)

    async def ainvoke(self, messages: List[BaseMessage]) -> Dict[str, Any]:
        """Invoke the agent asynchronously and return the response."""
        result = await self._agent.ainvoke({"messages": messages})
        return result

    async def astream(self, messages: List[BaseMessage]) -> AsyncGenerator[Dict[str, Any], None]:
        """Stream the agent response asynchronously."""
        async for chunk in self._agent.astream({"messages": messages}):
            yield chunk

    def invoke(self, messages: List[BaseMessage]) -> Dict[str, Any]:
        """Invoke the agent synchronously and return the response."""
        result = self._agent.invoke({"messages": messages})
        return result
    
    def get_final_message(self, result: Dict[str, Any]) -> str:
        """Extract the final message content from the agent result."""
        messages = result.get("messages", [])
        if messages:
            # Get the last AI message
            for msg in reversed(messages):
                if isinstance(msg, AIMessage):
                    return msg.content
        return "No response generated."

