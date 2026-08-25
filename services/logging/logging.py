import logging
from runtime.execution_context import ExecutionContext
from datetime import datetime
from pathlib import Path

class LoggingService:
    def __init__(self, request:ExecutionContext):
        self.request = request

    def setup_logging(self):
        log_file_name = f"{self.request.logging_config.file_prefix}_{self.request.request.request_id}_{self.request.request.app_name}_\
            {self.request.request.app_version}_{self.request.request.workflow_name}\
                {datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"

        self.request.logging_config.path.mkdir(parents=True, exist_ok=True)
        log_file_path=Path(self.request.logging_config.path) / Path(log_file_name)

        # Setup logger
        logger=logging.getLogger(str(log_file_path))
        logger.setLevel(self.request.logging_config.level)

        # Create a file handler and set the formatter
        file_handler=logging.FileHandler(log_file_path) 
        formatter=logging.Formatter(self.request.logging_config.format)
        file_handler.setFormatter(formatter)

        # Add the file handler to the logger
        logger.addHandler(file_handler)

        return logger