from collections.abc import Iterator
from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

import src.app as app_module


BASE_ACTIVITIES = deepcopy(app_module.activities)


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    monkeypatch.setattr(app_module, "activities", deepcopy(BASE_ACTIVITIES))
    with TestClient(app_module.app) as test_client:
        yield test_client


def test_signup_adds_student_to_activity(client: TestClient):
    email = "student@mergington.edu"

    response = client.post(
        "/activities/Basketball%20Club/signup",
        params={"email": email},
    )

    assert response.status_code == 200
    assert response.json() == {
        "message": f"Signed up {email} for Basketball Club"
    }
    participants = client.get("/activities").json()["Basketball Club"]["participants"]
    assert email in participants
