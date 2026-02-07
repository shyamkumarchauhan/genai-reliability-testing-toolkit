FILE genai_reliability/config/config.py
```python
import json
import os
from typing import Any, Dict, Optional


class ConfigError(Exception):
    """Custom exception for configuration loading errors."""


class Config:
    """
    Configuration manager for GenAI reliability testing toolkit.

    Loads and provides access to configuration settings from JSON files
    or environment variables.

    Attributes:
        config_data: Internal dictionary storing configuration values.
    """

    def __init__(self, config_path: Optional[str] = None) -> None:
        """
        Initialize configuration by loading from the specified file path
        or from default environment variables.

        Args:
            config_path: Optional path to a JSON config file.
        """
        self.config_data: Dict[str, Any] = {}
        if config_path:
            self.load_from_file(config_path)
        else:
            self.load_from_env()

    def load_from_file(self, path: str) -> None:
        """
        Load configuration values from a JSON file.

        Args:
            path: File path to the JSON config file.

        Raises:
            ConfigError: If file is missing or JSON is invalid.
        """
        if not os.path.isfile(path):
            raise ConfigError(f"Configuration file not found: {path}")

        try:
            with open(path, "r", encoding="utf-8") as f:
                self.config_data = json.load(f)
        except json.JSONDecodeError as e:
            raise ConfigError(f"Invalid JSON in config file: {e}")

    def load_from_env(self, prefix: str = "GENAI_") -> None:
        """
        Load configuration values from environment variables.

        Args:
            prefix: Prefix to filter relevant environment variables.
        """
        env_vars = {k[len(prefix):]: v for k, v in os.environ.items() if k.startswith(prefix)}
        self.config_data = env_vars

    def get(self, key: str, default: Optional[Any] = None) -> Any:
        """
        Get a configuration value by key.

        Args:
            key: The configuration key.
            default: Value to return if key is missing.

        Returns:
            The configuration value or default if not found.
        """
        return self.config_data.get(key, default)

    def require(self, key: str) -> Any:
        """
        Get a mandatory configuration value by key.

        Args:
            key: The configuration key.

        Returns:
            The configuration value.

        Raises:
            ConfigError: If the key is missing.
        """
        if key not in self.config_data:
            raise ConfigError(f"Required configuration '{key}' is missing")
        return self.config_data[key]
```
