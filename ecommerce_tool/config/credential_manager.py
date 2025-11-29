# config/credential_manager.py
import keyring
import logging
from typing import Dict, Optional, List

class CredentialManager:
    def __init__(self):
        # Minimal CredentialManager implementation for tests.
        self.logger = logging.getLogger(self.__class__.__name__)
        self._store: Dict[str, Dict[str, str]] = {}

    def get_platform_credentials(self, platform_name: str) -> Dict[str, str]:
        """Return stored credentials for a platform (may be empty)."""
        return dict(self._store.get(platform_name, {}))

    def store_platform_credentials(self, platform_name: str, credentials: Dict[str, str]) -> None:
        """Store credentials in-memory (not persisted)."""
        self._store[platform_name] = dict(credentials)

    def clear_credentials(self, platform_name: str) -> None:
        self._store.pop(platform_name, None)