from __future__ import annotations
from typing import TYPE_CHECKING

from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_core.tools import tool
from typing import Dict, Any, List, AsyncGenerator
from config import OpenAiConfig
from logging import getLogger

if TYPE_CHECKING:
    from infrastructure.api_gateway_client.api_gateway_client import APIGatewayClient

logger = getLogger(__name__)


class AgentService:
    def __init__(self, openai_config: OpenAiConfig, api_gateway_client: APIGatewayClient):
        self._openai_config = openai_config
        self._agent = self._build_agent()
        self._api_gateway_client = api_gateway_client

    def _build_agent(self):
        model = ChatOpenAI(
            model=self._openai_config.model_name,
            temperature=self._openai_config.temperature,
            api_key=self._openai_config.api_key,
            streaming=True  # Enable streaming
        )

        @tool
        async def find_document_chunks(query: str, top_k: int = 5) -> list:
            """Find relevant document chunks based on the query text.
            
            Args:
                query: The search query to find relevant chunks
                top_k: Number of top relevant chunks to return (default: 5)
                
            Returns:
                List of relevant document chunks
            """
            token = self._get_token()

            return await self._api_gateway_client.find_chunks(token, query, top_k)

        tools = [find_document_chunks]
        
        return create_react_agent(model=model, tools=tools)

    def _get_token(self) -> str:
        import chainlit as cl
        user = cl.user_session.get("user")
        if user and "token" in user.metadata:
            logger.info("Retrieved authentication token from user session.: %s", user.metadata["token"])
            return user.metadata["token"]
        raise ValueError("No authentication token found in user session.")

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

