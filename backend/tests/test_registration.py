def test_registration_success(client):
    r=client.post("/api/register",json={"login":"student_01","password":"StrongPass1!"})
    assert r.status_code==201
    assert r.json()["user"]["clearance"]=="internal"
    assert "password_hash" not in r.text and "password" not in r.json()
def test_duplicate_login(client):
    data={"login":"student_01","password":"StrongPass1!"}
    assert client.post("/api/register",json=data).status_code==201
    assert client.post("/api/register",json=data).status_code==409
def test_weak_password(client):
    assert client.post("/api/register",json={"login":"student_02","password":"weak"}).status_code==422
