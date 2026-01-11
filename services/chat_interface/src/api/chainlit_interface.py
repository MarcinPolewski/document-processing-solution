from service_layer.agent_service import AgentService
from langchain_core.messages import HumanMessage, AIMessage
from container import get_service
from dependency_injector.wiring import inject, Provide
from container import Container
import chainlit as cl
from typing import Dict, Any


@cl.on_chat_start
async def start():
    """Initialize the chat session."""
    await cl.Message(
        content="Hello! I'm your AI assistant. How can I help you today?"
    ).send()


@cl.on_message
@inject
async def on_message(msg: cl.Message):
    """Handle incoming messages with streaming support."""
    try:
        agent_service = get_service()
        
        # Create a message to show that we're processing
        processing_msg = cl.Message(content="")
        await processing_msg.send()
        
        # Use streaming for better user experience
        full_response = ""
        
        async for chunk in agent_service.astream([HumanMessage(content=msg.content)]):
            # Check if this chunk contains messages
            if "messages" in chunk:
                messages = chunk["messages"]
                # Look for AI messages in this chunk
                for message in messages:
                    if isinstance(message, AIMessage) and message.content:
                        # If this is new content, add it to our response
                        if message.content not in full_response:
                            full_response = message.content
                            # Update the processing message with the current content
                            await processing_msg.stream_token(message.content)
        
        # If streaming didn't work or no content was streamed, fall back to regular invoke
        if not full_response:
            result = await agent_service.ainvoke([HumanMessage(content=msg.content)])
            final_content = agent_service.get_final_message(result)
            
            if final_content and final_content != "No response generated.":
                await processing_msg.stream_token(final_content)
            else:
                await processing_msg.stream_token("I apologize, but I couldn't generate a proper response. Please try again.")
        
    except Exception as e:
        error_msg = f"An error occurred: {str(e)}"
        await cl.Message(content=error_msg).send()
        print(f"Error in on_message: {e}")  # For debugging