from datetime import datetime, timezone


def test_list_orders_contract_returns_paginated_shape(client, create_user, create_order, auth_headers):
    admin = create_user("Admin", "admin@example.com", admin=True)
    create_order(
        admin,
        status="PENDENTE",
        total_amount=45.5,
        created_at=datetime(2026, 4, 10, 12, 0, tzinfo=timezone.utc),
    )

    response = client.get("/orders", headers=auth_headers(admin))

    assert response.status_code == 200
    payload = response.json()
    assert set(payload.keys()) == {"items", "page", "page_size", "total_items", "total_pages"}
    assert payload["page"] == 1
    assert payload["page_size"] == 10
    assert payload["total_items"] == 1
    assert payload["total_pages"] == 1
    assert len(payload["items"]) == 1
    assert set(payload["items"][0].keys()) == {"id", "status", "user_id", "total_amount", "created_at"}


def test_list_orders_contract_rejects_invalid_filters(client, create_user, auth_headers):
    admin = create_user("Admin", "admin-filter@example.com", admin=True)

    response = client.get("/orders?status=INVALIDO", headers=auth_headers(admin))

    assert response.status_code == 422
    assert response.json()["detail"] == "Status de pedido inválido."
