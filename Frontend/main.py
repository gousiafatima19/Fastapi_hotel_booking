import streamlit as st
import requests
BASE_URL = "http://127.0.0.1:8000"
st.title("🏨 Hotel Booking System")
menu = st.sidebar.selectbox("Menu", [
    "View Rooms",
    "Add Room",
    "Book Room",
    "Unbook Room",
    "Available Rooms"
])
if menu == "View Rooms":
    st.header("All Rooms")
    response = requests.get(f"{BASE_URL}/rooms")
    rooms = response.json()
    for room in rooms:
        st.write(room)
elif menu == "Add Room":
    st.header("Add Room")
    floor = st.number_input("Floor", min_value=1)
    room_type = st.text_input("Type (Normal/Delux)")
    price = st.number_input("Price", min_value=0)
    if st.button("Add Room"):
        data = {
            "floor": floor,
            "type": room_type,
            "price": price,
            "is_booked": False
        }
        res = requests.post(f"{BASE_URL}/rooms", json=data)
        st.success(res.json()["message"])
elif menu == "Book Room":
    st.header("Book Room")
    room_id = st.number_input("Enter Room ID", min_value=1)
    if st.button("Book"):
        res = requests.put(f"{BASE_URL}/book/{room_id}")
        st.success(res.json()["message"])
elif menu == "Unbook Room":
    st.header("Unbook Room")
    room_id = st.number_input("Enter Room ID", min_value=1)
    if st.button("Unbook"):
        res = requests.put(f"{BASE_URL}/unbook/{room_id}")
        st.success(res.json()["message"])
elif menu == "Available Rooms":
    st.header("Available Rooms")
    res = requests.get(f"{BASE_URL}/available-rooms")
    rooms = res.json()
 
    for room in rooms:
        st.write(room)
