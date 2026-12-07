from typing import Annotated

from fastapi import Depends, FastAPI, status

from app.models import OrderRequest, OrderResponse
from app.repository import InMemoryOrderRepository
from app.service import OrderService

app = FastAPI(title="CommerceHub Orders")
repository = InMemoryOrderRepository()


def get_order_service() -> OrderService:
    return OrderService(repository)


Service = Annotated[OrderService, Depends(get_order_service)]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/orders", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(order: OrderRequest, service: Service) -> OrderResponse:
    return service.create_order(order)


@app.get("/orders", response_model=list[OrderResponse])
def list_orders(service: Service) -> list[OrderResponse]:
    return service.list_orders()
