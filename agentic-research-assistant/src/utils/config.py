from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    model_name: str = os.getenv("MODEL_NAME", "heuristic-agent")
    default_max_results: int = int(os.getenv("DEFAULT_MAX_RESULTS", "5"))
    request_timeout: int = int(os.getenv("REQUEST_TIMEOUT", "10"))


settings = Settings()
