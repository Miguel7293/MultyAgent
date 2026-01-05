import os
import json
from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	VisionTool,
	OCRTool,
	SerplyWebSearchTool,
	ScrapeWebsiteTool
)


from pydantic import BaseModel
from jambo import SchemaConverter

@CrewBase
class Project3dHouseModelGeneratorMultiAgentArchitectureSystemCrew:
    """Project3dHouseModelGeneratorMultiAgentArchitectureSystem crew"""

    
    @agent
    def input_interpreter_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["input_interpreter_specialist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def vision_analysis_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["vision_analysis_specialist"],
            
            
            tools=[				VisionTool(),
				OCRTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def site_analysis_expert(self) -> Agent:
        
        return Agent(
            config=self.agents_config["site_analysis_expert"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def modern_layout_designer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["modern_layout_designer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def traditional_layout_designer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["traditional_layout_designer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def layout_validation_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["layout_validation_specialist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def architectural_style_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["architectural_style_specialist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def house_3d_modeling_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["house_3d_modeling_specialist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def visualization_preview_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["visualization_preview_specialist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def construction_engineering_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["construction_engineering_specialist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def construction_market_research_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["construction_market_research_specialist"],
            
            
            tools=[				SerplyWebSearchTool(),
				ScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    
    @agent
    def construction_cost_analyst(self) -> Agent:
        
        return Agent(
            config=self.agents_config["construction_cost_analyst"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                temperature=0.7,
            ),
            
        )
    

    
    @task
    def process_input_data(self) -> Task:
        return Task(
            config=self.tasks_config["process_input_data"],
            markdown=False,
            output_pydantic=self._load_response_format("process_input_data"),
        )
    
    @task
    def extract_plot_geometry_from_image(self) -> Task:
        return Task(
            config=self.tasks_config["extract_plot_geometry_from_image"],
            markdown=False,
            output_pydantic=self._load_response_format("process_input_data"),
            
        )
    
    @task
    def analyze_site_constraints_and_opportunities(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_site_constraints_and_opportunities"],
            markdown=False,
            output_pydantic=self._load_response_format("process_input_data"),
            
        )
    
    @task
    def generate_modern_house_layout(self) -> Task:
        return Task(
            config=self.tasks_config["generate_modern_house_layout"],
            markdown=False,
            output_pydantic=self._load_response_format("generate_modern_house_layout")            
        )
    
    @task
    def generate_traditional_house_layout(self) -> Task:
        return Task(
            config=self.tasks_config["generate_traditional_house_layout"],
            markdown=False,
            output_pydantic=self._load_response_format("process_input_data"),
            
        )
    
    @task
    def validate_and_select_optimal_layout(self) -> Task:
        return Task(
            config=self.tasks_config["validate_and_select_optimal_layout"],
            markdown=False,
            output_pydantic=self._load_response_format("process_input_data"),
            
        )
    
    @task
    def apply_architectural_style_and_details(self) -> Task:
        return Task(
            config=self.tasks_config["apply_architectural_style_and_details"],
            markdown=False,
            output_pydantic=self._load_response_format("process_input_data"),
            
        )
    
    @task
    def generate_3d_house_model(self) -> Task:
        return Task(
            config=self.tasks_config["generate_3d_house_model"],
            markdown=False,
            output_pydantic=self._load_response_format("generate_3d_house_model")            
        )
    
    @task
    def quantify_construction_materials(self) -> Task:
        return Task(
            config=self.tasks_config["quantify_construction_materials"],
            markdown=False,
            output_pydantic=self._load_response_format("quantify_construction_materials"),
        )
    
    @task
    def research_construction_material_prices(self) -> Task:
        return Task(
            config=self.tasks_config["research_construction_material_prices"],
            markdown=False,
            output_pydantic=self._load_response_format("research_construction_material_prices"),  
        )
    
    @task
    def calculate_total_construction_budget(self) -> Task:
        return Task(
            config=self.tasks_config["calculate_total_construction_budget"],
            markdown=False,
            output_pydantic=self._load_response_format("calculate_total_construction_budget"),            
        )
    
    @task
    def create_visual_previews_and_presentations(self) -> Task:
        return Task(
            config=self.tasks_config["create_visual_previews_and_presentations"],
            markdown=False,
            output_pydantic=self._load_response_format("process_input_data"),
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the Project3dHouseModelGeneratorMultiAgentArchitectureSystem crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )

    def _load_response_format(self, name):
        with open(os.path.join(self.base_directory, "config", f"{name}.json")) as f:
            json_schema = json.loads(f.read())

        return SchemaConverter.build(json_schema)
