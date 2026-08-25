from pydantic import BaseModel
class ExecutionRequest(BaseModel):
    request_id: str
    app_name: str
    app_version: str
    workflow_name: str

