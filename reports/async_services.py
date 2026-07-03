import asyncio
import httpx

async def get_orders(client):

    response = await client.get(
        "http://127.0.0.1:8000/reports/orders/"
    )

    return response.json()

async def get_customers(client):

    response = await client.get(
        "http://127.0.0.1:8000/reports/customers/"
    )

    return response.json()

async def get_payments(client):

    response = await client.get(
        "http://127.0.0.1:8000/reports/payments/"
    )

    return response.json()

async def get_inventory(client):

    response = await client.get(
        "http://127.0.0.1:8000/reports/inventory/"
    )

    return response.json()


async def fetch_all_data():

    async with httpx.AsyncClient() as client:

        orders, customers, payments, inventory = await asyncio.gather(

            get_orders(client),

            get_customers(client),

            get_payments(client),

            get_inventory(client)

        )

        return {

            "orders":orders,

            "customers":customers,

            "payments":payments,

            "inventory":inventory

        }