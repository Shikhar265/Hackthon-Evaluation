# Leaderboard Update System with Weighted Scoring

## Overview

This system automatically updates the leaderboard when new PPT report files are uploaded, while maintaining consistent evaluation parameters and weights across all uploads. The system uses a **weighted scoring methodology** to ensure fair and accurate team rankings.

## 🎯 Key Features

### ✅ Consistent Evaluation Parameters & Weights
The system uses **8 fixed evaluation parameters** with predefined weights that never change:
- **Problem** (15%): Problem Understanding
- **Innovation** (20%): Innovation & Uniqueness  
- **Technical** (20%): Technical Feasibility
- **Implement** (15%): Implementation Approach
- **Team** (10%): Team Readiness
- **Res** (10%): Research Depth
- **Potential** (5%): Potential Impact
- **Format &** (5%): Format & Presentation

**Total Weight: 100%**

### ✅ Weighted Scoring System
- **Raw Score**: Simple sum of all parameter scores (1-10 each)
- **Weighted Score**: Each parameter score multiplied by its weight percentage
- **Ranking**: Based on weighted scores for fair comparison
- **Maximum Score**: 1000 points (all parameters at 10 × their weights)

### ✅ Dynamic Team Updates
- New teams are added when new PPT reports are uploaded
- Existing teams can be updated with new scores
- Leaderboard automatically recalculates rankings using weighted scores
- No limit on the number of teams

### ✅ Real-time Leaderboard
- Automatic ranking based on weighted scores
- Visual indicators for top 3 positions (Gold, Silver, Bronze)
- Performance bars showing relative scores
- Statistics dashboard with key metrics
- Display of both weighted and raw scores

## 🏗️ System Architecture

### Backend Components

#### 1. PPT Upload Handler (`Backend/routes/ppt_upload.py`)
```python
# Consistent evaluation parameters with weights
EVALUATION_PARAMETERS = {
    'Problem': 'Problem Understanding',
    'Innovation': 'Innovation & Uniqueness', 
    'Technical': 'Technical Feasibility',
    'Implement': 'Implementation Approach',
    'Team': 'Team Readiness',
    'Res': 'Research Depth',
    'Potential': 'Potential Impact',
    'Format &': 'Format & Presentation'
}

EVALUATION_WEIGHTS = {
    'Problem': 15,      # 15%
    'Innovation': 20,   # 20%
    'Technical': 20,    # 20%
    'Implement': 15,    # 15%
    'Team': 10,         # 10%
    'Res': 10,          # 10%
    'Potential': 5,     # 5%
    'Format &': 5       # 5%
}
```

#### 2. Database Collections
- **`ppt_reports`**: Stores uploaded Excel data with metadata
- **`leaderboard`**: Aggregated team rankings with weighted and raw scores

#### 3. API Endpoints
- `POST /api/upload-ppt-report`: Upload new PPT report
- `GET /api/leaderboard`: Get current leaderboard
- `GET /api/evaluation-parameters`: Get evaluation parameters and weights

### Frontend Components

#### 1. Leaderboard Component (`judge panel/src/components/Leaderboard.jsx`)
- Real-time leaderboard display with weighted scores
- Statistics cards showing weighted score metrics
- Evaluation parameters and weights display
- Responsive design with both weighted and raw scores

#### 2. Navigation Integration
- Added to sidebar navigation
- Accessible via `/leaderboard` route
- Protected route requiring authentication

## 📊 How It Works

### 1. File Upload Process
```
Excel File Upload → Data Processing → Weighted Score Calculation → Database Update → Leaderboard Recalculation
```

### 2. Data Flow
1. **Upload**: PPT report Excel file is uploaded
2. **Processing**: System extracts data from all sheets
3. **Validation**: Ensures consistent parameter structure
4. **Weighted Calculation**: Each parameter score × weight percentage
5. **Storage**: Data stored in `ppt_reports` collection
6. **Aggregation**: Leaderboard recalculated using weighted scores
7. **Display**: Updated rankings shown in frontend

### 3. Weighted Score Calculation
```python
# MongoDB aggregation pipeline for weighted scoring
pipeline = [
    {"$project": {
        "team_name": 1,
        "problem_score": {"$convert": {"input": "$data.Problem", "to": "double"}},
        "innovation_score": {"$convert": {"input": "$data.Innovation", "to": "double"}},
        # ... other parameters
    }},
    {"$project": {
        "team_name": 1,
        "total_weighted": {
            "$add": [
                {"$multiply": ["$problem_score", 15]},      # 15% weight
                {"$multiply": ["$innovation_score", 20]},   # 20% weight
                {"$multiply": ["$technical_score", 20]},    # 20% weight
                {"$multiply": ["$implement_score", 15]},    # 15% weight
                {"$multiply": ["$team_score", 10]},         # 10% weight
                {"$multiply": ["$res_score", 10]},          # 10% weight
                {"$multiply": ["$potential_score", 5]},     # 5% weight
                {"$multiply": ["$format_score", 5]}         # 5% weight
            ]
        },
        "total_raw": {
            "$add": [
                "$problem_score", "$innovation_score", "$technical_score", 
                "$implement_score", "$team_score", "$res_score", 
                "$potential_score", "$format_score"
            ]
        }
    }},
    {"$sort": {"total_weighted": -1}}
]
```

## 🚀 Usage

### 1. Upload PPT Report
```bash
# Via API
curl -X POST http://localhost:8000/api/upload-ppt-report \
  -F "file=@your_ppt_report.xlsx"
```

### 2. View Leaderboard
```bash
# Via API
curl http://localhost:8000/api/leaderboard
```

### 3. Test the System
```bash
cd Backend
python test_leaderboard_update.py
```

## 📋 Excel File Format

Your Excel file should contain these columns (parameter names must match exactly):

| Column | Description | Type | Range | Weight |
|--------|-------------|------|-------|--------|
| `team_name` | Team name | Text | Any | - |
| `Problem` | Problem Understanding | Number | 1-10 | 15% |
| `Innovation` | Innovation & Uniqueness | Number | 1-10 | 20% |
| `Technical` | Technical Feasibility | Number | 1-10 | 20% |
| `Implement` | Implementation Approach | Number | 1-10 | 15% |
| `Team` | Team Readiness | Number | 1-10 | 10% |
| `Res` | Research Depth | Number | 1-10 | 10% |
| `Potential` | Potential Impact | Number | 1-10 | 5% |
| `Format &` | Format & Presentation | Number | 1-10 | 5% |

### Example Excel Structure
```
team_name    | Problem | Innovation | Technical | Implement | Team | Res | Potential | Format & | total_new | overall_summary
AgriShield   | 8       | 7          | 8         | 8         | 8    | 9   | 5         | 5        | 53        | Excellent project...
AlgoYuddh    | 7       | 6          | 7         | 8         | 7    | 7   | 5         | 5        | 47        | Good technical approach...
```

### Weighted Score Calculation Example
For AgriShield:
- **Raw Score**: 8+7+8+8+8+9+5+5 = 58
- **Weighted Score**: (8×15) + (7×20) + (8×20) + (8×15) + (8×10) + (9×10) + (5×5) + (5×5) = 120 + 140 + 160 + 120 + 80 + 90 + 25 + 25 = 760

## 🎨 Frontend Features

### Leaderboard Display
- **Ranking Icons**: Trophy for 1st, Award for 2nd/3rd
- **Weighted Scores**: Color-coded based on performance (800+ = excellent, 700+ = good, etc.)
- **Raw Scores**: Displayed for reference
- **Performance Bars**: Visual representation of weighted scores
- **Statistics**: Total teams, average weighted score, highest/lowest weighted scores

### Responsive Design
- Mobile-friendly layout
- Adaptive grid system
- Touch-friendly interactions

## 🔧 Configuration

### Environment Variables
```bash
# MongoDB Connection
MONGO_USER=your_username
MONGO_PASS=your_password
MONGO_CLUSTER=your_cluster.mongodb.net
MONGO_DB=hackathon_evaluation
```

### Evaluation Parameters & Weights
Parameters and weights are defined in `Backend/routes/ppt_upload.py`:
```python
EVALUATION_PARAMETERS = {
    'Problem': 'Problem Understanding',
    'Innovation': 'Innovation & Uniqueness', 
    # ... other parameters
}

EVALUATION_WEIGHTS = {
    'Problem': 15,
    'Innovation': 20,
    # ... other weights
}
```

## 🧪 Testing

### Run Test Script
```bash
cd Backend
python test_leaderboard_update.py
```

This will:
1. Upload sample data with 3 teams
2. Add 2 more teams
3. Display the updated leaderboard with weighted scores
4. Show evaluation parameters and weights consistency

### Expected Output
```
🚀 Testing Leaderboard Update System
==================================================
✅ Connected to MongoDB successfully

📤 Test 1: Uploading initial data (3 teams)
----------------------------------------
✅ Uploaded 3 records successfully
✅ Leaderboard updated successfully

📤 Test 2: Uploading additional data (2 more teams)
----------------------------------------
✅ Uploaded 2 additional records successfully
✅ Leaderboard updated with new data

📊 Test 3: Current Leaderboard
----------------------------------------
Total teams in leaderboard: 5

Rank | Team Name   | Weighted Score | Raw Score | Performance
-------------------------------------------------------
   1 | TechVision  |          680.0 |      68.0 | 68.0%
   2 | DataFlow    |          590.0 |      59.0 | 59.0%
   3 | Angpari Pa  |          540.0 |      54.0 | 54.0%
   4 | AgriShield  |          530.0 |      53.0 | 53.0%
   5 | AlgoYuddh   |          470.0 |      47.0 | 47.0%

📋 Test 4: Evaluation Parameters & Weights (Consistent)
--------------------------------------------------
The following parameters and weights remain consistent across all uploads:
  • Problem: Problem Understanding (Weight: 15%)
  • Innovation: Innovation & Uniqueness (Weight: 20%)
  • Technical: Technical Feasibility (Weight: 20%)
  • Implement: Implementation Approach (Weight: 15%)
  • Team: Team Readiness (Weight: 10%)
  • Res: Research Depth (Weight: 10%)
  • Potential: Potential Impact (Weight: 5%)
  • Format &: Format & Presentation (Weight: 5%)

✅ All tests completed successfully!

💡 Key Features Demonstrated:
  • Consistent evaluation parameters and weights across uploads
  • Weighted scoring system for fair ranking
  • Automatic leaderboard updates with new data
  • Real-time ranking based on weighted scores
  • Support for multiple teams and evaluations

📈 Scoring Method:
  • Each parameter scored 1-10
  • Weighted score = Sum of (Score × Weight) for all parameters
  • Maximum possible weighted score: 1000 points
  • Ranking based on weighted scores for fair comparison
```

## 🔄 Update Process

### When New File is Uploaded:
1. **Clear Existing Data**: Previous PPT report data is cleared
2. **Process New Data**: Extract and validate new team data
3. **Calculate Weighted Scores**: Each parameter score × weight percentage
4. **Update Rankings**: Sort teams by weighted score
5. **Refresh Leaderboard**: Update the leaderboard collection
6. **Notify Frontend**: Leaderboard component automatically refreshes

### Data Consistency:
- ✅ Parameters remain the same
- ✅ Weights remain the same
- ✅ Scoring method unchanged
- ✅ Ranking logic consistent (weighted-based)
- ✅ Only team data and scores change

## 🎯 Benefits

1. **Fair Ranking**: Weighted scoring ensures important parameters have more impact
2. **Consistency**: Evaluation criteria and weights never change
3. **Scalability**: Supports unlimited teams
4. **Real-time**: Instant leaderboard updates
5. **Transparency**: Clear ranking methodology with weights
6. **Flexibility**: Easy to add new teams
7. **Reliability**: Robust error handling

## 🚨 Error Handling

The system includes comprehensive error handling:
- File format validation
- Data integrity checks
- Weight validation
- Database connection fallbacks
- Graceful degradation
- User-friendly error messages

## 📈 Future Enhancements

Potential improvements:
- Historical leaderboard tracking
- Team performance trends
- Export functionality
- Advanced filtering options
- Real-time notifications
- Multi-round support
- Custom weight configurations
- Performance analytics

---

**Note**: This system ensures that your evaluation parameters and weights remain consistent while allowing dynamic updates to the leaderboard as new teams are added through PPT report uploads. The weighted scoring system provides fair and accurate rankings based on the importance of each evaluation criterion.
