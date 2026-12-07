# CommerceHub

An order-management API combining the two CommerceHub architecture exercises:
**layered architecture** and **SOLID principles with the repository pattern**.
The second stage builds on the first, preserving the order API while introducing
an abstract repository and dependency injection.

> This is a backend learning project, not a complete online store. Orders are stored
> in memory and disappear when the server restarts. There is no authentication,
> database, payment processing, or storefront.

## Running application

The screenshot shows the real FastAPI interactive documentation for the running API:

![CommerceHub interactive API documentation](docs/screenshots/api-docs.png)

## Project stages

| Stage | Focus | Outcome |
| --- | --- | --- |
| Hands-on 1 | Layered architecture | Built the order API with separate API, service, model, and in-memory repository layers. |
| Hands-on 2 | SOLID and design patterns | Refactored the repository behind a protocol and added dependency injection while preserving the order API. |

This repository contains the combined final implementation of both stages.

## Features

- Create an order containing one or more items.
- Calculate the total from each item's quantity and unit price.
- Assign sequential order IDs and list orders created in the running process.
- Validate positive quantities, non-negative prices, and non-empty item lists.
- Use a repository protocol and FastAPI dependency injection to keep the service
  independent of the in-memory storage implementation.
- Explore and test endpoints in the interactive OpenAPI documentation.

## Architecture

```mermaid
flowchart LR
    Client["API client / Swagger UI"] --> Routes["FastAPI routes<br/>HTTP and validation"]
    Routes --> Service["OrderService<br/>business rules and totals"]
    Service --> Protocol["OrderRepository protocol"]
    Protocol -. implemented by .-> Memory["InMemoryOrderRepository<br/>IDs and storage"]
    Routes --> Models["Pydantic request and response models"]
    Service --> Models
```

| Layer | Responsibility |
| --- | --- |
| API | Accept HTTP requests, validate data, and return responses. |
| Service | Calculate order totals and coordinate order creation. |
| Repository | Assign IDs, save orders, and return stored orders. |
| Models | Define request and response shapes and validation rules. |

`OrderService` depends on the `OrderRepository` protocol rather than the concrete
in-memory class (dependency inversion). FastAPI supplies the service through
`Depends`; the current application shares one repository instance for the lifetime
of the process. Replacing it with a persistent repository requires an implementation
of the protocol and changes to the dependency wiring.

## Requirements

- Python 3.10 or newer
- pip

## Setup and run

From the project directory, create and activate a virtual environment.

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies and start the API:

```bash
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000/docs> for Swagger UI or
<http://127.0.0.1:8000/redoc> for ReDoc. If port 8000 is in use, choose another:

```bash
python -m uvicorn app.main:app --reload --port 8001
```

## API

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/health` | Check that the service is running. |
| `POST` | `/orders` | Create an order and calculate its total; returns `201`. |
| `GET` | `/orders` | List the orders in the current process. |

### Create an order

```bash
curl -X POST http://127.0.0.1:8000/orders \
  -H "Content-Type: application/json" \
  -d '{"customer_name":"Alex","items":[{"name":"Notebook","quantity":2,"unit_price":50},{"name":"Pen","quantity":1,"unit_price":20}]}'
```

Example response:

```json
{
  "customer_name": "Alex",
  "items": [
    {"name": "Notebook", "quantity": 2, "unit_price": 50.0},
    {"name": "Pen", "quantity": 1, "unit_price": 20.0}
  ],
  "order_id": 1,
  "total": 120.0
}
```

The first order in a fresh process receives ID 1. Check orders and health with:

```bash
curl http://127.0.0.1:8000/orders
curl http://127.0.0.1:8000/health
```

Invalid input, such as a zero quantity, negative price, or empty item list, returns
`422 Unprocessable Entity`. Open `/docs` and use **Try it out** to run requests from
the browser.

## Tests

```bash
python -m pytest -q
```

The tests cover the API, validation, total calculation, saving/listing, and sequential
IDs. They use in-memory storage, not a production database.

## Project structure

```text
app/
  main.py              FastAPI routes and dependency wiring
  models.py            Pydantic order models
  service.py           Order business logic
  repository.py        Repository protocol and in-memory implementation
tests/
  test_api.py          HTTP behavior and validation
  test_service.py      Service and repository behavior
docs/screenshots/      Screenshot of the running API documentation
requirements.txt       Python dependencies
```

## Limitations

Data is process-local and is lost on restart; running multiple workers produces
separate inventories. Prices are floating-point values rounded to two decimal places,
which is not suitable for production financial calculations. The project is intended
for learning and does not include production security, persistent storage, or a
frontend. Swagger UI is generated by FastAPI rather than a custom storefront.
