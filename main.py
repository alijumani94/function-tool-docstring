from agents import Agent, Runner, function_tool
from dotenv import load_dotenv
load_dotenv()

@function_tool
async def weather_tool(location: str) -> str:
    """fetch the weather information for required location

    args:
        location: The location to fetch the weather for
    """
    return "Rainy"   

agent= Agent(
    name= "assistant",
    instructions= "You are a helpful assistant",
    tools= [weather_tool]
)

result= Runner.run_sync(
    starting_agent= agent,
    input= "What is weather in karachi today?"
)

print(result.final_output)