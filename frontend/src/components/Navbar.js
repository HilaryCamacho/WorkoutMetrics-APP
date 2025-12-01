import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import './Navbar.css';

const Navbar = ({ currentPage }) => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <nav className="navbar">
      <div className="nav-container">
        <div className="nav-logo">
          <h2>💪 WorkoutMetrics</h2>
        </div>
        <ul className="nav-menu">
          <li>
            <Link to="/dashboard" className={currentPage === 'dashboard' ? 'active' : ''}>
              Dashboard
            </Link>
          </li>
          <li>
            <Link to="/ejercicios" className={currentPage === 'ejercicios' ? 'active' : ''}>
              Ejercicios
            </Link>
          </li>
          <li>
            <Link to="/entrenamientos" className={currentPage === 'entrenamientos' ? 'active' : ''}>
              Entrenamientos
            </Link>
          </li>
          <li>
            <span className="user-name">{user?.first_name || user?.username}</span>
          </li>
          <li>
            <button onClick={handleLogout} className="btn-logout">
              Cerrar Sesión
            </button>
          </li>
        </ul>
      </div>
    </nav>
  );
};

export default Navbar;

