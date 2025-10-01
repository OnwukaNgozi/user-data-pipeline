# %%
import requests
import pandas as pd
from dotenv import load_dotenv
import os
from sqlalchemy import create_engine, text
# %%

import os
print(os.getcwd())
# %%
# Load environment variables from .env file
load_dotenv(dotenv_path='.env')

# %%
# Make a request to the random user API
url = 'https://randomuser.me/api/?results=10&nat=gb&seed=ca'
res = requests.get(url)
res.status_code
# %%
res.json()
# %%
user_data = res.json()
user_data
# %%
list_of_users = user_data['results']
# %%
list_of_users
# %%
len(list_of_users)
# %%
list_of_users[1]
# %%
first_user = list_of_users[0]
first_user
# %%
first_user['gender']
# %%
first_user['name']
# %%
first_user_first_name = first_user['name']['first']
first_user_first_name
# %%
first_names = []
emails = []

for user in list_of_users:
    first_name = user['name']['first']
    email = user['email']
    print(first_name)
    first_names.append(first_name)
    emails.append(email)
# %%
emails
# %%
first_names
# %%
users = []

for user in list_of_users:
    id = user['login']["uuid"]
    gender = user['gender']
    title = user['name']['title']
    first_name = user['name']['first']
    last_name = user['name']['last']
    
    users.append(
        {
            "id" : id,
            "gender": gender,
            "title": title,
            "first_name": first_name,
            "last_name": last_name
        }
    )
# %%
users
# %%
extracted_data = pd.DataFrame(users)
extracted_data
# %%
# Get credentials from environment variables
username = os.getenv("DB_USERNAME")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
database = os.getenv("DB_NAME")
#%%
# Create PostgreSQL connection string
engine = create_engine(f'postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}')

#%%
# Test the connection
try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("✅ Connection successful!")
        print("Test query result:", result.scalar())
except Exception as e:
    print("❌ Connection failed:")
    print(e)

# %%
# Save DataFrame to the "users" table
extracted_data.to_sql(name='users', con=engine, if_exists='replace', index=False)
# %%
# %%
