import React, { useState } from 'react';

const KnowledgeBasePage = () => {
  const [articles] = useState([
    { id: 1, title: 'Getting Started Guide', category: 'Tutorials' },
    { id: 2, title: 'Common Issues', category: 'Troubleshooting' },
    { id: 3, title: 'API Documentation', category: 'Reference' }
  ]);

  return (
    <div className="knowledge-base-page">
      <h1>Knowledge Base</h1>
      <div className="articles-grid">
        {articles.map(article => (
          <div key={article.id} className="article-card">
            <h3>{article.title}</h3>
            <p>Category: {article.category}</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default KnowledgeBasePage;