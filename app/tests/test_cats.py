import pytest

@pytest.mark.order(1)
def test_create_cat(client):
    response = client.post("/api/v1/cats/", json={
        "name": "Whiskers",
        "years_experience": 3,
        "breed": "Siamese",
        "salary": 500
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Whiskers"
    assert data["years_experience"] == 3

@pytest.mark.order(2)
def test_list_cats(client):
    response = client.get("/api/v1/cats/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1

@pytest.mark.order(3)
def test_get_single_cat(client):
    response = client.get("/api/v1/cats/3")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 3

@pytest.mark.order(4)
def test_update_cat_salary(client):
    response = client.patch("/api/v1/cats/3", json={"salary": 600})
    assert response.status_code == 200
    data = response.json()
    assert data["salary"] == 600

