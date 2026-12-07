from app.models import OrderRequest
from app.repository import InMemoryOrderRepository
from app.service import OrderService


def test_calculate_total() -> None:
    service = OrderService(InMemoryOrderRepository())
    request = OrderRequest(
        customer_name="Anu",
        items=[
            {"name": "Notebook", "quantity": 2, "unit_price": 50},
            {"name": "Pen", "quantity": 1, "unit_price": 20},
        ],
    )
    assert service.calculate_total(request.items) == 120.0


def test_saved_order_can_be_listed() -> None:
    service = OrderService(InMemoryOrderRepository())
    request = OrderRequest(customer_name="Anu", items=[{"name": "Pen", "quantity": 1, "unit_price": 20}])
    created = service.create_order(request)
    assert service.list_orders() == [created]


def test_order_ids_remain_sequential() -> None:
    service = OrderService(InMemoryOrderRepository())
    request = OrderRequest(customer_name="Anu", items=[{"name": "Pen", "quantity": 1, "unit_price": 1}])
    assert service.create_order(request).order_id == 1
    assert service.create_order(request).order_id == 2
