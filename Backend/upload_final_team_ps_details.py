#!/usr/bin/env python3
"""
Script to read the Excel file "Final_Team_and_ps_details.xlsx" and upload all data
to the MongoDB FinalTeamandpsdetails collection
"""

import asyncio
import os
import pandas as pd
import uuid
from datetime import datetime, timezone
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from urllib.parse import quote_plus

# Load environment variables
load_dotenv()

async def upload_final_team_ps_details():
    """Read Excel file and upload all final team and PS details to MongoDB"""
    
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
        
        # Path to the Excel file
        excel_file_path = "../Final_Team_and_ps_details.xlsx"
        
        if not os.path.exists(excel_file_path):
            print(f"❌ Excel file not found at: {excel_file_path}")
            return False
        
        print(f"📁 Reading Excel file: {excel_file_path}")
        
        # Read the Excel file
        df = pd.read_excel(excel_file_path)
        
        print(f"📊 Excel file loaded with {len(df)} rows and {len(df.columns)} columns")
        print(f"📋 Columns found: {list(df.columns)}")
        
        # Define the column mapping for the new collection
        column_mapping = {
            'team_id': 'Team ID',
            'category': 'Select Category ',
            'team_name': 'Team Name',
            'team_leader_name': 'Team Leader Name',
            'university_roll_no': 'University Roll No',
            'team_leader_email': 'Team Leader Email id (gla email id only)',
            'team_leader_contact': 'Team Leader Contact No.',
            'member_1_name': 'Team member-1 name',
            'member_2_name': 'Team member-2 name',
            'member_3_name': 'Team member-3 name',
            'member_4_name': 'Team member-4 name',
            'member_5_name': 'Team member-5 name',
            'ps_id': 'PSID',
            'problem_statement_name': 'Problem Statement Name',
            'problem_statement_description': 'Problem Statement Description as it is in SIH Website'
        }
        
        # Check which columns are available
        available_columns = {}
        for required_col, excel_col in column_mapping.items():
            if excel_col in df.columns:
                available_columns[required_col] = excel_col
                print(f"✅ Found column: {excel_col} -> {required_col}")
            else:
                print(f"⚠️ Missing column: {excel_col}")
        
        print(f"\n📋 Column mapping completed. {len(available_columns)} columns available.")
        
        # Get the collection
        collection = db.FinalTeamandpsdetails
        
        # Clear existing data (optional - comment out if you want to keep existing data)
        existing_count = await collection.count_documents({})
        if existing_count > 0:
            print(f"🗑️ Clearing existing {existing_count} documents from FinalTeamandpsdetails collection...")
            await collection.delete_many({})
        
        # Process each row
        teams_processed = 0
        teams_saved = 0
        errors = []
        
        print(f"\n🚀 Starting to process {len(df)} teams...")
        
        for index, row in df.iterrows():
            try:
                teams_processed += 1
                
                if teams_processed % 10 == 0:
                    print(f"📈 Processed {teams_processed}/{len(df)} teams...")
                
                # Create document structure
                team_doc = {
                    "_id": str(uuid.uuid4()),
                    "created_at": datetime.now(timezone.utc),
                    "updated_at": datetime.now(timezone.utc)
                }
                
                # Map data from Excel to document
                for required_col, excel_col in available_columns.items():
                    value = row[excel_col]
                    
                    # Handle NaN values
                    if pd.isna(value):
                        value = None
                    elif isinstance(value, str):
                        value = value.strip()
                    
                    team_doc[column_mapping[required_col]] = value
                
                # Insert the document
                result = await collection.insert_one(team_doc)
                
                if result.inserted_id:
                    teams_saved += 1
                    print(f"✅ Saved team: {team_doc.get('Team Name', 'Unknown')} (ID: {team_doc.get('Team ID', 'N/A')})")
                else:
                    errors.append(f"Failed to insert team at row {index + 1}")
                    
            except Exception as e:
                error_msg = f"Error processing row {index + 1}: {str(e)}"
                errors.append(error_msg)
                print(f"❌ {error_msg}")
        
        # Print summary
        print(f"\n📊 UPLOAD SUMMARY:")
        print(f"   Total teams processed: {teams_processed}")
        print(f"   Teams successfully saved: {teams_saved}")
        print(f"   Errors encountered: {len(errors)}")
        
        if errors:
            print(f"\n❌ ERRORS:")
            for error in errors[:10]:  # Show first 10 errors
                print(f"   - {error}")
            if len(errors) > 10:
                print(f"   ... and {len(errors) - 10} more errors")
        
        # Verify the upload
        final_count = await collection.count_documents({})
        print(f"\n✅ Final collection count: {final_count} documents")
        
        # Show a sample document
        sample_doc = await collection.find_one({})
        if sample_doc:
            print(f"\n📄 Sample document structure:")
            for key, value in sample_doc.items():
                if key != "_id":
                    print(f"   {key}: {str(value)[:100]}{'...' if len(str(value)) > 100 else ''}")
        
        return True
        
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        return False
    finally:
        if 'client' in locals():
            client.close()
            print("✅ MongoDB connection closed")

async def main():
    """Main function to run the upload script"""
    print("🚀 Starting Final Team and PS Details Upload Script")
    print("=" * 60)
    
    success = await upload_final_team_ps_details()
    
    if success:
        print("\n✅ Upload completed successfully!")
    else:
        print("\n❌ Upload failed!")
    
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
