import requests
import json

BASE_URL = "http://127.0.0.1:8000/api/"
AUTH_URL = "http://127.0.0.1:8000/api-token-auth/"

def test_chat_flow():
    # 1. Register users
    print("Creating users...")
    user1_data = {"username": "user1", "password": "password123"}
    user2_data = {"username": "user2", "password": "password123"}
    
    r1 = requests.post(BASE_URL + "users/", json=user1_data)
    r2 = requests.post(BASE_URL + "users/", json=user2_data)
    
    print(f"User 1 create status: {r1.status_code}")
    print(f"User 2 create status: {r2.status_code}")

    # 2. Get Tokens (now returned on creation)
    print("Getting tokens from creation response...")
    token1 = r1.json().get('token')
    token2 = r2.json().get('token')
    
    if not token1 or not token2:
        print("Tokens not in creation response, trying AUTH_URL...")
        token1 = requests.post(AUTH_URL, data=user1_data).json().get('token')
        token2 = requests.post(AUTH_URL, data=user2_data).json().get('token')
    
    if not token1 or not token2:
        print("Failed to get tokens. Exiting.")
        return

    headers1 = {"Authorization": f"Token {token1}"}
    headers2 = {"Authorization": f"Token {token2}"}

    # 3. User 1 creates a room with User 2
    print("Fetching users to get User 2 ID...")
    users = requests.get(BASE_URL + "users/", headers=headers1).json()
    user2_id = next(u['id'] for u in users if u['username'] == 'user2')
    
    print(f"User 2 ID: {user2_id}")
    room_data = {"name": "Test Room", "participant_ids": [user2_id]}
    room_resp = requests.post(BASE_URL + "rooms/", json=room_data, headers=headers1).json()
    room_id = room_resp['id']
    print(f"Room created with ID: {room_id}")

    # 4. User 1 sends a message
    print("Sending message...")
    msg_data = {"room": room_id, "content": "Hello User 2!"}
    requests.post(BASE_URL + "messages/", json=msg_data, headers=headers1)

    # 5. User 2 fetches messages (Conversation History)
    print("Fetching history...")
    history = requests.get(BASE_URL + f"rooms/{room_id}/messages/", headers=headers2).json()
    print(f"History: {json.dumps(history, indent=2)}")

    # 6. Presence Tracking
    print("Updating presence...")
    requests.post(BASE_URL + "presence/update/", json={"is_online": True}, headers=headers1)
    
    print("Checking online users...")
    online = requests.get(BASE_URL + "presence/online/", headers=headers2).json()
    print(f"Online users: {json.dumps(online, indent=2)}")

if __name__ == "__main__":
    test_chat_flow()
