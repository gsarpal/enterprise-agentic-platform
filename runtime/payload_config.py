from dataclasses import dataclass

@dataclass
class ExecutionRequest:
    request_id: str
    app_name: str
    app_version: str
    workflow_name: str
    input_data: dict

