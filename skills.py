from dataclasses import dataclass
from pathlib import Path
from typing import Any

import frontmatter

from pydantic_ai.capabilities import AbstractCapability
from pydantic_ai.toolsets import FunctionToolset


def load_skill(filename: str) -> str:
    """Load a skill file and return its contents."""

    path = Path("skills") / filename

    if not path.exists():
        return f"Skill '{filename}' not found."

    return frontmatter.load(path).content


@dataclass
class Skills(AbstractCapability[Any]):

    def get_toolset(self) -> FunctionToolset:
        toolset = FunctionToolset()
        toolset.add_function(load_skill)
        return toolset


    def get_instructions(self) -> str:
        instructions = "\nAvailable skills:\n"

        for filename in Path("skills").glob("*.md"):
            skill = frontmatter.load(str(filename))

            name = skill.metadata.get("name")
            description = skill.metadata.get("description")

            instructions += f"- {name}: {description}\n"

        return instructions