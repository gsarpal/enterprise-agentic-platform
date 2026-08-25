from runtime.llm_config import LLMConfig
from services.llm.provider_specific.gemini_client import GeminiClient
import logging

class LLMService:
    def __init__(self, common_context: dict, agent_specific_context: dict, \
                 consumes: list, produces: list, logger: logging.Logger):
        self.agent_specific_context = agent_specific_context
        self.common_context=common_context
        self.consumes=consumes
        self.produces=produces
        self.logger = logger
    

    def _prepare_llm_context(self):
        return{
            "system_instruction":{
                "agent_prompt":self.agent_specific_context["agent_prompt"],
                "agent_config":self.agent_specific_context["agent_config"],
                "platform_guardrails":self.common_context["platform_guardrails"],
                "application_policy":self.common_context["application_policy"],
                "workflow_policy":self.common_context["workflow_policy"],
                "workflow_config":self.common_context["workflow_config"]
            },

            "input_data":self.consumes,

            "produces":self.produces   
            }

    def _prepare_llm_config(self):
        llm_config=LLMConfig(**llm_configuration["llm"])


    def llm_call(self) -> dict:

        try:
            llm_context = self._prepare_llm_context()
        except:
            self.logger.error("LLM Context failed to prepare.")
            raise ValueError("LLM Context failed to prepare") 
        try:
            llm_config = self._prepare_llm_config()
        except:
            self.logger.error("LLM config failed to prepare.")
            raise ValueError("LLM config failed to prepare")             

        if llm_config["provider"] == 'gemini':
            client=GeminiClient()
        else:
            raise ValueError(
                f"Unsupported LLM Provider : {llm_config['provider']}"
            )
        try:
            response = client.generate(llm_context,llm_config, self.logger)
        except:
            self.logger.error("LLM response successfully generated")