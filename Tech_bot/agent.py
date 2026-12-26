"""from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)"""

# there is 3 ways to run the file
# 1st - running in the terminal using run command - "adk run Tech_bot"
# 2nd - run the web interface - "adk web"
# 3rd - run the api services - "adkapi_server"

from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.genai import types


root_agent = Agent(
    model=LiteLlm(model="groq/qwen/qwen3.8-27b"),
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    generate_content_config=types.GenerateContentConfig(
        temperature=0.3,
        max_output_tokens=800
    )
)
