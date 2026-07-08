import os

from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

from agents import Agent, Runner
from agents.mcp import MCPServerStdio

load_dotenv()

print("API KEY =", os.getenv("OPENAI_API_KEY"))

app = FastAPI()


class ApplyRequest(BaseModel):
    url: str


@app.get("/")
async def home():
    return {"status": "AI Job Agent Running"}


@app.post("/apply")
async def apply(request: ApplyRequest):

    async with MCPServerStdio(
        name="playwright",
        params={
            "command": "npx",
            "args": [
                "-y",
                "@playwright/mcp@latest",
            ],
        },
    ) as server:

        agent = Agent(
            name="Job Agent",
            instructions="""
You are a browser automation assistant.

Always use Playwright tools.

Never click the final Submit button.

Open the URL provided by the user.
""",
            mcp_servers=[server],
        )

        result = await Runner.run(
            agent,
            f"Open this URL in the browser: {request.url}"
        )

        return {
            "response": result.final_output
        }