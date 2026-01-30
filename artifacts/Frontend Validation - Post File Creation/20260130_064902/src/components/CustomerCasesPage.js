import React, { useState } from 'react';

const CustomerCasesPage = () => {
  const [cases, setCases] = useState([
    { id: 1, title: 'Login Issue', status: 'Active', priority: 'High' },
    { id: 2, title: 'Payment Problem', status: 'Resolved', priority: 'Medium' },
    { id: 3, title: 'Feature Request', status: 'Open', priority: 'Low' }
  ]);

  return (
    <div className="customer-cases-page">
      <h1>Customer Cases</h1>
      <div className="cases-list">
        {cases.map(case_item => (
          <div key={case_item.id} className="case-card">
            <h3>{case_item.title}</h3>
            <p>Status: <span className={case_item.status.toLowerCase()}>{case_item.status}</span></p>
            <p>Priority: <span className={case_item.priority.toLowerCase()}>{case_item.priority}</span></p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default CustomerCasesPage;