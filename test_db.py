from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Print configuration (without password!)
print(f"DB_HOST: {os.getenv('DB_HOST')}")
print(f"DB_NAME: {os.getenv('DB_NAME')}")
print(f"DB_USER: {os.getenv('DB_USER')}")
print(f"DB_PORT: {os.getenv('DB_PORT')}")
print(f"Password loaded: {'Yes' if os.getenv('DB_PASSWORD') else 'No'}")