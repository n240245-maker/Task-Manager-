
def get_auth_headers(client):
    client.post(
        "/auth/register",
        json={
            "username": "taskuser",
            "email": "taskuser@example.com",
            "password": "password123",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "username": "taskuser",
            "password": "password123",
        },
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}

def get_second_user_headers(client):
    client.post(
        "/auth/register",
        json={
            "username": "seconduser",
            "email": "seconduser@example.com",
            "password": "password123",
        },
    )

    response = client.post(
        "/auth/login",
        json={
            "username": "seconduser",
            "password": "password123",
        },
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}

def test_create_task(client):
    headers = get_auth_headers(client)

    response = client.post(
        "/tasks/",
        headers=headers,
        json={
            "title": "Learn pytest",
            "description": "Practice API testing",
            "completed": False,
        },
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn pytest"


def test_get_all_tasks(client):
    headers = get_auth_headers(client)

    client.post(
        "/tasks/",
        headers=headers,
        json={
            "title": "Learn FastAPI",
            "description": "Practice CRUD",
            "completed": False,
        },
    )

    response = client.get("/tasks/", headers=headers)

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Learn FastAPI"

def test_get_single_task(client):
    headers = get_auth_headers(client)

    create_response = client.post(
        "/tasks/",
        headers=headers,
        json={
            "title": "Learn SQLAlchemy",
            "description": "Practice ORM",
            "completed": False,
        },
    )

    task_id = create_response.json()["id"]

    response = client.get(
        f"/tasks/{task_id}",
        headers=headers,
    )

    assert response.status_code == 200
    assert response.json()["id"] == task_id
    assert response.json()["title"] == "Learn SQLAlchemy"


def test_update_task(client):
    headers = get_auth_headers(client)

    create_response = client.post(
        "/tasks/",
        headers=headers,
        json={
            "title": "Old title",
            "description": "Old description",
            "completed": False,
        },
    )

    task_id = create_response.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        headers=headers,
        json={
            "title": "Updated title",
            "completed": True,
        },
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated title"
    assert response.json()["completed"] is True


def test_delete_task(client):
    headers = get_auth_headers(client)

    create_response = client.post(
        "/tasks/",
        headers=headers,
        json={
            "title": "Task to delete",
            "description": "Testing delete endpoint",
            "completed": False,
        },
    )

    task_id = create_response.json()["id"]

    response = client.delete(
        f"/tasks/{task_id}",
        headers=headers,
    )

    assert response.status_code == 204

    # Verify the task no longer exists
    get_response = client.get(
        f"/tasks/{task_id}",
        headers=headers,
    )

    assert get_response.status_code == 404



def test_user_cannot_access_another_users_task(client):
    user_a_headers = get_auth_headers(client)
    user_b_headers = get_second_user_headers(client)

    # User A creates a task
    create_response = client.post(
        "/tasks/",
        headers=user_a_headers,
        json={
            "title": "Private task",
            "description": "Belongs to User A",
            "completed": False,
        },
    )

    task_id = create_response.json()["id"]

    # User B tries to access User A's task
    response = client.get(
        f"/tasks/{task_id}",
        headers=user_b_headers,
    )

    assert response.status_code == 404