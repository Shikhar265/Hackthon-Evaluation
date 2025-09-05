#!/usr/bin/env python3
"""
Script to verify the data uploaded to the FinalTeamandpsdetails collection
"""

import asyncio
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from urllib.parse import quote_plus

# Load environment variables
load_dotenv()

async def verify_final_team_ps_details():
    """Verify the data in the FinalTeamandpsdetails collection"""
    
    # Get MongoDB connection details
    user = os.getenv("MONGO_USER")
    password = os.getenv("MONGO_PASS")
    cluster = os.getenv("MONGO_CLUSTER")
    db_name = os.getenv("MONGO_DB")
    
    if not all([user, password, cluster, db_name]):
        print("❌ Missing MongoDB environment variables")
        return False
    
    user = quote_plus(user)
    password = quote_plus(password)
    
    MONGO_URI = f"mongodb+srv://{user}:{password}@{cluster}/{db_name}?retryWrites=true&w=majority"
    
    try:
        # Connect to MongoDB
        client = AsyncIOMotorClient(MONGO_URI)
        db = client[db_name]
        
        # Test the connection
        await client.admin.command('ping')
        print("✅ MongoDB connected successfully")
        
        # Get the collection
        collection = db.FinalTeamandpsdetails
        
        # Get total count
        total_count = await collection.count_documents({})
        print(f"\n📊 Total documents in FinalTeamandpsdetails collection: {total_count}")
        
        if total_count == 0:
            print("❌ No documents found in the collection")
            return False
        
        # Show first 5 documents
        print(f"\n📄 First 5 documents in the collection:")
        print("=" * 80)
        
        cursor = collection.find({}).limit(5)
        async for doc in cursor:
            print(f"\n🔹 Team: {doc.get('Team Name', 'N/A')}")
            print(f"   ID: {doc.get('Team ID', 'N/A')}")
            print(f"   Category: {doc.get('Select Category ', 'N/A')}")
            print(f"   Leader: {doc.get('Team Leader Name', 'N/A')}")
            print(f"   PSID: {doc.get('PSID', 'N/A')}")
            print(f"   Problem Statement: {doc.get('Problem Statement Name', 'N/A')[:50]}...")
            print("-" * 40)
        
        # Show some statistics
        print(f"\n📈 Collection Statistics:")
        
        # Count by category
        pipeline = [
            {"$group": {"_id": "$Select Category ", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        
        category_stats = await collection.aggregate(pipeline).to_list(None)
        print(f"\n📋 Teams by Category:")
        for stat in category_stats:
            print(f"   {stat['_id']}: {stat['count']} teams")
        
        # Show unique PSIDs
        psid_pipeline = [
            {"$group": {"_id": "$PSID", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        
        psid_stats = await collection.aggregate(psid_pipeline).to_list(None)
        print(f"\n🔢 Unique Problem Statement IDs: {len(psid_stats)}")
        print(f"   Top 5 PSIDs:")
        for i, stat in enumerate(psid_stats[:5]):
            print(f"   {i+1}. {stat['_id']}: {stat['count']} teams")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    finally:
        if 'client' in locals():
            client.close()
            print("\n✅ MongoDB connection closed")

async def main():
    """Main function to run the verification script"""
    print("🔍 Verifying Final Team and PS Details Collection")
    print("=" * 60)
    
    success = await verify_final_team_ps_details()
    
    if success:
        print("\n✅ Verification completed successfully!")
    else:
        print("\n❌ Verification failed!")
    
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
