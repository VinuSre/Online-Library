from backend import app

def test_index_route():
    client = app.test_client()
    resp = client.get("/media")
    assert resp.status_code == 200