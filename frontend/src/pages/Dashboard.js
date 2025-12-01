import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import api from '../services/api';
import './Dashboard.css';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [recentWorkouts, setRecentWorkouts] = useState([]);
  const [records, setRecords] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      const [dashboardData, workoutsData, recordsData] = await Promise.all([
        api.getDashboard(90),
        api.getRecentWorkouts(),
        api.getRecords({ limit: 6 }),
      ]);

      setStats(dashboardData);
      setRecentWorkouts(workoutsData.results || workoutsData);
      setRecords(recordsData.results || recordsData);
    } catch (error) {
      console.error('Error cargando dashboard:', error);
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('es-MX', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
    });
  };

  if (loading) {
    return (
      <>
        <Navbar currentPage="dashboard" />
        <div className="loading">
          <div className="spinner"></div>
          <p>Cargando dashboard...</p>
        </div>
      </>
    );
  }

  return (
    <>
      <Navbar currentPage="dashboard" />
      <div className="container main-content">
        <div className="page-header">
          <div>
            <h1>Dashboard</h1>
            <p className="subtitle">Bienvenido de vuelta</p>
          </div>
        </div>

        {/* Estadísticas generales */}
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-icon">📊</div>
            <div className="stat-content">
              <h3>{stats?.total_workouts || 0}</h3>
              <p>Entrenamientos</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">💪</div>
            <div className="stat-content">
              <h3>{stats?.total_exercise_logs || 0}</h3>
              <p>Ejercicios realizados</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">🏋️</div>
            <div className="stat-content">
              <h3>{Math.round(stats?.total_volume || 0)}</h3>
              <p>Volumen total (kg)</p>
            </div>
          </div>
          <div className="stat-card">
            <div className="stat-icon">🏆</div>
            <div className="stat-content">
              <h3>{stats?.personal_records || 0}</h3>
              <p>Récords personales</p>
            </div>
          </div>
        </div>

        {/* Entrenamientos recientes */}
        <div className="section">
          <div className="section-header">
            <h2>Entrenamientos Recientes</h2>
          </div>
          {recentWorkouts.length > 0 ? (
            <div className="workouts-list">
              {recentWorkouts.slice(0, 5).map((workout) => (
                <div key={workout.id} className="workout-item">
                  <div className="workout-header">
                    <span className="workout-title">{workout.title}</span>
                    <span className="workout-date">{formatDate(workout.date)}</span>
                  </div>
                  <div className="workout-meta">
                    <span>⏱️ {workout.duration_minutes} min</span>
                    <span>💪 {workout.total_exercises} ejercicios</span>
                    <span>🏋️ {Math.round(workout.total_volume)} kg</span>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="empty-state">
              <div className="empty-state-icon">🏃</div>
              <p>No tienes entrenamientos recientes</p>
            </div>
          )}
        </div>

        {/* Récords personales */}
        <div className="section">
          <div className="section-header">
            <h2>Récords Personales</h2>
          </div>
          {records.length > 0 ? (
            <div className="records-grid">
              {records.map((record) => (
                <div key={record.id} className="record-card">
                  <div className="record-exercise">{record.exercise_name}</div>
                  <div className="record-value">
                    {record.record_type === 'weight' && `${record.value} kg`}
                    {record.record_type === 'reps' && `${record.value} reps`}
                    {record.record_type === 'volume' && `${Math.round(record.value)} kg`}
                    {record.record_type === 'estimated_1rm' && `${Math.round(record.value)} kg (1RM)`}
                  </div>
                  <div className="record-date">{formatDate(record.date_achieved)}</div>
                </div>
              ))}
            </div>
          ) : (
            <div className="empty-state">
              <div className="empty-state-icon">🏆</div>
              <p>Aún no tienes récords personales</p>
            </div>
          )}
        </div>
      </div>
    </>
  );
};

export default Dashboard;

