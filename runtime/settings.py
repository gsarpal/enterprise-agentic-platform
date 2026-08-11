from dataclasses import dataclass
import yaml
from pathlib import Path

file_path=Path(__file__).parent.parent / "configuration" / "platform.yaml"

with open(file_path, "r") as f:
    config=yaml.safe_load(f)

# Object to hold the configuration settings
@dataclass
class LoggingConfig:
    path:str
    file_prefix:str
    level:str
    format: str

logging_config=LoggingConfig(**config["log"])





