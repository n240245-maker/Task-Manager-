def test_register_user(client):
    responce = client.post(
        "/auth/register",
        json={
            "username":"testuser",
            "email" : "testuser@example.com",
            "password" : "testpassword123",
        },
    )
    assert responce.status_code == 201
    
    data = responce.json()
    
    assert data["username"] == "testuser"
    assert data["email"] == "testuser@example.com"
    assert "password_hash" not in data
    assert "password" not in data


def test_register_duplicate_email(client):
    # First registration
    client.post(
        "/auth/register",
        json={
            "username": "firstuser",
            "email": "duplicate@example.com",
            "password": "password123",
        },
    )

    # Second registration with the same email
    response = client.post(
        "/auth/register",
        json={
            "username": "seconduser",
            "email": "duplicate@example.com",
            "password": "password456",
        },
    )

    assert response.status_code == 409   
    

def test_login_user(client):
    # First, register a user
    client.post(
        "/auth/register",
        json={
            "username": "loginuser",
            "email": "loginuser@example.com",
            "password": "password123",
        },
    )

    # Now, log in with the same credentials
    response = client.post(
        "/auth/login",
        json={
            "username": "loginuser",
            "password": "password123",
        },
    )
    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"
    


def test_login_wrong_password(client):
    # Register a user
    client.post(
        "/auth/register",
        json={
            "username": "wrongpassuser",
            "email": "wrongpass@example.com",
            "password": "correctpassword123",
        },
    )

    # Try logging in with the wrong password
    response = client.post(
        "/auth/login",
        json={
            "username": "wrongpassuser",
            "password": "incorrectpassword",
        },
    )

    assert response.status_code == 401


def test_login_nonexistent_user(client):
    response = client.post(
        "/auth/login",
        json={
            "username": "unknownuser",
            "password": "password123",
        },
    )

    assert response.status_code == 401

def test_get_tasks_without_token(client):
    response = client.get("/tasks/")

    assert response.status_code == 401