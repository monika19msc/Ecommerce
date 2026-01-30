import React, { useState, useEffect } from 'react';

const ReportsPage = () => {
  const [reports] = useState([
    { id: 1, name: 'Monthly Summary', type: 'Analytics', lastGenerated: '2024-01-15' },
    { id: 2, name: 'User Activity', type: 'Metrics', lastGenerated: '2024-01-14' },
    { id: 3, name: 'Performance Report', type: 'System', lastGenerated: '2024-01-13' }
  ]);

  return (
    <div className="reports-page">
      <h1>Reports</h1>
      <div className="reports-list">
        {reports.map(report => (
          <div key={report.id} className="report-card">
            <h3>{{report.name}}</h3>
            <p>Type: {{report.type}}</p>
            <p>Last Generated: {{report.lastGenerated}}</p>
          </div>
        ))}}
      </div>
    </div>
  );
}};

export default ReportsPage;