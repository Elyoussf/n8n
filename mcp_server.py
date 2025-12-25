from fastapi import FastAPI

app = FastAPI(title="MCP Tool Server")

@app.post("/get_order_status")
def get_order_status(order_id: str):
    return {
        "order_id": order_id,
        "status": "Shipped",
        "delivery": "2 days"
    }

@app.post("/create_support_ticket")
def create_support_ticket(issue: str, user_id: str):
    return {
        "ticket_id": "TICKET-001",
        "status": "created",
        "issue": issue,
        "user_id": user_id
    }
