# Tech Newsletter Crew

A sequential CrewAI crew that generates a 5-line tech newsletter by combining web research with professional writing.

## Overview

This project demonstrates a **sequential multi-agent workflow** where:
1. **Researcher Agent** searches the web for today's top 3 tech news stories using SerperDevTool
2. **Writer Agent** transforms the research into an engaging 5-line newsletter
3. The Writer receives the Researcher's output via context passing (not automatically)

## How It Works

The crew uses `Process.sequential` to ensure tasks run one after another, with explicit context passing from the research task to the writing task:

```python
write_newsletter = Task(
    description="...",
    agent=writer,
    context=[find_news]  # Pass Researcher's output to Writer
)
```

This approach is different from automatic tool access—the Writer cannot search, so it must work with what the Researcher provides.

## Setup

### Prerequisites
- Python 3.8+
- API keys for:
  - [OpenAI](https://platform.openai.com/api-keys) (GPT models)
  - [Serper.dev](https://serper.dev) (Web search)

### Installation

```bash
pip install 'crewai[tools]'
```

### Environment Variables

Set these before running:

```bash
# macOS / Linux
export OPENAI_API_KEY="your-openai-key"
export SERPER_API_KEY="your-serper-key"

# Windows (PowerShell)
$env:OPENAI_API_KEY="your-openai-key"
$env:SERPER_API_KEY="your-serper-key"
```

## Running the Crew

```bash
python news_crew.py
```

### Expected Output

The crew produces exactly 5 lines:

```
Tech in 5: Safety, Chips & Voice AI
Apple pulls MiniMax's Talkie worldwide after reports raise child-safety concerns.
Nvidia-chip sellers hunt for new buyers as tighter U.S. rules reshape demand.
DeepL unveils Aure v2, its fastest voice-translation AI model yet.
Together, the moves show how safety, policy and speed are steering tech's next wave.
```

## Key Design Decisions

### Why Sequential?
- The tasks have a clear dependency: writing requires research output
- No parallelization is needed or beneficial here
- Clear data flow from Researcher → Writer

### Why No Tools for the Writer?
- Prevents the Writer from going rogue and researching again instead of writing
- Forces the Writer to work with curated input from the Researcher
- Maintains editorial control and consistency

### The 5-Line Format
The newsletter consists of:
1. **Line 1:** Engaging headline
2. **Lines 2-4:** One summarized story per line
3. **Line 5:** Closing insight on why these stories matter

This format is concise yet informative—perfect for quick daily tech updates.

### Context Passing
The key to making this work is explicit context passing:
```python
write_newsletter = Task(
    ...,
    context=[find_news]  # This makes the first task's output available
)
```

Without this, the second task would have no access to the first task's research output.

## Architecture

```
Crew (sequential)
├── Agent: Researcher
│   └── Tool: SerperDevTool (search web)
│       └── Task: find_news
│           └── Output: 3 tech stories with headlines and summaries
└── Agent: Writer
    └── (no tools)
        └── Task: write_newsletter
            └── Input: Research output via context
            └── Output: 5-line newsletter
```

## Running on Different Days

The stories will change each day based on the latest tech news:

```bash
# Day 1
python news_crew.py
# Output: Stories about safety, chips, voice AI

# Day 2 (next day)
python news_crew.py
# Output: Completely different stories
```

## Troubleshooting

### "charmap codec can't encode character" on Windows
This is a display-only issue with emoji in PowerShell. The crew still runs correctly and produces the newsletter. It's safe to ignore.

### No results from search
- Verify your Serper API key is correct
- Check that your internet connection is working
- Confirm the API key has remaining quota

### Writer generates more or fewer than 5 lines
- Check the `expected_output` in the `write_newsletter` task
- The expected_output field acts as a strong hint to the LLM about format requirements
- If issues persist, adjust the description to be more explicit

## Project Status

✅ Researcher searches web using SerperDevTool  
✅ Writer formats output as exactly 5 lines  
✅ Sequential execution with context passing  
✅ Tested and working  

## Author

Built with CrewAI framework and leveraging OpenAI's language models for content generation.
