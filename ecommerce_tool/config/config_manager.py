# config/config_manager.py
import os
import json
import logging
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional

class ConfigManager:
    def __init__(self, config_dir: Optional[str] = None):
        # Minimal, robust ConfigManager used by tests.
        self.logger = logging.getLogger(self.__class__.__name__)
        # Determine config directory (default to this package folder)
        base_dir = Path(config_dir) if config_dir else Path(__file__).resolve().parent
        base_dir.mkdir(parents=True, exist_ok=True)
        self.config_path = base_dir / "config.json"

        # Default settings
        self._data: Dict[str, Any] = {
            "output_directory": str(base_dir / "output"),
            "days_back_to_fetch": 1,
            "enabled_platforms": {
                "etsy": False,
                "woocommerce": False,
                "ebay": False,
                "amazon": False,
            },
            "etsy_settings": {"shop_id": None},
            "woocommerce_settings": {"site_url": None},
        }

        # Load existing config if present
        if self.config_path.exists():
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        self._data.update(data)
            except Exception as e:
                self.logger.warning(f"Failed to load config file: {e}")

    def get_setting(self, key: str, default: Any = None) -> Any:
        """Get a setting using dot notation for nested keys."""
        parts = key.split('.') if key else []
        cur = self._data
        for p in parts:
            if isinstance(cur, dict) and p in cur:
                cur = cur[p]
            else:
                return default
        return cur

    def get_platform_status(self, platform_name: str) -> bool:
        return bool(self._data.get("enabled_platforms", {}).get(platform_name, False))

    def set_platform_status(self, platform_name: str, status: bool) -> None:
        self._data.setdefault("enabled_platforms", {})[platform_name] = bool(status)
        try:
            self._save()
        except Exception:
            # Non-fatal for tests
            pass

    def _save(self) -> None:
        try:
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(self._data, f, indent=2, default=str)
        except Exception as e:
            self.logger.warning(f"Failed to save config file: {e}")