from fastapi import FastAPI
from fastapi.responses import JSONResponse
from supabase import create_client

app = FastAPI()

# Supabase connection
SUPABASE_URL = "https://bwwtycpeittumybixcwq.supabase.co"
SUPABASE_KEY = "sb_publishable_tlqgx0-PsSWkhDxpjP9RnQ_vnPK3D8K"

db = create_client(SUPABASE_URL, SUPABASE_KEY)


# Home
@app.get("/")
def home():
    return {"message": "A Simple Booking API"}


# Get all rooms
@app.get("/rooms")
def get_rooms():
    response = db.table("rooms").select("*").execute()
    return JSONResponse(response.data)


# Get single room
@app.get("/rooms/{room_id}")
def get_room(room_id: int):
    response = db.table("rooms").select("*").eq("id", room_id).execute()

    if response.data:
        return JSONResponse(response.data[0])

    return JSONResponse({"message": "Room not found"}, status_code=404)


# Add room
@app.post("/rooms")
def add_room(room: dict):
    db.table("rooms").insert(room).execute()
    return JSONResponse({"message": "Room added successfully"})


# Update room
@app.put("/rooms/{room_id}")
def update_room(room_id: int, updated_data: dict):
    db.table("rooms").update(updated_data).eq("id", room_id).execute()
    return JSONResponse({"message": "Room updated successfully"})


# Delete room
@app.delete("/rooms/{room_id}")
def delete_room(room_id: int):
    db.table("rooms").delete().eq("id", room_id).execute()
    return JSONResponse({"message": "Room deleted successfully"})


# Book room
@app.put("/book/{room_id}")
def book_room(room_id: int):
    response = db.table("rooms").select("*").eq("id", room_id).execute()

    if response.data:
        room = response.data[0]

        if not room.get("is_booked", False):
            db.table("rooms").update({"is_booked": True}).eq("id", room_id).execute()
            return JSONResponse({"message": "Room booked successfully"})

    return JSONResponse({"message": "Room not available"}, status_code=400)


# Unbook room
@app.put("/unbook/{room_id}")
def unbook_room(room_id: int):
    response = db.table("rooms").select("*").eq("id", room_id).execute()

    if response.data:
        room = response.data[0]

        if room.get("is_booked", False):
            db.table("rooms").update({"is_booked": False}).eq("id", room_id).execute()
            return JSONResponse({"message": "Room unbooked successfully"})

    return JSONResponse({"message": "Room already free or not found"}, status_code=400)


# Get available rooms
@app.get("/available-rooms")
def available_rooms():
    response = db.table("rooms").select("*").eq("is_booked", False).execute()
    return JSONResponse(response.data)


# Filter by type
@app.get("/rooms/type/{room_type}")
def get_by_type(room_type: str):
    response = db.table("rooms").select("*").ilike("type", room_type).execute()
    return JSONResponse(response.data)


# Filter by price
@app.get("/rooms/price/{max_price}")
def get_by_price(max_price: int):
    response = db.table("rooms").select("*").lte("price", max_price).execute()
    return JSONResponse(response.data)