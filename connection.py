
from agents import Agent,Runner,AsyncOpenAI,OpenAIChatCompletionsModel
from dotenv import load_dotenv
import os
from agents.run import RunConfig

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = AsyncOpenAI(
    api_key=api_key,
    base_url= "https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model = "gemini-2.5-flash",
    openai_client=client
)

config = RunConfig(
    model=model,
    model_provider="gemini-2.5-flash"
)
