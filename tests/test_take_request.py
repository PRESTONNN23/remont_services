import threading
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

results = []

def take_request(master_id):
    r = client.post(f"/take/1/{master_id}")
    results.append(r.status_code)

def test_race_condition():
    t1 = threading.Thread(target=take_request, args=(2,))
    t2 = threading.Thread(target=take_request, args=(3,))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    assert 200 in results
    assert 409 in results  # один успешен, второй конфликт