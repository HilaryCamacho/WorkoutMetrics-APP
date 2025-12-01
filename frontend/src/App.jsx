import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider } from './context/AuthContext'
import PrivateRoute from './components/PrivateRoute'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'
import Ejercicios from './pages/Ejercicios'
import Entrenamientos from './pages/Entrenamientos'
import './App.css'

function App() {
  return (
    <AuthProvider>
      {/* Círculos decorativos de fondo */}
      <div className="bubble-decoration bubble-1"></div>
      <div className="bubble-decoration bubble-2"></div>
      <div className="bubble-decoration bubble-3"></div>
      <div className="bubble-decoration bubble-4"></div>
      
      <Router>
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route
            path="/dashboard"
            element={
              <PrivateRoute>
                <Dashboard />
              </PrivateRoute>
            }
          />
          <Route
            path="/ejercicios"
            element={
              <PrivateRoute>
                <Ejercicios />
              </PrivateRoute>
            }
          />
          <Route
            path="/entrenamientos"
            element={
              <PrivateRoute>
                <Entrenamientos />
              </PrivateRoute>
            }
          />
          <Route path="/" element={<Navigate to="/dashboard" replace />} />
        </Routes>
      </Router>
    </AuthProvider>
  )
}

export default App

