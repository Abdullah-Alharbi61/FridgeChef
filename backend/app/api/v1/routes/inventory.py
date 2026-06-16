from fastapi import APIRouter, File, UploadFile

from app.schemas.inventory import IngredientDetectionResponse
from app.services.vlm_service import detect_ingredients_from_image


router = APIRouter(
    prefix="/inventory",
    tags=["inventory"],
)


@router.get("")
def get_inventory():
    """TODO: Call get_inventory() from inventory service"""
    return {"message": "Get all items"}


@router.post("")
def create_inventory_item():
    """TODO"""
    return {"message": "Add item to inventory manually"}


@router.put("/{id}")
def update_inventory_item(id):
    """TODO"""
    return {"message": f"Update {id}"}


@router.delete("/{id}")
def delete_inventory_item(id):
    """TODO"""
    return {"message": f"Delete {id}"}


@router.post("/detect", response_model=IngredientDetectionResponse)
async def detect_items(image: UploadFile = File(...)):
    """Detect fridge ingredients from an uploaded image."""
    return await detect_ingredients_from_image(image)
