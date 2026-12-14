def test_register_login_and_profile(client):
    reg_response = client.post("/auth/register", json={
        "email": "student@college.ru",
        "password": "password123",
        "first_name": "Алексей",
        "last_name": "Смирнов",
        "favorite_genre_id": 1
    })
    assert reg_response.status_code == 201
    assert "access_token" in reg_response.json()

    login_response = client.post("/auth/login", json={
        "email": "student@college.ru",
        "password": "password123"
    })
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]

    unauth_resp = client.get("/users/me")
    assert unauth_resp.status_code in (401, 403)

    headers = {"Authorization": f"Bearer {token}"}
    me_resp = client.get("/users/me", headers=headers)
    assert me_resp.status_code == 200
    data = me_resp.json()
    assert data["email"] == "student@college.ru"
    assert "password" not in data
    assert "hashed_password" not in data
