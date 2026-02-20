# Python Microservices – Checkout System

## Overview

This project demonstrates a **Python microservices architecture** built with **FastAPI** to handle an e-commerce checkout workflow.

Each service is independently deployable, exposes RESTful APIs, and communicates via HTTP.  
The Checkout Service acts as an orchestrator, coordinating payments, inventory updates, and order creation.

---

## Architecture Overview

**Checkout Flow:**

1. Client sends a checkout request  
2. Checkout Service validates the payload  
3. Payment Service processes the payment  
4. Inventory Service deducts stock  
5. Orders Service creates the order  
6. Checkout Service returns the final response  

---

## Services

| Service | Responsibility | Port |
|-------|----------------|------|
| Checkout Service | Orchestrates checkout flow | 8005 |
| Payments Service | Handles payment processing | 9081 |
| Inventory Service | Manages stock levels | 8082 |
| Orders Service | Creates and stores orders | 8083 |

---

## API Endpoints

### Health Check

```
GET http://localhost:8005/health
```

---

### Checkout Process

```
POST http://localhost:8005/checkout/process
```

**Responsibilities:**
- Validate checkout request
- Trigger payment processing
- Deduct inventory
- Create order
- Handle failures and rollback logic (if applicable)

---

### Payment Processing

```
POST http://localhost:9081/payments/process
```

---

### Inventory Deduction

```
POST http://localhost:8082/inventory/deduct
```

---

### Order Creation

```
POST http://localhost:8083/orders
```

---

## Example Requests

Sample HTTP requests for all services are available in:

```
request.http
```

You can test the APIs using:
- VS Code REST Client
- curl
- Postman

---

## Running the Project

### Local Development

1. Create and activate a virtual environment
2. Install dependencies for each service
3. Start each service individually:

```
uvicorn main:app --reload --port <service_port>
```

4. Execute requests from `request.http`

---

### Docker (Optional)

Services can be containerized and started using Docker Compose:

```
docker-compose up --build
```

---

## Project Structure

```
python-microservices/
│
├── checkout-service/
│   ├── main.py
│   ├── routers/
│   └── schemas/
│
├── payment-service/
├── inventory-service/
├── orders-service/
│
├── request.http
├── docker-compose.yml
└── README.md
```

---

## Tech Stack

- Python 3.x
- FastAPI
- Pydantic
- HTTPX / Requests
- Docker (optional)

---

## License

MIT License
