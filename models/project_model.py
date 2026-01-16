from typing import List, Dict, Optional
from datetime import datetime
from pydantic import BaseModel, Field


# --------------------------------------------------
# CORE PROJECT MODELS
# --------------------------------------------------

class FeatureModel(BaseModel):
    name: str
    description: Optional[str] = None


class PageModel(BaseModel):
    name: str
    route: str
    protected: bool = False


class ApiEndpointModel(BaseModel):
    name: str
    method: str
    path: str
    protected: bool = False


class DatabaseFieldModel(BaseModel):
    type: str
    required: bool = False
    unique: bool = False
    default: Optional[str] = None


class DatabaseModel(BaseModel):
    name: str
    fields: Dict[str, DatabaseFieldModel]


# --------------------------------------------------
# MAIN PROJECT MODEL
# --------------------------------------------------

class ProjectModel(BaseModel):
    """
    Central project representation used across the system
    """

    # Basic info
    project_id: Optional[str] = None
    project_name: str
    description: Optional[str] = None
    tech_stack: List[str] = Field(default_factory=lambda: ["MERN"])

    # Architecture
    features: List[FeatureModel] = Field(default_factory=list)
    pages: List[PageModel] = Field(default_factory=list)
    apis: List[ApiEndpointModel] = Field(default_factory=list)
    database_models: List[DatabaseModel] = Field(default_factory=list)

    # Folder & files
    folder_structure: Dict[str, dict] = Field(default_factory=dict)
    env_variables: Dict[str, str] = Field(default_factory=dict)

    # Runtime metadata
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None
    project_path: Optional[str] = None

    # Build & validation
    build_status: str = "pending"  # pending | building | completed | failed
    errors: List[str] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)

    # URLs
    frontend_url: Optional[str] = "http://127.0.0.1:3000"
    backend_url: Optional[str] = "http://127.0.0.1:5000"

    # --------------------------------------------------
    # HELPERS
    # --------------------------------------------------

    def mark_building(self):
        self.build_status = "building"
        self.updated_at = datetime.utcnow()

    def mark_completed(self):
        self.build_status = "completed"
        self.updated_at = datetime.utcnow()

    def mark_failed(self, error: str):
        self.build_status = "failed"
        self.errors.append(error)
        self.updated_at = datetime.utcnow()

    def add_error(self, error: str):
        self.errors.append(error)
        self.updated_at = datetime.utcnow()

    def add_warning(self, warning: str):
        self.warnings.append(warning)
        self.updated_at = datetime.utcnow()

    def to_summary(self) -> dict:
        """
        Lightweight summary for frontend / API response
        """
        return {
            "project_name": self.project_name,
            "status": self.build_status,
            "features": [f.name for f in self.features],
            "pages": [p.route for p in self.pages],
            "frontend_url": self.frontend_url,
            "backend_url": self.backend_url,
            "created_at": self.created_at.isoformat()
        }
