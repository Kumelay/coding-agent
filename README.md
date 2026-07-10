# Coding Agent Project

# Coding Agent

A simple AI-powered coding assistant built with Pydantic AI and OpenRouter.

## Features

* Conversational coding assistant
* Conversation memory across interactions
* File reading and writing tools
* Adjustable reasoning effort (`@low`, `@medium`, `@high`)
* Extensible skills system using Markdown files
* OpenRouter LLM integration

## Installation

Clone the repository:

```bash
git clone https://github.com/Kumelay/coding-agent.git
cd coding-agent
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```text
OPENROUTER_API_KEY=your_api_key_here
```

## Running the Assistant

Start the assistant with:

```bash
python main.py
```

Exit at any time using:

```text
exit
```

or

```text
quit
```

## Example Commands

```text
Create a file called hello.py that prints "Hello World"
```

```text
Read hello.py and explain what it does
```

```text
@high Explain how quicksort works
```

## Technologies Used

* Python
* Pydantic AI
* OpenRouter API
* Rich
