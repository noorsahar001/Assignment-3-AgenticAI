from agents import Agent, RunConfig, Runner, tool, OpenAIChatCompletionsModel, set_tracing_disabled
from openai import AsyncOpenAI
from dotenv import load_dotenv
from my_tool.tools import add, subtract, multiply, divide
import os

set_tracing_disabled(True)
load_dotenv(override=True)
gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini_base_url = os.getenv("GEMINI_BASE_URL")
gemini_model_name = os.getenv("GEMINI_MODEL_NAME")

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)


model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)


math_agent:Agent = Agent(
    name="Math Tools Agent",
    instructions="""
    You are a helpful agent that answers math question using tools when needed.
    """,
    tools=[add, subtract, multiply, divide],  # Add your tools here
    model=model,
)


Config = RunConfig(
    model=model,
    tracing_disabled=True,
)


user_input = input("You:")
result = Runner.run_sync(math_agent, user_input, run_config=Config)
print(result.final_output)