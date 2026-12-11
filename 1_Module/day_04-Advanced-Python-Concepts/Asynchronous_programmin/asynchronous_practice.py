import asyncio


async def greet():
    print("Welcome to asychronous programming")
asyncio.run(greet())

async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(3)
    print("Data received!")

asyncio.run(fetch_data())

# Running multiple tasks
async def fetch_data(name):
    print(f"Fethching {name}...")
    await asyncio.sleep(2)
    print(f"{name} received!")

async def main():
    await fetch_data("Users")
    await fetch_data("Products")
    await fetch_data("Orders")
asyncio.run(main())

# Running tasks concurrently
async def fetch_data(name):
   print(f"Fetch {name}")
   await asyncio.sleep(2)
   print(f"{name} fetched...")
async def main():
    await asyncio.gather(
        fetch_data("Users"),
        fetch_data("Procucts"),
        fetch_data("Orders")
    )
asyncio.run(main())

# Practical Example
async def fetch_users():
    await asyncio.sleep(2)
    return {"user_id": 101, "name": "Rahul"}
async def fetch_products():
    await asyncio.sleep(2)
    return ["Laptop", "TV", "Monitor"]

async def main():
    users, products = await asyncio.gather(
        fetch_users(),
        fetch_products()
    )
    print("Users: ", users)
    print("Products: ", products)
asyncio.run(main())