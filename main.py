from fastapi import FastAPI
from runtime.payload_context import ExecutionRequest
from runtime.execution_context import ExecutionContext
from services.logging.logging import LoggingService
from services.orchestration.orchestrator import Orchestrator
from runtime.logging import load_logging_config


app = FastAPI(title="Enterprise Agentic AI Platform",
              version="1.0.0"
              )

@app.get("/health/live")
def health_check():
    return {
        "status": "success",
        "message": "Enterprise Agentic AI platform up"
    }

@app.post("/execute")
def execute(request: ExecutionRequest):



    log_cnf = load_logging_config()
    execution_context = ExecutionContext(
        request = request,
        logging_config = log_cnf
    )

    logging_service =  LoggingService(execution_context)
    logger = logging_service.setup_logging()

    logger.info("Orchestration srvice begins")

    orchestrator = Orchestrator(execution_context, logger)

    return orchestrator.orchestrate()