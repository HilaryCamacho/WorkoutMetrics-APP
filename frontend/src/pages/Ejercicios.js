import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import Modal from '../components/Modal';
import api from '../services/api';
import './Ejercicios.css';

const Ejercicios = () => {
  const [exercises, setExercises] = useState([]);
  const [categories, setCategories] = useState([]);
  const [muscleGroups, setMuscleGroups] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');
  const [filterCategory, setFilterCategory] = useState('');
  const [filterType, setFilterType] = useState('all');
  
  const [formData, setFormData] = useState({
    name: '',
    description: '',
    category: '',
    muscle_groups: [],
  });

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [exercisesData, categoriesData, muscleGroupsData] = await Promise.all([
        api.getExercises(),
        api.getCategories(),
        api.getMuscleGroups(),
      ]);

      setExercises(exercisesData.results || exercisesData);
      setCategories(categoriesData.results || categoriesData);
      setMuscleGroups(muscleGroupsData.results || muscleGroupsData);
    } catch (error) {
      console.error('Error cargando datos:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.createExercise(formData);
      setShowModal(false);
      resetForm();
      loadData();
    } catch (error) {
      console.error('Error creando ejercicio:', error);
      alert('Error al crear ejercicio');
    }
  };

  const handleDelete = async (id, isGlobal) => {
    if (isGlobal) {
      alert('No puedes eliminar ejercicios globales');
      return;
    }

    if (window.confirm('¿Estás seguro de eliminar este ejercicio?')) {
      try {
        await api.deleteExercise(id);
        loadData();
      } catch (error) {
        console.error('Error eliminando ejercicio:', error);
        alert('Error al eliminar ejercicio');
      }
    }
  };

  const resetForm = () => {
    setFormData({
      name: '',
      description: '',
      category: '',
      muscle_groups: [],
    });
  };

  const handleMuscleGroupToggle = (id) => {
    setFormData({
      ...formData,
      muscle_groups: formData.muscle_groups.includes(id)
        ? formData.muscle_groups.filter((mg) => mg !== id)
        : [...formData.muscle_groups, id],
    });
  };

  const filteredExercises = exercises.filter((exercise) => {
    const matchesSearch = exercise.name.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCategory = !filterCategory || exercise.category === parseInt(filterCategory);
    const matchesType =
      filterType === 'all' ||
      (filterType === 'global' && exercise.is_global) ||
      (filterType === 'custom' && !exercise.is_global);

    return matchesSearch && matchesCategory && matchesType;
  });

  if (loading) {
    return (
      <>
        <Navbar currentPage="ejercicios" />
        <div className="loading">
          <div className="spinner"></div>
          <p>Cargando ejercicios...</p>
        </div>
      </>
    );
  }

  return (
    <>
      <Navbar currentPage="ejercicios" />
      <div className="container main-content">
        <div className="page-header">
          <h1>Catálogo de Ejercicios</h1>
          <button className="btn btn-primary" onClick={() => setShowModal(true)}>
            + Crear Ejercicio
          </button>
        </div>

        {/* Filtros */}
        <div className="filters">
          <div className="filter-group">
            <label>Buscar:</label>
            <input
              type="text"
              placeholder="Buscar ejercicio..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
          </div>
          <div className="filter-group">
            <label>Categoría:</label>
            <select value={filterCategory} onChange={(e) => setFilterCategory(e.target.value)}>
              <option value="">Todas</option>
              {categories.map((cat) => (
                <option key={cat.id} value={cat.id}>
                  {cat.name}
                </option>
              ))}
            </select>
          </div>
          <div className="filter-group">
            <label>Tipo:</label>
            <select value={filterType} onChange={(e) => setFilterType(e.target.value)}>
              <option value="all">Todos</option>
              <option value="global">Globales</option>
              <option value="custom">Personalizados</option>
            </select>
          </div>
        </div>

        {/* Lista de ejercicios */}
        {filteredExercises.length > 0 ? (
          <div className="exercises-grid">
            {filteredExercises.map((exercise) => (
              <div key={exercise.id} className="exercise-card">
                <div className="exercise-header">
                  <span className="exercise-name">{exercise.name}</span>
                  <span className={`exercise-badge ${exercise.is_global ? 'badge-global' : 'badge-custom'}`}>
                    {exercise.is_global ? 'Global' : 'Personal'}
                  </span>
                </div>
                <p className="exercise-description">{exercise.description}</p>
                <div className="exercise-tags">
                  <span className="tag">{exercise.category_name}</span>
                  {exercise.muscle_group_names?.map((mg, idx) => (
                    <span key={idx} className="tag">
                      {mg}
                    </span>
                  ))}
                </div>
                {!exercise.is_global && (
                  <div className="exercise-actions">
                    <button
                      className="btn btn-danger btn-sm"
                      onClick={() => handleDelete(exercise.id, exercise.is_global)}
                    >
                      Eliminar
                    </button>
                  </div>
                )}
              </div>
            ))}
          </div>
        ) : (
          <div className="empty-state">
            <div className="empty-state-icon">🏋️</div>
            <p>No se encontraron ejercicios</p>
          </div>
        )}

        {/* Modal para crear ejercicio */}
        <Modal isOpen={showModal} onClose={() => { setShowModal(false); resetForm(); }} title="Crear Ejercicio">
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label htmlFor="name">Nombre del ejercicio</label>
              <input
                type="text"
                id="name"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                required
              />
            </div>
            <div className="form-group">
              <label htmlFor="description">Descripción</label>
              <textarea
                id="description"
                rows="3"
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              />
            </div>
            <div className="form-group">
              <label htmlFor="category">Categoría</label>
              <select
                id="category"
                value={formData.category}
                onChange={(e) => setFormData({ ...formData, category: e.target.value })}
                required
              >
                <option value="">Seleccionar...</option>
                {categories.map((cat) => (
                  <option key={cat.id} value={cat.id}>
                    {cat.name}
                  </option>
                ))}
              </select>
            </div>
            <div className="form-group">
              <label>Grupos musculares</label>
              <div className="checkbox-group">
                {muscleGroups.map((mg) => (
                  <label key={mg.id}>
                    <input
                      type="checkbox"
                      checked={formData.muscle_groups.includes(mg.id)}
                      onChange={() => handleMuscleGroupToggle(mg.id)}
                    />
                    {mg.name}
                  </label>
                ))}
              </div>
            </div>
            <div className="modal-actions">
              <button type="button" className="btn btn-secondary" onClick={() => { setShowModal(false); resetForm(); }}>
                Cancelar
              </button>
              <button type="submit" className="btn btn-primary">
                Guardar
              </button>
            </div>
          </form>
        </Modal>
      </div>
    </>
  );
};

export default Ejercicios;

