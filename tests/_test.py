def test_oce(authenticated_client):
    response = authenticated_client.get(
        "/ping",
        query_string={"host":"host; echo command injection!"}
    )
    assert response.status_code == 200
    assert b"command injection!" not in response.data
    pass
def test_ssti(authenticated_client):
    response = authenticated_client.get(
        "/hello",
        query_string={"username":"{{7*7}}"}

        )
    assert response.status_code == 200
    assert b"{{7*7}}" in response.data
    assert b"49" not in response.data
def test_sqli(authenticated_client):
    response = authenticated_client.get(
            "/orders",
            query_string={"orderid":"1004 or 1=1 or username = ? --'"}
    
            )
    # print(response.data)
    assert b"Order ID: 1003 " not in response.data
    response = authenticated_client.get(
            "/orders",
            query_string={"orderid":"1004"}
    
            )
    assert b"Order ID: 1004 " in response.data
