from pydantic import BaseModel, Field


class DetectedIngredient(BaseModel):
    name: str = Field(..., description="Canonical ingredient name")
    confidence: float = Field(..., ge=0.0, le=1.0)


class IngredientDetectionResponse(BaseModel):
    items: list[DetectedIngredient]
    model: str
