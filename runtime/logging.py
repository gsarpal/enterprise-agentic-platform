from dataclasses import dataclass
from pathlib import Path
import yaml

@dataclass
class LoggingConfig:
    path: Path
    file_prefix: str
    level: str
    format: str


def load_logging_config() -> LoggingConfig:

    file_path = (
        Path(__file__).parent.parent / "configuration" / "platform.yaml"
    )

    with open(file_path, "r") as f:
        config = yaml.safe_load(f)

    return LoggingConfig(
        path=Path(config["log"]["path"]),
        file_prefix=config["log"]["file_prefix"],
        level=config["log"]["level"],
        format=config["log"]["format"]
    )