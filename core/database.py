"""
Database connection management using Motor (async MongoDB driver)

Handles connection lifecycle and provides database client instance.
"""

from motor.motor_asyncio import AsyncIOMotorClient
from core.config import settings

# Global database client instance
client: AsyncIOMotorClient = None
database = None


async def connect_to_mongo():
    """Create database connection on application startup"""
    global client, database
    
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    database = client[settings.MONGODB_DATABASE]
    
    # Verify connection
    await client.admin.command('ping')
    print(f"Connected to MongoDB: {settings.MONGODB_DATABASE}")


async def close_mongo_connection():
    """Close database connection on application shutdown"""
    global client
    
    if client:
        client.close()
        print("MongoDB connection closed")


def get_database():
    """Get the database instance"""
    return database
