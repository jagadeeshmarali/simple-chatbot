import yaml
from pathlib import Path
from pydantic import BaseModel, Field
from typing import Optional


class ModelConfig(BaseModel):
    name: str = Field(description="Model name")
    provider: str = Field(description="Model provider")
    temperature: float = Field(ge=0.0, le=2.0, description="Model temperature")
    max_tokens: int = Field(gt=0, description="Maximum tokens for response")


class Config(BaseModel):
    model: ModelConfig


def load_config(config_path: str = "config.yaml") -> Config:
    """Load configuration from YAML file with Pydantic validation"""
    config_file = Path(config_path)
    
    if config_file.exists():
        try:
            with open(config_file, "r") as file:
                yaml_data = yaml.safe_load(file)
            return Config(**yaml_data)
        except Exception as e:
            print(f"Error loading config from {config_path}: {e}")
            raise
    else:
        raise FileNotFoundError(f"Config file {config_path} not found") 