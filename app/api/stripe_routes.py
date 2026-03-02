from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
import stripe
from app.config import STRIPE_PRICE_ID

router = APIRouter()

@router.post("/create-checkout-session")
async def create_checkout_session(request: Request):

    data = await request.json()
    email = data.get("email")

    if not email:
        return JSONResponse(status_code=400, content={"error": "Email required"})

    customer = stripe.Customer.create(email=email)

    session = stripe.checkout.Session.create(
        customer=customer.id,
        payment_method_types=["card"],
        mode="subscription",
        line_items=[{"price": STRIPE_PRICE_ID, "quantity": 1}],
        success_url="http://localhost:8000/success",
        cancel_url="http://localhost:8000/"
    )

    return {"checkout_url": session.url}