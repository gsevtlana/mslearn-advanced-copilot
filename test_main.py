from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]
    def test_monthly_average_spain_madrid_january():
        response = client.get("/countries/Spain/Madrid/January")
        assert response.status_code == 200
        # Check that the response is a number or dict, depending on your data structure
        # For example, if the value is a float:
        assert isinstance(response.json(), (int, float, dict))