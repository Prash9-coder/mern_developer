import os
from pathlib import Path

class Settings:
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    
    HF_TOKEN: str = os.getenv("HF_TOKEN", "")
    
    ANALYZER_MODEL: str = "microsoft/DialoGPT-medium"
    CODE_GEN_MODEL: str = "Salesforce/codegen-350M-mono"
    REVIEWER_MODEL: str = "microsoft/DialoGPT-medium"
    
    BASE_DIR: Path = Path(__file__).parent.parent
    GENERATED_PROJECTS_DIR: Path = BASE_DIR / "generated_projects"
    WORKSPACE_DIR: Path = BASE_DIR / "workspace"
    
    def ensure_directories(self):
        self.GENERATED_PROJECTS_DIR.mkdir(parents=True, exist_ok=True)
        self.WORKSPACE_DIR.mkdir(parents=True, exist_ok=True)

settings = Settings()
