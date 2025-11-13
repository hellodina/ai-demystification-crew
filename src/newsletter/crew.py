from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from pathlib import Path

# Get the absolute path to THIS file's directory (src/newsletter)
base_dir = Path(__file__).parent 

@CrewBase
class NewsletterCrew():
    """Newsletter crew"""
    
    # We convert the Path objects to simple strings using str().
    # This ensures the crewai loader can read them correctly.
    agents_config = str(base_dir / 'config/agents.yaml')
    tasks_config = str(base_dir / 'config/tasks.yaml')
    
    agents: List[BaseAgent]
    tasks: List[Task]

    # --- Agent Definitions ---
    # These function names MUST match the agent names in agents.yaml
    
    @agent
    def ai_creative_technologist(self) -> Agent:
        return Agent(
            config=self.agents_config['ai_creative_technologist'], # type: ignore[index]
            verbose=True
        )

    @agent
    def ai_content_educator(self) -> Agent:
        return Agent(
            config=self.agents_config['ai_content_educator'], # type: ignore[index]
            verbose=True
        )

    @agent
    def ai_social_strategist(self) -> Agent:
        return Agent(
            config=self.agents_config['ai_social_strategist'], # type: ignore[index]
            verbose=True
        )

    # --- Task Definitions ---
    # These function names MUST match the task names in tasks.yaml

    @task
    def prototype_task(self) -> Task:
        return Task(
            config=self.tasks_config['prototype_task'], # type: ignore[index]
        )

    @task
    def demystify_task(self) -> Task:
        return Task(
            config=self.tasks_config['demystify_task'], # type: ignore[index]
            output_file='demystification_newsletter.md' # <-- FIX: Save the blog post
        )

    @task
    def promote_task(self) -> Task:
        return Task(
            config=self.tasks_config['promote_task'], # type: ignore[index]
            # We don't need to save the tweet to the same file
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Portfolio writer crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
