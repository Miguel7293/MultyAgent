from pydantic import BaseModel
from typing import List, Optional

class Point(BaseModel):
    x: float
    y: float

class DesignInput(BaseModel):
    target_audience: str
    plot_type: str
    plot_location: str
    family_size: int
    design_preferences: str
    architectural_style: str

    # 🔹 Compatibilidad hacia atrás
    x: Optional[float] = None
    y: Optional[float] = None

    # 🔹 Forma correcta
    polygon: Optional[List[Point]] = None


class DesignOutput(BaseModel):
    summary: str
    key_features: List[str]
    recommended_next_steps: List[str]
