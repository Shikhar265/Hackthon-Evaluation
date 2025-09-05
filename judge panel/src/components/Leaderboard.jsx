import React, { useState, useEffect } from 'react';
import { Trophy, Search } from 'lucide-react';
import './Leaderboard.css';

const Leaderboard = () => {
  const [leaderboard, setLeaderboard] = useState([]);
  const [filteredLeaderboard, setFilteredLeaderboard] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [topN, setTopN] = useState(5);
  const [showCompleteList, setShowCompleteList] = useState(false);

  const fetchLeaderboard = async () => {
    try {
      setLoading(true);
      setError(null);
      
      const response = await fetch('http://localhost:8000/api/leaderboard');
      if (!response.ok) {
        throw new Error('Failed to fetch leaderboard');
      }
      
      const data = await response.json();
      
      if (data.success) {
        setLeaderboard(data.leaderboard || []);
        setFilteredLeaderboard(data.leaderboard || []);
      } else {
        throw new Error(data.message || 'Failed to fetch leaderboard');
      }
    } catch (err) {
      console.error('Error fetching leaderboard:', err);
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLeaderboard();
  }, []);

  // Filter and limit leaderboard based on search and settings
  useEffect(() => {
    let filtered = leaderboard;

    // Apply search filter
    if (searchTerm.trim()) {
      filtered = filtered.filter(team => 
        team.team_name.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    // Apply top N limit if not showing complete list
    if (!showCompleteList) {
      filtered = filtered.slice(0, topN);
    }

    setFilteredLeaderboard(filtered);
  }, [leaderboard, searchTerm, topN, showCompleteList]);

  const getRankIcon = (rank) => {
    switch (rank) {
      case 1:
        return <Trophy className="rank-icon gold" />;
      case 2:
        return <Trophy className="rank-icon silver" />;
      case 3:
        return <Trophy className="rank-icon bronze" />;
      default:
        return <span className="rank-number">{rank}</span>;
    }
  };

  const handleSearch = () => {
    // Search is handled by useEffect
  };

  if (loading) {
    return (
      <div className="leaderboard">
        <div className="loading-state">
          <p>Loading leaderboard...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="leaderboard">
        <div className="error-state">
          <p className="error-message">Error: {error}</p>
          <button className="btn btn-primary" onClick={fetchLeaderboard}>
            Try Again
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="leaderboard">
      {/* Header */}
      <div className="header">
        <div className="title-section">
          <Trophy className="trophy-icon" />
          <h1>Top PPT Leaderboard</h1>
        </div>
      </div>

      {/* Control Panel */}
      <div className="control-panel">
        <div className="search-section">
          <input
            type="text"
            placeholder="Enter team name"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="search-input"
          />
          <button className="search-btn" onClick={handleSearch}>
            <Search size={16} />
            Search
          </button>
        </div>

        <div className="filter-section">
          <div className="top-n-section">
            <label>Show Top N:</label>
            <input
              type="range"
              min="1"
              max="20"
              value={topN}
              onChange={(e) => setTopN(parseInt(e.target.value))}
              className="top-n-slider"
            />
            <span className="top-n-value">{topN}</span>
          </div>

          <div className="display-section">
            <label>Display:</label>
            <label className="checkbox-label">
              <input
                type="checkbox"
                checked={showCompleteList}
                onChange={(e) => setShowCompleteList(e.target.checked)}
              />
              Show complete list
            </label>
          </div>
        </div>
      </div>

      {/* Leaderboard Table */}
      <div className="table-container">
        <table className="leaderboard-table">
          <thead>
            <tr>
              <th>Rank</th>
              <th>Team</th>
              <th>Total</th>
            </tr>
          </thead>
          <tbody>
            {filteredLeaderboard.length === 0 ? (
              <tr>
                <td colSpan="3" className="no-data">
                  {searchTerm ? 'No teams found matching your search.' : 'No leaderboard data available.'}
                </td>
              </tr>
            ) : (
              filteredLeaderboard.map((team, index) => (
                <tr key={index} className="team-row">
                  <td className="rank-cell">
                    {getRankIcon(team.rank)}
                  </td>
                  <td className="team-cell">
                    {team.team_name}
                  </td>
                  <td className="total-cell">
                    {team.total_weighted}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Leaderboard;
