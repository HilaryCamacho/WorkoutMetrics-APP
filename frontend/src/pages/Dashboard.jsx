import { useState, useEffect } from 'react'
import { useAuth } from '../context/AuthContext'
import Navbar from '../components/Navbar'
import { dashboardAPI, workoutsAPI, recordsAPI } from '../services/api'
import './Dashboard.css'

const Dashboard = () => {
  const { user } = useAuth()
  const [stats, setStats] = useState(null)
  const [recentWorkouts, setRecentWorkouts] = useState([])
  const [records, setRecords] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadDashboardData()
  }, [])

  const loadDashboardData = async () => {
    try {
      setLoading(true)
      
      const [dashboardRes, workoutsRes, recordsRes] = await Promise.all([
        dashboardAPI.getStats(90),
        workoutsAPI.getRecent(),
        recordsAPI.getAll()
      ])

      setStats(dashboardRes.data)
      setRecentWorkouts(workoutsRes.data.results || workoutsRes.data)
      setRecords(recordsRes.data.results || recordsRes.data)
    } catch (error) {
      console.error('Error cargando dashboard:', error)
    } finally {
      setLoading(false)
    }
  }

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('es-MX', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    })
  }

  const formatNumber = (number) => {
    return new Intl.NumberFormat('es-MX').format(number || 0)
  }

  if (loading) {
    return (
      <>
        <Navbar />
        <div className="loading">
          <div className="loading-spinner"></div>
          <p>Cargando dashboard...</p>
        </div>
      </>
    )
  }

  return (
    <>
      <Navbar />
      <div className="container main-content">
        <div className="page-header">
          <div>
            <h1>Dashboard</h1>
            <p className="user-greeting">Bienvenido de vuelta, {user?.first_name || user?.username}! 👋</p>
          </div>
        </div>

        {/* Estadísticas generales */}
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-icon">📊</div>
            <div className="stat-content">
              <h3>{formatNumber(stats?.total_workouts)}</h3>
              <p>Entrenamientos</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">💪</div>
            <div className="stat-content">
              <h3>{formatNumber(stats?.unique_exercises)}</h3>
              <p>Ejercicios realizados</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">🏋️</div>
            <div className="stat-content">
              <h3>{formatNumber(stats?.total_volume)}</h3>
              <p>Volumen total ({user?.preferred_unit || 'kg'})</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">🏆</div>
            <div className="stat-content">
              <h3>{formatNumber(records.length)}</h3>
              <p>Récords personales</p>
            </div>
          </div>
        </div>

        {/* Entrenamientos recientes */}
        <div className="section">
          <div className="section-header">
            <h2>Entrenamientos Recientes</h2>
            <a href="/entrenamientos" className="btn btn-secondary">Ver todos</a>
          </div>
          <div className="workouts-list">
            {recentWorkouts.length === 0 ? (
              <div className="empty-state">
                <div className="empty-state-icon">🏃</div>
                <p>No hay entrenamientos registrados aún</p>
                <a href="/entrenamientos" className="btn btn-primary">Crear primer entrenamiento</a>
              </div>
            ) : (
              recentWorkouts.slice(0, 5).map((workout) => (
                <div key={workout.id} className="workout-item">
                  <div className="workout-header">
                    <span className="workout-title">{workout.title}</span>
                    <span className="workout-date">{formatDate(workout.date)}</span>
                  </div>
                  <div className="workout-meta">
                    <span>⏱️ {workout.duration_minutes} min</span>
                    <span>💪 {workout.exercise_logs?.length || 0} ejercicios</span>
                    <span>🏋️ {formatNumber(workout.total_volume)} {user?.preferred_unit || 'kg'}</span>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>

        {/* Récords personales */}
        <div className="section">
          <div className="section-header">
            <h2>Récords Personales Recientes</h2>
          </div>
          <div className="records-list">
            {records.length === 0 ? (
              <div className="empty-state">
                <div className="empty-state-icon">🏆</div>
                <p>No hay récords registrados aún</p>
              </div>
            ) : (
              records.slice(0, 6).map((record) => (
                <div key={record.id} className="record-item">
                  <div className="record-exercise">{record.exercise_name}</div>
                  <div className="record-value">
                    {record.record_type === 'max_weight' && `${record.value} ${user?.preferred_unit || 'kg'}`}
                    {record.record_type === 'max_reps' && `${record.value} reps`}
                    {record.record_type === 'max_volume' && `${formatNumber(record.value)} ${user?.preferred_unit || 'kg'}`}
                    {record.record_type === 'estimated_1rm' && `${record.value} ${user?.preferred_unit || 'kg'}`}
                    {record.record_type === 'best_time' && `${record.value}s`}
                  </div>
                  <div className="record-type">
                    {record.record_type === 'max_weight' && 'Peso máximo'}
                    {record.record_type === 'max_reps' && 'Repeticiones máximas'}
                    {record.record_type === 'max_volume' && 'Volumen máximo'}
                    {record.record_type === 'estimated_1rm' && '1RM estimado'}
                    {record.record_type === 'best_time' && 'Mejor tiempo'}
                  </div>
                  <div className="record-date">{formatDate(record.achieved_date)}</div>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </>
  )
}

export default Dashboard

