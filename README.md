# Django Chat Backend (API Only)

A robust, production-ready chat backend built with Django and Django REST Framework. This project provides a complete set of endpoints for managing real-time chat functionalities including messaging, conversation rooms, and user presence tracking.

## 🚀 Features

- **User Management**: Registration and Token-based authentication.
- **Chat Rooms**: Create rooms and manage participants.
- **Messaging**: Send and receive messages with automatic timestamps.
- **Conversation History**: Fetch historical messages for any room.
- **User Presence**: Real-time status tracking (Online/Offline) with automatic profile creation via Django Signals.
- **Security**: Robust validation ensures users can only access rooms they are part of.
- **CORS Enabled**: Ready to be consumed by any frontend (React, Vue, Mobile).

## 🛠️ Tech Stack

- **Framework**: Django 5.1
- **API**: Django REST Framework (DRF)
- **Auth**: DRF Token Authentication
- **Database**: SQLite (Default)
- **Signals**: Django post-save signals for automated tasks.

## 🏁 Getting Started

### 1. Prerequisites
- Python 3.10+
- pip

### 2. Installation
```bash
# Clone the repository
git clone <your-repo-url>
cd chat-backend

# Install dependencies
pip install django djangorestframework django-cors-headers
```

### 3. Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Run the Server
```bash
python manage.py runserver
```

## 🔌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/users/` | Register a new user (returns Token) |
| `POST` | `/api-token-auth/` | Login to get Auth Token |
| `GET` | `/api/rooms/` | List rooms for the authenticated user |
| `POST` | `/api/rooms/` | Create a new chat room |
| `POST` | `/api/messages/` | Send a message to a room |
| `GET` | `/api/rooms/{id}/messages/` | Fetch message history for a room |
| `POST` | `/api/presence/update/` | Update user online/offline status |
| `GET` | `/api/presence/online/` | List all currently online users |

## 🧪 Testing

You can run the included test script to verify all endpoints:
```bash
python test_api.py
```

## 📝 Concepts Learned
- **Data Modeling**: Relational mapping for chat structures.
- **Timestamps**: Handling chronological message ordering.
- **API Security**: Token-based access control and participant validation.
- **Automation**: Using Django Signals for decoupled background logic.
