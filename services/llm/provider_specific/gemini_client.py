import os
import logging

from google import genai
from google.genai import types

from runtime.llm_config import LLMConfig
from services.llm.llm_client import LLMClient


class GeminiClient(LLMClient):

    def __init__(self):
        #api_key = os.getenv("GEMINI_API_KEY")
        api_key = "AIzaSyBw8ndYmS56yU5XE4peL1GXJHJ4fKbshyw"

        if not api_key:
            raise ValueError("GEMINI_API_KEY is not configured")

        self.client = genai.Client(api_key=api_key)

    def generate(
        self,
        llm_context: dict,
        llm_config: LLMConfig,
        logger: logging.Logger
    ) -> dict:

        system_instruction = self._build_system_instruction(
            llm_context["system_instruction"]
        )
        if system_instruction is None:
            logger.error("System Instruction failed to generate.")
        else:
            logger.info("System instruction genertated successfully.")

        input_data = llm_context["input_data"]

        response = self.client.models.generate_content(
            model=llm_config.model,
            contents=input_data,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=llm_config.inference.get("temperature"),
                max_output_tokens=llm_config.inference.get("max_tokens"),
                top_p=llm_config.inference.get("top_p")
            )
        )

        if response is not None:
            logger.info("LLM Response has been generated successfully.")
        else:
            logger.error
            ("LLM response failed to generate response.")

        return {
            "text": response.text,
            "raw_response": response
        }

    def _build_system_instruction(self, system_context: dict) -> str:

        return f"""
        
        Agent Instructions:
        {system_context["agent_prompt"]}

        Agent Configuration:
        {system_context["agent_config"]}

        Platform Guardrails:
        {system_context["platform_guardrails"]}

        Application Policy:
        {system_context["application_policy"]}

        Workflow Policy:
        {system_context["workflow_policy"]}
        
        """