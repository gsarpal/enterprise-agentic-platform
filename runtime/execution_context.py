from runtime.payload_context import ExecutionRequest
from dataclasses import dataclass
from runtime.logging import LoggingConfig

@dataclass
class ExecutionContext:
    request: ExecutionRequest
    logging_config: LoggingConfig