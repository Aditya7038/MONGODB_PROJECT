# MongoDB CRUD API with FastAPI

A simple backend that does Create, Read, Update and Delete (CRUD) on user profiles. It is built with FastAPI and stores data in MongoDB Atlas.

## Tech stack

- Python 3.13
- FastAPI (routes and auto-generated docs page)
- Pydantic (checks incoming data against a schema)
- PyMongo (connects Python to MongoDB)
- MongoDB Atlas (cloud database)
- python-dotenv (keeps the connection string out of the code)

## Project structure

```
MongoDb_Project/
├── main.py        # FastAPI app and all routes
├── schema.py      # Pydantic schema: what a user document looks like
├── config.py      # MongoDB connection (reads MONGO_URI from .env)
├── req.txt        # Python packages
└── WORKFLOW.TXT   # Step by step notes of how a request flows
```

## Document format

```json
{
  "user_id": 1,
  "bio": "cs engineer",
  "interests": ["python", "c++"],
  "social_link": { "github": "https://github.com/username" }
}
```

## API routes

| Method | Route | What it does |
| ------ | ----- | ------------ |
| POST | `/mongodb_create` | Add a new user. Returns the new document id |
| GET | `/mongodb_read` | Get all users (id, user_id, bio) |
| GET | `/mongodb_filter?interests=python` | Get the user_id of users who have that interest |
| PUT | `/mongodb_update?id=1&newbio=new bio` | Change the bio of the user with that user_id |
| DELETE | `/mongodb_delete?id=1` | Delete the user with that user_id |

## How to run

1. Clone the repo and open the folder.
2. Create and activate a virtual environment:
   ```powershell
   python -m venv virtual_env
   .\virtual_env\Scripts\Activate.ps1
   ```
3. Install the packages:
   ```powershell
   pip install -r req.txt
   ```
4. Create a file named `.env` in the project folder with your MongoDB Atlas connection string:
   ```
   MONGO_URI=your_atlas_connection_string_here
   ```
   Never upload this file to GitHub.
5. In MongoDB Atlas, add your IP address under Network Access.
6. Start the server:
   ```powershell
   uvicorn main:app --reload
   ```
7. Open `http://127.0.0.1:8000/docs` to test every route.

## How a request flows

1. The front end (the `/docs` page) sends JSON to FastAPI.
2. Pydantic checks the data against the schema.
3. `model_dump()` turns the checked object into a plain dictionary.
4. `config.py` already holds the MongoDB client, built from the connection string in `.env`.
5. PyMongo converts the dictionary to BSON and sends it to Atlas.
6. Atlas stores it and returns the result.
7. The route changes the `ObjectId` to a string, because JSON cannot carry an `ObjectId`.
8. FastAPI sends the response back as JSON.

## What I learned

- How NoSQL and MongoDB store documents in collections
- Building REST routes with FastAPI
- Validating data with Pydantic
- Connecting to MongoDB Atlas with PyMongo
- Keeping secrets safe with a `.env` file and `.gitignore`
