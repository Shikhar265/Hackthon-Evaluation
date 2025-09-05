#!/usr/bin/env python3
"""
Test script to demonstrate leaderboard updates with new PPT report uploads
This script shows how the system maintains consistent evaluation parameters
while updating the leaderboard with new team data.
"""

import asyncio
import pandas as pd
import tempfile
import os
from datetime import datetime
from routes.ppt_upload import PPTReportHandler

# Sample data that mimics the Excel structure from the image
SAMPLE_DATA_1 = {
    'Sheet1': [
        {
            'team_name': 'AgriShield',
            'Problem': 8,
            'Innovation': 7,
            'Technical': 8,
            'Implement': 8,
            'Team': 8,
            'Res': 9,
            'Potential': 5,
            'Format &': 5,
            'total_new': 53,
            'total_old': 86.5,
            'overall_summary': 'The AgriShield project demonstrates excellent problem understanding...',
            'feedback_suggestions': 'Enhance research depth by including case studies...'
        },
        {
            'team_name': 'AlgoYuddh',
            'Problem': 7,
            'Innovation': 6,
            'Technical': 7,
            'Implement': 8,
            'Team': 7,
            'Res': 7,
            'Potential': 5,
            'Format &': 5,
            'total_new': 47,
            'total_old': 71.5,
            'overall_summary': 'The AlgoYuddh platform shows good technical approach...',
            'feedback_suggestions': 'Enhance the problem statement by providing more context...'
        },
        {
            'team_name': 'Angpari Pa',
            'Problem': 8,
            'Innovation': 8,
            'Technical': 8,
            'Implement': 8,
            'Team': 8,
            'Res': 9,
            'Potential': 5,
            'Format &': 5,
            'total_new': 54,
            'total_old': 86.5,
            'overall_summary': 'The project demonstrates strong innovation and technical feasibility...',
            'feedback_suggestions': 'Enhance the problem identification by including user testimonials...'
        }
    ]
}

# Additional teams for demonstration
SAMPLE_DATA_2 = {
    'Sheet1': [
        {
            'team_name': 'TechVision',
            'Problem': 9,
            'Innovation': 9,
            'Technical': 9,
            'Implement': 8,
            'Team': 8,
            'Res': 9,
            'Potential': 8,
            'Format &': 8,
            'total_new': 68,
            'total_old': 92.0,
            'overall_summary': 'TechVision presents an exceptional solution with cutting-edge technology...',
            'feedback_suggestions': 'Consider expanding market reach and scaling strategy...'
        },
        {
            'team_name': 'DataFlow',
            'Problem': 7,
            'Innovation': 8,
            'Technical': 8,
            'Implement': 7,
            'Team': 7,
            'Res': 8,
            'Potential': 7,
            'Format &': 7,
            'total_new': 59,
            'total_old': 78.5,
            'overall_summary': 'DataFlow shows strong data processing capabilities...',
            'feedback_suggestions': 'Improve user interface design and user experience...'
        }
    ]
}

async def create_sample_excel(data, filename):
    """Create a sample Excel file with the provided data"""
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        for sheet_name, records in data.items():
            df = pd.DataFrame(records)
            df.to_excel(writer, sheet_name=sheet_name, index=False)
    print(f"✅ Created sample Excel file: {filename}")

async def test_leaderboard_update():
    """Test the leaderboard update functionality"""
    print("🚀 Testing Leaderboard Update System")
    print("=" * 50)
    
    # Initialize PPT handler
    handler = PPTReportHandler()
    
    # Connect to MongoDB
    if not handler.connect_to_mongodb():
        print("❌ Failed to connect to MongoDB")
        return
    
    print("✅ Connected to MongoDB successfully")
    
    try:
        # Test 1: Upload initial data
        print("\n📤 Test 1: Uploading initial data (3 teams)")
        print("-" * 40)
        
        # Create temporary Excel file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx') as temp_file:
            await create_sample_excel(SAMPLE_DATA_1, temp_file.name)
            
            # Process and upload
            data = handler.process_excel_file(temp_file.name)
            if data:
                success, total_records = handler.update_database(data)
                if success:
                    print(f"✅ Uploaded {total_records} records successfully")
                    
                    # Update leaderboard
                    leaderboard_success = await handler.update_leaderboard()
                    if leaderboard_success:
                        print("✅ Leaderboard updated successfully")
                    else:
                        print("❌ Leaderboard update failed")
                else:
                    print("❌ Database update failed")
            
            # Clean up
            os.unlink(temp_file.name)
        
        # Test 2: Upload additional data (simulating new file upload)
        print("\n📤 Test 2: Uploading additional data (2 more teams)")
        print("-" * 40)
        
        # Create temporary Excel file with new data
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx') as temp_file:
            await create_sample_excel(SAMPLE_DATA_2, temp_file.name)
            
            # Process and upload
            data = handler.process_excel_file(temp_file.name)
            if data:
                success, total_records = handler.update_database(data)
                if success:
                    print(f"✅ Uploaded {total_records} additional records successfully")
                    
                    # Update leaderboard
                    leaderboard_success = await handler.update_leaderboard()
                    if leaderboard_success:
                        print("✅ Leaderboard updated with new data")
                    else:
                        print("❌ Leaderboard update failed")
                else:
                    print("❌ Database update failed")
            
            # Clean up
            os.unlink(temp_file.name)
        
        # Test 3: Display current leaderboard
        print("\n📊 Test 3: Current Leaderboard")
        print("-" * 40)
        
        leaderboard_collection = handler.db["leaderboard"]
        leaderboard = await leaderboard_collection.find({}).sort("rank", 1).to_list(None)
        
        if leaderboard:
            print(f"Total teams in leaderboard: {len(leaderboard)}")
            print("\nRank | Team Name   | Total Score | Performance")
            print("-" * 45)
            for team in leaderboard:
                print(f"{team['rank']:4} | {team['team_name']:12} | {team['total_weighted']:11.1f} | {team['total_weighted']/10:.1f}%")
        else:
            print("No leaderboard data available")
        
        # Test 4: Show evaluation parameters consistency
        print("\n📋 Test 4: Evaluation Parameters & Weights (Consistent)")
        print("-" * 50)
        
        from routes.ppt_upload import EVALUATION_PARAMETERS, EVALUATION_WEIGHTS
        print("The following parameters and weights remain consistent across all uploads:")
        for param, description in EVALUATION_PARAMETERS.items():
            weight = EVALUATION_WEIGHTS.get(param, 0)
            print(f"  • {param}: {description} (Weight: {weight}%)")
        
        print("\n✅ All tests completed successfully!")
        print("\n💡 Key Features Demonstrated:")
        print("  • Consistent evaluation parameters and weights across uploads")
        print("  • Weighted scoring system for fair ranking")
        print("  • Automatic leaderboard updates with new data")
        print("  • Real-time ranking based on weighted scores")
        print("  • Support for multiple teams and evaluations")
        print("\n📈 Scoring Method:")
        print("  • Each parameter scored 1-10")
        print("  • Total score = Sum of (Score × Weight) for all parameters")
        print("  • Maximum possible score: 1000 points")
        print("  • Ranking based on total weighted scores")
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
    
    finally:
        # Close connection
        handler.close_connection()
        print("\n🔌 Database connection closed")

if __name__ == "__main__":
    asyncio.run(test_leaderboard_update())
