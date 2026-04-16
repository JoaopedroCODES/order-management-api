def test_order_detail_contract_returns_expected_shape(client, create_user, create_order, create_item, auth_headers):
    owner = create_user("Owner", "owner-detail-contract@example.com")
    order = create_order(owner, total_amount=50.0)
    create_item(order, quantity=2, flavor="Frango", unit_price=25.0)

    response = client.get(f"/orders/{order.id}", headers=auth_headers(owner))

    assert response.status_code == 200
    payload = response.json()
    assert set(payload.keys()) == {"id", "status", "user_id", "total_amount", "created_at", "items"}
    assert len(payload["items"]) == 1
    assert set(payload["items"][0].keys()) == {"id", "quantity", "flavor", "size", "unit_price"}


def test_order_detail_contract_returns_404_for_missing_order(client, create_user, auth_headers):
    owner = create_user("Owner", "owner-missing-contract@example.com")

    response = client.get("/orders/9999", headers=auth_headers(owner))

    assert response.status_code == 404
    assert response.json()["detail"] == "Pedido não encontrado."
