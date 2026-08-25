from abc import ABC, abstractmethod
from runtime.llm_config import LLMConfig
import logging

class LLMClient(ABC):

    @abstractmethod

    def generate(self, llm_context: dict, llm_config: LLMConfig, logger: logging.Logger):
        pass