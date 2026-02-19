def test_list_posts_returns_seed_data(client):
    response = client.get("/posts")

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 2


def test_get_post_returns_detail(client):
    response = client.get("/posts/1")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data
    assert "body" in data


def test_get_post_unknown_returns_404(client):
    response = client.get("/posts/9999")

    assert response.status_code == 404


def test_create_post_returns_201_and_increments_list(client):
    before = client.get("/posts").json()
    payload = {"title": "Novo post", "body": "Conteudo de teste"}

    response = client.post("/posts", json=payload)

    assert response.status_code == 201
    created = response.json()
    assert created["title"] == payload["title"]
    assert created["body"] == payload["body"]
    assert created["id"] == max(post["id"] for post in before) + 1

    after = client.get("/posts").json()
    assert len(after) == len(before) + 1


def test_create_post_invalid_payload_returns_422(client):
    response = client.post("/posts", json={"title": "Sem body"})

    assert response.status_code == 422
