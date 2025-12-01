import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import Modal from '../components/Modal';
import api from '../services/api';
import './Entrenamientos.css';

const Entrenamientos = () => {
  const [workouts, setWorkouts] = useState([]);
  const [exercises, setExercises] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [selectedWorkout, setSelectedWorkout] = useState(null);
  const [showDetailModal, setShowDetailModal] = useState(false);

  const [formData, setFormData] = useState({
    title: '',
    date: new Date().toISOString().split('T')[0],
    duration_minutes: '',
    notes: '',
    exercise_logs: [],
  });

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [workoutsData, exercisesData] = await Promise.all([
        api.getWorkouts(),
        api.getExercises(),
      ]);

      setWorkouts(workoutsData.results || workoutsData);
      setExercises(exercisesData.results || exercisesData);
    } catch (error) {
      console.error('Error cargando datos:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.createWorkout(formData);
      setShowModal(false);
      resetForm();
      loadData();
    } catch (error) {
      console.error('Error creando entrenamiento:', error);
      alert('Error al crear entrenamiento. Revisa los datos.');
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('¿Estás seguro de eliminar este entrenamiento?')) {
      try {
        await api.deleteWorkout(id);
        loadData();
      } catch (error) {
        console.error('Error eliminando entrenamiento:', error);
        alert('Error al eliminar entrenamiento');
      }
    }
  };

  const viewWorkoutDetail = async (workout) => {
    try {
      const detailData = await api.getWorkout(workout.id);
      setSelectedWorkout(detailData);
      setShowDetailModal(true);
    } catch (error) {
      console.error('Error cargando detalle:', error);
    }
  };

  const resetForm = () => {
    setFormData({
      title: '',
      date: new Date().toISOString().split('T')[0],
      duration_minutes: '',
      notes: '',
      exercise_logs: [],
    });
  };

  const addExerciseLog = () => {
    setFormData({
      ...formData,
      exercise_logs: [
        ...formData.exercise_logs,
        {
          exercise: '',
          order: formData.exercise_logs.length + 1,
          notes: '',
          sets: [{ set_number: 1, reps: 0, weight: 0 }],
        },
      ],
    });
  };

  const removeExerciseLog = (index) => {
    const newLogs = formData.exercise_logs.filter((_, i) => i !== index);
    setFormData({ ...formData, exercise_logs: newLogs });
  };

  const updateExerciseLog = (index, field, value) => {
    const newLogs = [...formData.exercise_logs];
    newLogs[index][field] = value;
    setFormData({ ...formData, exercise_logs: newLogs });
  };

  const addSet = (exerciseIndex) => {
    const newLogs = [...formData.exercise_logs];
    const currentSets = newLogs[exerciseIndex].sets;
    newLogs[exerciseIndex].sets = [
      ...currentSets,
      { set_number: currentSets.length + 1, reps: 0, weight: 0 },
    ];
    setFormData({ ...formData, exercise_logs: newLogs });
  };

  const removeSet = (exerciseIndex, setIndex) => {
    const newLogs = [...formData.exercise_logs];
    newLogs[exerciseIndex].sets = newLogs[exerciseIndex].sets.filter((_, i) => i !== setIndex);
    setFormData({ ...formData, exercise_logs: newLogs });
  };

  const updateSet = (exerciseIndex, setIndex, field, value) => {
    const newLogs = [...formData.exercise_logs];
    newLogs[exerciseIndex].sets[setIndex][field] = value;
    setFormData({ ...formData, exercise_logs: newLogs });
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
        <Navbar currentPage="entrenamientos" />
        <div className="loading">
          <div className="spinner"></div>
          <p>Cargando entrenamientos...</p>
        </div>
      </>
    );
  }

  return (
    <>
      <Navbar currentPage="entrenamientos" />
      <div className="container main-content">
        <div className="page-header">
          <h1>Mis Entrenamientos</h1>
          <button className="btn btn-primary" onClick={() => setShowModal(true)}>
            + Nuevo Entrenamiento
          </button>
        </div>

        {/* Lista de entrenamientos */}
        {workouts.length > 0 ? (
          <div className="workouts-list">
            {workouts.map((workout) => (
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
                {workout.notes && <p className="workout-notes">{workout.notes}</p>}
                <div className="workout-actions">
                  <button className="btn btn-secondary btn-sm" onClick={() => viewWorkoutDetail(workout)}>
                    Ver Detalle
                  </button>
                  <button className="btn btn-danger btn-sm" onClick={() => handleDelete(workout.id)}>
                    Eliminar
                  </button>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="empty-state">
            <div className="empty-state-icon">🏃</div>
            <p>No tienes entrenamientos registrados</p>
            <button className="btn btn-primary" onClick={() => setShowModal(true)}>
              Crear mi primer entrenamiento
            </button>
          </div>
        )}

        {/* Modal para crear entrenamiento */}
        <Modal isOpen={showModal} onClose={() => { setShowModal(false); resetForm(); }} title="Nuevo Entrenamiento">
          <form onSubmit={handleSubmit}>
            <div className="form-row">
              <div className="form-group">
                <label htmlFor="title">Título</label>
                <input
                  type="text"
                  id="title"
                  value={formData.title}
                  onChange={(e) => setFormData({ ...formData, title: e.target.value })}
                  required
                />
              </div>
              <div className="form-group">
                <label htmlFor="date">Fecha</label>
                <input
                  type="date"
                  id="date"
                  value={formData.date}
                  onChange={(e) => setFormData({ ...formData, date: e.target.value })}
                  required
                />
              </div>
              <div className="form-group">
                <label htmlFor="duration">Duración (min)</label>
                <input
                  type="number"
                  id="duration"
                  min="1"
                  value={formData.duration_minutes}
                  onChange={(e) => setFormData({ ...formData, duration_minutes: e.target.value })}
                />
              </div>
            </div>

            <div className="form-group">
              <label htmlFor="notes">Notas</label>
              <textarea
                id="notes"
                rows="2"
                value={formData.notes}
                onChange={(e) => setFormData({ ...formData, notes: e.target.value })}
              />
            </div>

            <div className="exercises-section">
              <div className="section-header">
                <h3>Ejercicios</h3>
                <button type="button" className="btn btn-secondary btn-sm" onClick={addExerciseLog}>
                  + Agregar Ejercicio
                </button>
              </div>

              {formData.exercise_logs.map((log, exerciseIndex) => (
                <div key={exerciseIndex} className="exercise-log-item">
                  <div className="exercise-log-header">
                    <select
                      value={log.exercise}
                      onChange={(e) => updateExerciseLog(exerciseIndex, 'exercise', parseInt(e.target.value))}
                      required
                    >
                      <option value="">Seleccionar ejercicio...</option>
                      {exercises.map((ex) => (
                        <option key={ex.id} value={ex.id}>
                          {ex.name}
                        </option>
                      ))}
                    </select>
                    <button
                      type="button"
                      className="btn-remove"
                      onClick={() => removeExerciseLog(exerciseIndex)}
                    >
                      ×
                    </button>
                  </div>

                  <div className="sets-container">
                    <div className="sets-header">
                      <span>Serie</span>
                      <span>Reps</span>
                      <span>Peso (kg)</span>
                      <span></span>
                    </div>
                    {log.sets.map((set, setIndex) => (
                      <div key={setIndex} className="set-row">
                        <span className="set-number">{set.set_number}</span>
                        <input
                          type="number"
                          min="0"
                          value={set.reps}
                          onChange={(e) => updateSet(exerciseIndex, setIndex, 'reps', parseInt(e.target.value) || 0)}
                          required
                        />
                        <input
                          type="number"
                          min="0"
                          step="0.5"
                          value={set.weight}
                          onChange={(e) => updateSet(exerciseIndex, setIndex, 'weight', parseFloat(e.target.value) || 0)}
                          required
                        />
                        <button
                          type="button"
                          className="btn-remove"
                          onClick={() => removeSet(exerciseIndex, setIndex)}
                        >
                          ×
                        </button>
                      </div>
                    ))}
                    <button type="button" className="btn btn-secondary btn-sm" onClick={() => addSet(exerciseIndex)}>
                      + Serie
                    </button>
                  </div>
                </div>
              ))}

              {formData.exercise_logs.length === 0 && (
                <p className="empty-exercises">No hay ejercicios agregados</p>
              )}
            </div>

            <div className="modal-actions">
              <button type="button" className="btn btn-secondary" onClick={() => { setShowModal(false); resetForm(); }}>
                Cancelar
              </button>
              <button type="submit" className="btn btn-primary" disabled={formData.exercise_logs.length === 0}>
                Guardar Entrenamiento
              </button>
            </div>
          </form>
        </Modal>

        {/* Modal de detalle */}
        <Modal
          isOpen={showDetailModal}
          onClose={() => { setShowDetailModal(false); setSelectedWorkout(null); }}
          title={selectedWorkout?.title || 'Detalle del Entrenamiento'}
        >
          {selectedWorkout && (
            <div className="workout-detail">
              <div className="detail-info">
                <p><strong>Fecha:</strong> {formatDate(selectedWorkout.date)}</p>
                <p><strong>Duración:</strong> {selectedWorkout.duration_minutes} minutos</p>
                <p><strong>Volumen Total:</strong> {Math.round(selectedWorkout.total_volume)} kg</p>
                {selectedWorkout.notes && <p><strong>Notas:</strong> {selectedWorkout.notes}</p>}
              </div>

              <h3>Ejercicios Realizados</h3>
              {selectedWorkout.exercise_logs?.map((log, index) => (
                <div key={index} className="exercise-detail">
                  <h4>{log.exercise_name}</h4>
                  <table className="sets-table">
                    <thead>
                      <tr>
                        <th>Serie</th>
                        <th>Reps</th>
                        <th>Peso (kg)</th>
                        <th>Volumen</th>
                      </tr>
                    </thead>
                    <tbody>
                      {log.sets.map((set, idx) => (
                        <tr key={idx}>
                          <td>{set.set_number}</td>
                          <td>{set.reps}</td>
                          <td>{set.weight}</td>
                          <td>{(set.reps * set.weight).toFixed(1)} kg</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                  <p className="exercise-volume">
                    <strong>Volumen del ejercicio:</strong> {Math.round(log.total_volume)} kg
                  </p>
                </div>
              ))}
            </div>
          )}
        </Modal>
      </div>
    </>
  );
};

export default Entrenamientos;

