import React, { useState, useEffect } from 'react';

const DashboardPage = () => {
  const [stats, setStats] = useState({
    totalCases: 0,
    activeCases: 0,
    resolvedCases: 0
  });

  useEffect(() => {
    // Simulate loading stats
    setStats({
      totalCases: 150,
      activeCases: 45,
      resolvedCases: 105
    });
  }, []);

  return (
    <div className="dashboard-page">
      <h1>Dashboard</h1>
      <div className="stats-grid">
        <div className="stat-card">
          <h3>Total Cases</h3>
          <p className="stat-number">{stats.totalCases}</p>
        </div>
        <div className="stat-card">
          <h3>Active Cases</h3>
          <p className="stat-number">{stats.activeCases}</p>
        </div>
        <div className="stat-card">
          <h3>Resolved Cases</h3>
          <p className="stat-number">{stats.resolvedCases}</p>
        </div>
      </div>
    </div>
  );
};

export default DashboardPage;