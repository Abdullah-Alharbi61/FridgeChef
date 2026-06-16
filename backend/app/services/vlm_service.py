from fastapi import UploadFile

from app.schemas.inventory import DetectedIngredient, IngredientDetectionResponse


async def detect_ingredients_from_image(image: UploadFile) -> IngredientDetectionResponse:
    """
    Initial VLM detection service placeholder.

    This keeps the API contract ready for a real VLM backend such as Qwen/OpenRouter.
    The real implementation should send the image bytes to a VLM and normalize the
    returned ingredient names.
    """
    await image.read()

    return IngredientDetectionResponse(
        model="placeholder-vlm",
        items=[
            DetectedIngredient(name="unknown ingredient", confidence=0.0),
        ],
    )
