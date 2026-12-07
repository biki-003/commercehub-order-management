from app.models import OrderItem, OrderRequest, OrderResponse
from app.repository import OrderRepository


class OrderService:
    def __init__(self, repository: OrderRepository) -> None:
        self.repository = repository

    @staticmethod
    def calculate_total(items: list[OrderItem]) -> float:
        return round(sum(item.quantity * item.unit_price for item in items), 2)

    def create_order(self, request: OrderRequest) -> OrderResponse:
        return self.repository.save(
            OrderResponse(
                order_id=0,
                customer_name=request.customer_name,
                items=request.items,
                total=self.calculate_total(request.items),
            )
        )

    def list_orders(self) -> list[OrderResponse]:
        return self.repository.list_all()
