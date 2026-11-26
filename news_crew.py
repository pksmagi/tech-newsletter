import os
from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool

# Initialize the search tool
search = SerperDevTool()

# Define the Researcher Agent
researcher = Agent(
    role="Tech News Researcher",
    goal="Find and summarize today's top 3 technology news stories with accurate, relevant information",
    backstory="You are an expert technology researcher with deep knowledge of current tech trends. "
              "You excel at finding the most relevant and important technology news stories happening today. "
              "Your research is thorough and your summaries are clear and concise.",
    tools=[search],
    verbose=True
)

# Define the Writer Agent (no tools - cannot search)
writer = Agent(
    role="Tech Newsletter Writer",
    goal="Transform researched technology news into an engaging, 5-line newsletter format",
    backstory="You are a skilled technology journalist and newsletter writer. "
              "You take researched information and craft it into compelling, concise newsletter content. "
              "You excel at summarizing complex tech stories into digestible, engaging prose.",
    verbose=True
)

# Define the Research Task
find_news = Task(
    description="Search the web for today's top 3 technology news stories. "
                "For each story, provide: the headline, a one-line summary, and the source. "
                "Focus on major technology companies, innovations, and developments.",
    expected_output="A list of exactly 3 technology news stories, each with: "
                    "1) Headline 2) One-line summary 3) Source. "
                    "Format as: Story 1: [headline] - [summary] (Source: [name])",
    agent=researcher
)

# Define the Newsletter Writing Task
write_newsletter = Task(
    description="Take the 3 technology news stories from the researcher and transform them into "
                "an engaging tech newsletter. The newsletter must be exactly 5 lines: "
                "Line 1: A catchy headline like 'Tech in 5 lines' or similar\n"
                "Lines 2-4: Each of the 3 news stories summarized in one line each\n"
                "Line 5: A closing line about why these stories matter\n"
                "Make it engaging and suitable for a tech-savvy audience.",
    expected_output="Exactly 5 lines:\n"
                    "1. Headline\n"
                    "2. First story (one line)\n"
                    "3. Second story (one line)\n"
                    "4. Third story (one line)\n"
                    "5. Why it matters (one line)\n"
                    "No additional formatting, just exactly 5 lines.",
    agent=writer,
    context=[find_news]  # Pass the researcher's output to the writer
)

# Create the sequential crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[find_news, write_newsletter],
    process=Process.sequential,
    verbose=True
)

# Run the crew
if __name__ == "__main__":
    result = crew.kickoff()
    print("\n" + "="*50)
    print("NEWSLETTER OUTPUT")
    print("="*50)
    print(result)
