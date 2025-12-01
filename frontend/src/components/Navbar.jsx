import { NavLink, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import './Navbar.css'

const Navbar = () => {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <nav className="navbar">
      <div className="nav-container">
        <div className="nav-logo">
          <h2>💪 WorkoutMetrics</h2>
        </div>
        <ul className="nav-menu">
          <li>
            <NavLink to="/dashboard" className={({ isActive }) => isActive ? 'active' : ''}>
              Dashboard
            </NavLink>
          </li>
          <li>
            <NavLink to="/ejercicios" className={({ isActive }) => isActive ? 'active' : ''}>
              Ejercicios
            </NavLink>
          </li>
          <li>
            <NavLink to="/entrenamientos" className={({ isActive }) => isActive ? 'active' : ''}>
              Entrenamientos
            </NavLink>
          </li>
          <li>
            <span className="user-name">{user?.first_name || user?.username}</span>
          </li>
          <li>
            <button onClick={handleLogout} className="logout-btn">
              Cerrar Sesión
            </button>
          </li>
        </ul>
      </div>
    </nav>
  )
}

export default Navbar

