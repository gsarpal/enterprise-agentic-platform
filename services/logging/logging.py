    import logging
    from runtime.payload_config import ExecutionRequest
    from datetime import datetime
    from pathlib import Path

    class LoggingService:
        def __init__(self, request:ExecutionRequest):
            self.request = request

        def setup_logging(self):
            log_file_name = Path(f"{self.request.logging_config.file_prefix}_{self.request.request_id}_{self.request.app_name}_\
                {self.request.app_version}_{self.request.workflow_name}\
                    {datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")

            self.request.logging_config.path.mkdir(parents=True, exist_ok=True)
            log_file_path=Path(self.request.logging_config.path) / log_file_name

            # Setup logger
            logger=logging.getLogger(log_file_path)
            logger.setLevel(self.request.logging_config.level)

            # Create a file handler and set the formatter
            file_handler=logging.FileHandler(log_file_path) 
            formatter=logging.Formatter(self.request.logging_config.format)
            file_handler.setFormatter(formatter)

            # Add the file handler to the logger
            logger.addHandler(file_handler)

            return logger

