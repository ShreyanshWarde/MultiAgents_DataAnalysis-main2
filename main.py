# main.py
from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from agents import create_agents, DataAnalysisAgent
from config import llm_config
from system_messages import ORCHESTRATOR_MSG
from pydantic.config import ConfigDict

class AgentSystem(BaseModel):
    agents: List[DataAnalysisAgent]
    llm_config: Dict[str, Any]
    system_message: str
    max_rounds: Optional[int] = 50
    analysis_results: Dict[str, Any] = {}
    
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    def start(self, initial_message: str, starting_agent: str):
        current_agent = next(
            (agent for agent in self.agents if agent.name == starting_agent),
            None
        )
        if not current_agent:
            raise ValueError(f'Starting agent {starting_agent} not found')
            
        message = initial_message
        self.analysis_results = {}
        dataset_path = None
        visualization_paths = []
        
        for _ in range(self.max_rounds):
            # Process message with current agent
            response = current_agent.process_message(
                message if current_agent.name != 'data_quality_agent' else 'data/iris/iris.csv',
                self.llm_config
            )
            
            # Store results
            if response.get('status') == 'success':
                result = response.get('message', '')
                self.analysis_results[current_agent.name] = result
                
                # Update message based on agent type
                if current_agent.name == 'visualization_agent':
                    visualization_paths = result
                    message = {'analysis_results': self.analysis_results, 'visualization_paths': visualization_paths}
                else:
                    message = 'data/iris/iris.csv'  # Use the actual dataset path for all analysis agents
                    
            # Get next agent
            next_agent_name = response.get('next_agent')
            if not next_agent_name:
                break
                
            current_agent = next(
                (agent for agent in self.agents if agent.name == next_agent_name),
                None
            )
            if not current_agent:
                break

def setup_agent_system():
    agents_dict = create_agents()
    
    agent_system = AgentSystem(
        agents=list(agents_dict.values()),
        llm_config=llm_config,
        system_message=ORCHESTRATOR_MSG,
        max_rounds=50
    )
    return agent_system

def process_dataset(url: str):
    '''Main function to initiate the data analysis process'''
    agent_system = setup_agent_system()
    agent_system.start(
        initial_message=url,
        starting_agent='user_proxy'
    )

if __name__ == '__main__':
    dataset_url = 'https://huggingface.co/datasets/scikit-learn/iris'
    process_dataset(dataset_url)
