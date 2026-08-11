from runtime.execution_context import ExecutionContext
from pathlib import Path
import yaml
from services.configuration.configuration_validator import ConfigurationValidator

class AgentContextCreation:
    def __init__(self, execution_context: ExecutionContext):
        self.execution_context = execution_context
        self.config_validator = ConfigurationValidator(self.execution_context)



     def _read_agent_config(self):
        agent_names=[step["agent"] for step in self.config_validator["workflow"]["steps"]]        
         
    def _read_agent_context(self, agent_list: list):
        agent_config = {}
        agent_policy = {}
        for agent in agent_list:
            file_config=Path(__file__).parent.parent / "configuration" / "agents" / agent / \
                config/f"{agent}_config.yaml"
            file_prompt=Path(__file__).parent.parent / "configuration" / "agents" / agent / \
                prompt/f"{agent}.txt"
            with open(file_config, "r") as f:
                agent_config[agent] = yaml.safe_load(f)
            with open(file_prompt, "r") as f:
                agent_policy[agent] = f.read()

            return agent_config, agent_policy

    def create_agent_context(
        self,
        agent_name: str,
        workflow_context: dict
    ) -> AgentContext:

        agent_list = self._read_agent_config()

        agent_configs, agent_prompts = (
            self._read_agent_context(agent_list)
        )

        return AgentContext(
            agent_name=agent_name,
            agent_config=agent_configs[agent_name],
            agent_prompt=agent_prompts[agent_name],
            platform_guardrails=self.configuration["platform"]["guardrails"],
            application_policy=self.configuration["application_policy"]["policy"],
            workflow_policy=self.configuration["workflow_policy"]["policy"],
            workflow_context=workflow_context
        )        