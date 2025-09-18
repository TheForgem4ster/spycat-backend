# 🐾 Spy Cat Agency – Backend API

## 📦 Installation & Running

```bash
# Clone the repository
git clone <your-backend-repo-url>
cd spycat-backend

# Create a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations (if using Alembic)
alembic upgrade head

# Start FastAPI server
uvicorn app.main:app --reload
```

## The API will be available at:
👉 http://localhost:8000 or http://127.0.0.1:8000/  
Swagger UI docs: http://localhost:8000/docs or http://127.0.0.1:8000/docs#/

> You can use either **Postman** with the provided collection (all requests pre-configured) or **Swagger UI** in your browser. Swagger provides a more interactive interface for exploring endpoints.

## 🐱 Spy Cats API

| Method | Endpoint                    | Description |
|--------|------------------------------|-------------|
| **POST** | `/api/v1/cats`             | Create a new spy cat |
| **GET**  | `/api/v1/cats`             | List all spy cats |
| **GET**  | `/api/v1/cats/{cat_id}`    | Get a single spy cat by ID |
| **PATCH**| `/api/v1/cats/{cat_id}`    | Update a cat’s salary |
| **DELETE**| `/api/v1/cats/{cat_id}`   | Remove a spy cat |

**Cat fields (JSON body for POST):**
```json
{
  "name": "Whiskers",
  "years_experience": 5,
  "breed": "Siamese",
  "salary": 2500
}
```

## 🗡 Missions & Targets API

| Method | Endpoint                                | Description |
|--------|----------------------------------------|-------------|
| **POST** | `/api/v1/missions`                    | Create a new mission with targets |
| **GET**  | `/api/v1/missions`                    | List all missions |
| **GET**  | `/api/v1/missions/{mission_id}`       | Get a single mission by ID |
| **PATCH**| `/api/v1/missions/targets/{target_id}`| Update target notes or mark as completed |
| **PATCH**| `/api/v1/missions/assign/{mission_id}/{cat_id}` | Assign a cat to a mission |
| **DELETE**| `/api/v1/missions/{mission_id}`      | Delete a mission (only if not assigned to a cat) |

**Target fields (for creating a mission):**
```json
{
  "cat_id": 1,           // optional
  "targets": [
    {
      "name": "Observe HQ",
      "country": "Germany",
      "notes": "",
      "completed": false
    },
    {
      "name": "Secure Data",
      "country": "USA",
      "notes": "",
      "completed": false
    }
  ]
}
```

**Notes:**
- Targets cannot be updated if either the target itself or the parent mission is marked as completed.
- Each cat can only have one active mission at a time.
- Missions must include **1 to 3 targets**.

