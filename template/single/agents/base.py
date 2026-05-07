"""Agent definition for {{PROJECT_NAME}}."""

from agents import Agent
from tools.example import get_current_time

agent = Agent(
    name="{{PROJECT_NAME}}",
    instructions="""
    You are a helpful AI assistant. Be concise, accurate, and friendly.
    Use available tools when relevant.
    """,
    model="gpt-4o-mini",
    tools=[get_current_time],
)
