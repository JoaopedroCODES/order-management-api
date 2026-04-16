def test_owner_can_view_order_detail(client, create_user, create_order, create_item, auth_headers):
    owner = create_user("Owner", "owner-detail@example.com")
    order = create_order(owner, total_amount=60.0)
    create_item(order, quantity=3, flavor="Portuguesa", unit_price=20.0)

    response = client.get(f"/orders/{order.id}", headers=auth_headers(owner))

    assert response.status_code == 200
    payload = response.json()
    assert payload["id"] == order.id
    assert payload["user_id"] == owner.id
    assert len(payload["items"]) == 1


def test_non_admin_cannot_view_other_users_order(client, create_user, create_order, auth_headers):
    owner = create_user("Owner", "owner-forbidden@example.com")
    intruder = create_user("Intruder", "intruder-forbidden@example.com")
    order = create_order(owner, total_amount=35.0)

    response = client.get(f"/orders/{order.id}", headers=auth_headers(intruder))

    assert response.status_code == 401
    assert "autorização" in response.json()["detail"]


def test_missing_order_returns_404(client, create_user, auth_headers):
    user = create_user("User", "user-missing@example.com")

    response = client.get("/orders/12345", headers=auth_headers(user))

    assert response.status_code == 404
    assert response.json()["detail"] == "Pedido não encontrado."
