from dataclasses import dataclass

@dataclass
class LLMConfig:
    provider: str
    model: str
    inference: dict
    timeout_seconds: int
    retry: dict
