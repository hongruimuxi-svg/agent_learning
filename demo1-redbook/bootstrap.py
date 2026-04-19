import os
from pathlib import Path

import appdirs
from dotenv import load_dotenv


def prepare_runtime_environment() -> None:
    project_dir = Path(__file__).resolve().parent
    # Load local-only overrides without requiring secrets to live in tracked files.
    load_dotenv(project_dir / ".env.local", override=False)
    load_dotenv(project_dir / ".env", override=False)

    local_appdata = project_dir / ".localappdata"
    temp_dir = project_dir / ".tmp"

    local_appdata.mkdir(parents=True, exist_ok=True)
    temp_dir.mkdir(parents=True, exist_ok=True)

    os.environ["PYTHONIOENCODING"] = "utf-8"
    os.environ["PYTHONUTF8"] = "1"
    os.environ["LOCALAPPDATA"] = str(local_appdata)
    os.environ["TEMP"] = str(temp_dir)
    os.environ["TMP"] = str(temp_dir)
    os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
    os.environ["CREWAI_DISABLE_TRACKING"] = "true"
    os.environ["OTEL_SDK_DISABLED"] = "true"

    def _project_local_appdata(_: str) -> str:
        return str(local_appdata)

    appdirs._get_win_folder = _project_local_appdata
