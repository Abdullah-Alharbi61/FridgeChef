from fastapi import APIRouter


router = APIRouter(
    prefix="/inventory",
    tags=["inventory"]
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
    return {"message": f'Update {id}'}

@router.delete("/{id}")
def delete_inventory_item(id):
    """TODO"""
    return {"message": f'Delete {id}'}

@router.post("/detect")
def detect_items():
    """TODO"""
    return {"message": "Call ML detection model function"}