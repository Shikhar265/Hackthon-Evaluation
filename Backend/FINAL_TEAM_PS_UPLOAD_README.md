# Final Team and PS Details Upload

This document describes the process of uploading the final team and problem statement details from the Excel file to MongoDB.

## Files Created

1. **`upload_final_team_ps_details.py`** - Main upload script
2. **`verify_final_team_ps_details.py`** - Verification script
3. **`FINAL_TEAM_PS_UPLOAD_README.md`** - This documentation

## Collection Created

- **Collection Name**: `FinalTeamandpsdetails`
- **Database**: Same as configured in environment variables

## Data Structure

Each document in the collection contains the following fields:

- `_id`: Unique UUID for each document
- `created_at`: Timestamp when document was created
- `updated_at`: Timestamp when document was last updated
- `Team ID`: Team identifier (e.g., SSIH25)
- `Select Category `: Team category (Software/Hardware)
- `Team Name`: Name of the team
- `Team Leader Name`: Name of the team leader
- `University Roll No`: University roll number
- `Team Leader Email id (gla email id only)`: Team leader's email
- `Team Leader Contact No.`: Team leader's contact number
- `Team member-1 name` through `Team member-5 name`: Names of team members
- `PSID`: Problem Statement ID
- `Problem Statement Name`: Name of the problem statement
- `Problem Statement Description as it is in SIH Website`: Full description

## Upload Summary

- **Total Teams Processed**: 59
- **Teams Successfully Saved**: 59
- **Errors Encountered**: 0
- **Categories**: 
  - Software: 53 teams
  - Hardware: 6 teams
- **Unique Problem Statement IDs**: 36

## How to Run

### Upload Data
```bash
cd Backend
python upload_final_team_ps_details.py
```

### Verify Data
```bash
cd Backend
python verify_final_team_ps_details.py
```

## Features

1. **Automatic Column Mapping**: Maps Excel columns to MongoDB document fields
2. **Data Validation**: Handles NaN values and empty fields
3. **Error Handling**: Comprehensive error reporting
4. **Progress Tracking**: Shows progress during upload
5. **Data Verification**: Separate script to verify uploaded data
6. **Statistics**: Provides collection statistics and insights

## Sample Data

The collection contains data for teams like:
- Black Order (SSIH25)
- Neuro Ninjas (SSIH07)
- NextGenNerds (SSIH30)
- The AMAZERS (SSIH15)
- Infinite_loopers (SSIH26)

## Notes

- The script automatically clears existing data before uploading new data
- All timestamps are in UTC
- Team names and IDs are preserved exactly as in the Excel file
- Problem statement descriptions are truncated in display but stored completely in the database

## Requirements

- Python 3.7+
- pandas
- motor (MongoDB async driver)
- python-dotenv
- openpyxl (for Excel file reading)

All dependencies are already included in the project's `requirements.txt`.
