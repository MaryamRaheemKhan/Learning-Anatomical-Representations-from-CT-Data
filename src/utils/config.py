from pathlib import Path
import yaml

def load_config(path: str = "configs/paths.yaml") -> dict:
    return yaml.safe_load(Path(path).read_text())
