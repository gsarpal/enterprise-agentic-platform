from dataclasses import dataclass

@dataclass
class AgentContext:
    agent_name: list
    agent_config: dict
    agent_prompt: dict

    platform_guardrails: dict
    application_policy: dict
    workflow_policy: dict

    workflow_context: dict