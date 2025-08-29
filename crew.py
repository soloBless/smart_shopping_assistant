import os
from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	ScrapeWebsiteTool,
	SerplyWebSearchTool
)
from crewai_tools import CrewaiEnterpriseTools

from dotenv import load_dotenv
load_dotenv()


@CrewBase
class SmartShoppingAssistantCrew:
    """SmartShoppingAssistant crew"""

    
    @agent
    def input_interpreter(self) -> Agent:
        
        return Agent(
            config=self.agents_config["input_interpreter"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                temperature=0.7,
            ),
        )
    
    @agent
    def marketplace_searcher(self) -> Agent:
        
        return Agent(
            config=self.agents_config["marketplace_searcher"],
            tools=[
				ScrapeWebsiteTool(),
				SerplyWebSearchTool()
            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                temperature=0.7,
            ),
        )
    
    @agent
    def deal_analyzer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["deal_analyzer"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                temperature=0.7,
            ),
        )
    
    @agent
    def recommender(self) -> Agent:
        
        return Agent(
            config=self.agents_config["recommender"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                temperature=0.7,
            ),
        )
    
    @agent
    def notifier(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "gmail_send_email",
                
                "slack_send_message",
                
            ],
        )
        
        return Agent(
            config=self.agents_config["notifier"],
            tools=[
				*enterprise_actions_tool
            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                temperature=0.7,
            ),
        )
    
    @agent
    def tracker(self) -> Agent:
        enterprise_actions_tool = CrewaiEnterpriseTools(
            actions_list=[
                
                "google_sheets_create_row",
                
                "google_sheets_update_row",
                
                "google_sheets_get_row",
                
            ],
        )
        
        return Agent(
            config=self.agents_config["tracker"],
            tools=[
				*enterprise_actions_tool
            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                temperature=0.7,
            ),
        )
    

    
    @task
    def parse_product_request(self) -> Task:
        return Task(
            config=self.tasks_config["parse_product_request"],
        )
    
    @task
    def search_marketplace_deals(self) -> Task:
        return Task(
            config=self.tasks_config["search_marketplace_deals"],
        )
    
    @task
    def analyze_and_rank_deals(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_and_rank_deals"],
        )
    
    @task
    def generate_recommendations(self) -> Task:
        return Task(
            config=self.tasks_config["generate_recommendations"],
        )
    
    @task
    def deliver_results_to_user(self) -> Task:
        return Task(
            config=self.tasks_config["deliver_results_to_user"],
        )
    
    @task
    def track_price_changes(self) -> Task:
        return Task(
            config=self.tasks_config["track_price_changes"],
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the SmartShoppingAssistant crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
