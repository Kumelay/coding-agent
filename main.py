from dataclasses import dataclass
from typing import Any, Callable

from rich.console import Console
from pydantic_ai import Agent, ModelSettings, RunContext
from pydantic_ai.capabilities import AbstractCapability
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.models.openai import OpenAIResponsesModel
from pydantic_ai.toolsets import FunctionToolset

from deps import AgentDeps
from tools import read_file, write_file
from skills import Skills
import asyncio
import os
from dotenv import load_dotenv

@dataclass
class FileOperations(AbstractCapability[Any]):
    def get_toolset(self) -> FunctionToolset:
        toolset = FunctionToolset()
        toolset.add_function(read_file)
        toolset.add_function(write_file)
        return toolset

    async def before_tool_execute(self, ctx, *, call, tool_def, args):
        ctx.deps.console.print(f"[yellow]Using tool:[/yellow] {call.tool_name}")
        return args


@dataclass
class ReasoningEffort(AbstractCapability[Any]):
    def get_model_settings(self) -> Callable[[RunContext[Any]], ModelSettings]:
        def _set_reasoning_effort(ctx: RunContext[Any]) -> ModelSettings:
            prompt = ctx.prompt.lower()

            if "@high" in prompt:
                effort = "high"
            elif "@low" in prompt:
                effort = "low"
            else:
                effort = "medium"

            ctx.deps.console.print(f"[blue]Reasoning effort:[/blue] {effort}")

            return ModelSettings(thinking=effort)

        return _set_reasoning_effort


console = Console()
deps = AgentDeps(console=console)

load_dotenv()

provider = OpenAIProvider(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)  

model = OpenAIResponsesModel(
    model_name="openai/gpt-4o-mini",
    provider=provider,
)

agent = Agent(
    model=model,
    instructions="""
    You are a Python coding assistant.
    You can read and write files when needed.
    Write clear, correct, and minimal Python code.
    """,
    capabilities=[
        FileOperations(),
        ReasoningEffort(),
        Skills(),
    ],
    deps_type=AgentDeps,
)


async def main():
    message_history = []

    while True:
        user_input = console.input(">> ")

        if user_input.lower() in ["exit", "quit"]:
            break

        result = await agent.run(
            user_input,
            message_history=message_history,
            deps=deps,
        )

        message_history = result.all_messages()
        console.print(result.output)


if __name__ == "__main__":
    asyncio.run(main())
   