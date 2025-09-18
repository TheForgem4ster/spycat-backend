import pytest

@pytest.mark.order(1)
def test_create_mission(client):
    response = client.post("/api/v1/missions/", json={
        "cat_id": None,
        "targets": [
            {"name": "Target 1", "country": "USA", "notes": "", "completed": False},
            {"name": "Target 2", "country": "Canada", "notes": "", "completed": False}
        ]
    })
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert len(data["targets"]) == 2

@pytest.mark.order(2)
def test_list_missions(client):
    response = client.get("/api/v1/missions/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

@pytest.mark.order(3)
def test_get_single_mission(client):
    response = client.get("/api/v1/missions/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1

@pytest.mark.order(4)
def test_update_target_notes(client):
    response = client.patch("/api/v1/missions/targets/1", json={"notes": "Initial observation"})
    assert response.status_code == 200
    data = response.json()
    assert data["notes"] == "Initial observation"

@pytest.mark.order(5)
def test_delete_mission(client):
    response = client.delete("/api/v1/missions/1")
    assert response.status_code == 400
