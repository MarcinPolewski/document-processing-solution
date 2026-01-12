from service_layer.agent_service import AgentService
from langchain_core.messages import HumanMessage, AIMessage
from container import get_agent_service, get_auth_service
from dependency_injector.wiring import inject, Provide
from container import Container
import chainlit as cl
from typing import Dict, Any
import logging
from logging import getLogger 

# Configure logging
logging.basicConfig(
    level=logging.INFO,
)
logger = getLogger(__name__)

@cl.password_auth_callback
async def auth_call(username: str, password: str) -> bool:
    """Authenticate user credentials."""
    auth_service = get_auth_service()
    logger.info(f"Authenticating user: {username}")

    try:
        token = await auth_service.login(username, password)
        logger.info(f"Authenticated user: {username}")
        return cl.User(
            identifier="username", metadata={"role": "admin", "provider": "credentials", "token": token}
        )
    except Exception as e:
        print(f"Authentication failed: {e}")
        return None


@cl.on_chat_start
async def start():
    """Initialize the chat session."""
    cl.user_session.set(
        "message_history",
        [{"role": "system", "content": "You are a helpful assistant."}],
    )
    
    await cl.Message(
        content="Hello! I'm your AI assistant. How can I help you today?"
    ).send()


@cl.on_message
@inject
async def on_message(msg: cl.Message):
    """Handle incoming messages with streaming support."""

    agent_service = get_agent_service()

    message_history = cl.user_session.get("message_history")
    message_history.append({"role": "user", "content": msg.content})

    response = await agent_service.ainvoke(messages=message_history)
    final_content = agent_service.get_final_message(response)

    message_history.append({"role": "assistant", "content": final_content})
    print("Final message content:", final_content)
    msg = cl.Message(content=final_content)

    await msg.send()

