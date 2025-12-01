const API_BASE_URL = 'http://127.0.0.1:8000/api';

class WorkoutAPI {
  constructor() {
    this.baseUrl = API_BASE_URL;
  }

  getToken() {
    return localStorage.getItem('access_token');
  }

  getHeaders(includeAuth = true) {
    const headers = {
      'Content-Type': 'application/json',
    };
    
    if (includeAuth) {
      const token = this.getToken();
      if (token) {
        headers['Authorization'] = `Bearer ${token}`;
      }
    }
    
    return headers;
  }

  async handleResponse(response) {
    if (response.status === 401) {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      window.location.href = '/login';
      throw new Error('Sesión expirada');
    }

    if (response.status === 204) {
      return { success: true };
    }

    const data = await response.json();
    
    if (!response.ok) {
      throw data;
    }
    
    return data;
  }

  //AUTENTICACION
  
  async register(userData) {
    const response = await fetch(`${this.baseUrl}/auth/register/`, {
      method: 'POST',
      headers: this.getHeaders(false),
      body: JSON.stringify(userData),
    });
    return this.handleResponse(response);
  }

  async login(username, password) {
    const response = await fetch(`${this.baseUrl}/auth/login/`, {
      method: 'POST',
      headers: this.getHeaders(false),
      body: JSON.stringify({ username, password }),
    });
    const data = await this.handleResponse(response);
    
    if (data.access) {
      localStorage.setItem('access_token', data.access);
      localStorage.setItem('refresh_token', data.refresh);
    }
    
    return data;
  }

  logout() {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
  }

  //PERFIL
  
  async getProfile() {
    const response = await fetch(`${this.baseUrl}/profile/`, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  //EJERCICIOS
  
  async getExercises(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    const url = queryString ? `${this.baseUrl}/exercises/?${queryString}` : `${this.baseUrl}/exercises/`;
    
    const response = await fetch(url, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  async getExercise(id) {
    const response = await fetch(`${this.baseUrl}/exercises/${id}/`, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  async createExercise(exerciseData) {
    const response = await fetch(`${this.baseUrl}/exercises/`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify(exerciseData),
    });
    return this.handleResponse(response);
  }

  async deleteExercise(id) {
    const response = await fetch(`${this.baseUrl}/exercises/${id}/`, {
      method: 'DELETE',
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  //CATEGORIAS
  
  async getCategories() {
    const response = await fetch(`${this.baseUrl}/categories/`, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  //GRUPOS MUSCULARES
  
  async getMuscleGroups() {
    const response = await fetch(`${this.baseUrl}/muscle-groups/`, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  //ENTRENAMIENTOS
  
  async getWorkouts(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    const url = queryString ? `${this.baseUrl}/workouts/?${queryString}` : `${this.baseUrl}/workouts/`;
    
    const response = await fetch(url, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  async getWorkout(id) {
    const response = await fetch(`${this.baseUrl}/workouts/${id}/`, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  async createWorkout(workoutData) {
    const response = await fetch(`${this.baseUrl}/workouts/`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify(workoutData),
    });
    return this.handleResponse(response);
  }

  async deleteWorkout(id) {
    const response = await fetch(`${this.baseUrl}/workouts/${id}/`, {
      method: 'DELETE',
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  async getRecentWorkouts() {
    const response = await fetch(`${this.baseUrl}/workouts/recent/`, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  //RECORDS PERSONALES
  
  async getRecords(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    const url = queryString ? `${this.baseUrl}/records/?${queryString}` : `${this.baseUrl}/records/`;
    
    const response = await fetch(url, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }

  //DASHBOARD
  
  async getDashboard(days = 90) {
    const response = await fetch(`${this.baseUrl}/dashboard/?days=${days}`, {
      headers: this.getHeaders(),
    });
    return this.handleResponse(response);
  }
}

const workoutAPI = new WorkoutAPI();
export default workoutAPI;
