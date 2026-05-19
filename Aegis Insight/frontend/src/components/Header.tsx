import React from 'react';
import { Link } from 'react-router-dom';
import './Header.css';

const Header: React.FC = () => {
  return (
    <header className="header">
      <div className="header-container">
        <Link to="/" className="logo">
          <span className="logo-icon">⚔️</span>
          <h1>Aegis Insight</h1>
        </Link>
        <nav className="nav">
          <Link to="/">Dashboard</Link>
          <Link to="/upload">Upload Video</Link>
        </nav>
      </div>
    </header>
  );
};

export default Header;
