from runtime.payload_config import ExecutionRequest
from dataclasses import dataclass
from runtime.settings import LoggingConfig

@dataclass
class ExecutionContext:
    request: ExecutionRequest
    logging_config: LoggingConfig