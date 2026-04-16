from datetime import datetime, timezone


def test_admin_can_list_all_orders_with_filters(client, create_user, create_order, auth_headers):
    admin = create_user("Admin", "admin-list@example.com", admin=True)
    owner = create_user("Owner", "owner-list@example.com")
    create_order(owner, status="PENDENTE", total_amount=10.0, created_at=datetime(2026, 4, 10, 10, 0, tzinfo=timezone.utc))
    create_order(owner, status="FINALIZADO", total_amount=30.0, created_at=datetime(2026, 4, 11, 10, 0, tzinfo=timezone.utc))

    response = client.get(
        "/orders?status=FINALIZADO&start_date=2026-04-11&end_date=2026-04-11",
        headers=auth_headers(admin),
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["total_items"] == 1
    assert payload["items"][0]["status"] == "FINALIZADO"


def test_regular_user_only_sees_owned_orders(client, create_user, create_order, auth_headers):
    user = create_user("User", "user-scope@example.com")
    other = create_user("Other", "other-scope@example.com")
    own_order = create_order(user, total_amount=15.0)
    create_order(other, total_amount=20.0)

    response = client.get("/orders", headers=auth_headers(user))

    assert response.status_code == 200
    payload = response.json()
    assert payload["total_items"] == 1
    assert payload["items"][0]["id"] == own_order.id
    assert payload["items"][0]["user_id"] == user.id


def test_list_orders_supports_empty_pages_without_error(client, create_user, create_order, auth_headers):
    admin = create_user("Admin", "admin-empty@example.com", admin=True)
    owner = create_user("Owner", "owner-empty@example.com")
    create_order(owner, total_amount=12.0)

    response = client.get("/orders?page=3&page_size=1", headers=auth_headers(admin))

    assert response.status_code == 200
    payload = response.json()
    assert payload["items"] == []
    assert payload["total_items"] == 1
    assert payload["total_pages"] == 1


def test_list_orders_rejects_inconsistent_date_range(client, create_user, auth_headers):
    admin = create_user("Admin", "admin-date@example.com", admin=True)

    response = client.get(
        "/orders?start_date=2026-04-12&end_date=2026-04-10",
        headers=auth_headers(admin),
    )

    assert response.status_code == 422
    assert "start_date" in response.json()["detail"]
