
#The backend is FastAPI, and config.py connects it to your Atlas database using the connection string. 
# Frontend to backend to database. That's the full chain.

from pymongo.mongo_client import MongoClient

from pymongo.server_api import ServerApi

import os

from dotenv import load_dotenv

load_dotenv()




# create a new client and connect to the server

client = MongoClient(os.getenv("MONGO_URI"),server_api = ServerApi('1'))
#The username and password prove to Atlas that you're an allowed client

# connection string -> A connection string is the address your code or tool uses to find and log in to a MongoDB server.
#  It's like a URL with a username and password.
# mongodb+srv://<db_username>:<db_password>@cluster0.cone5aj.mongodb.net/

# create database

db = client['userdb']

# create collection
collection = db['user']