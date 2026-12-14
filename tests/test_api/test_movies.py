def test_favorites_workflow(client):
    res = client.post("/auth/register", json={
        "email": "fan@cinema.ru",
        "password": "password123",
        "first_name": "Мария",
        "last_name": "Иванова"
    })
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    add_res = client.post("/favorites/movies/1", headers=headers)
    assert add_res.status_code == 201

    favs_res = client.get("/users/me/favorites", headers=headers)
    assert favs_res.status_code == 200
    assert len(favs_res.json()) == 1
    assert favs_res.json()[0]["title"] == "Бойцовский клуб"

    del_res = client.delete("/favorites/movies/1", headers=headers)
    assert del_res.status_code == 200
