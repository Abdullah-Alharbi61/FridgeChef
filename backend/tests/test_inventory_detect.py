from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_detect_inventory_items_accepts_image_upload():
    response = client.post(
        "/inventory/detect",
        files={"image": ("fridge.jpg", b"fake-image-data", "image/jpeg")},
    )

    assert response.status_code == 200
    data = response.json()

    assert data["model"] == "placeholder-vlm"
    assert "items" in data
    assert isinstance(data["items"], list)
    assert data["items"][0]["name"] == "unknown ingredient"
    assert data["items"][0]["confidence"] == 0.0
