import React, { createContext, useState, useContext, useEffect } from 'react';
import api from '../services/api';

const AuthContext = createContext();

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth debe ser usado dentro de un AuthProvider');
  }
  return context;
};

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    checkAuth();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const checkAuth = async () => {
    const token = localStorage.getItem('access_token');
    if (token) {
      try {
        const profile = await api.getProfile();
        setUser(profile);
      } catch (error) {
        console.error('Error al verificar autenticación:', error);
        logout();
      }
    }
    setLoading(false);
  };

  const login = async (username, password) => {
    await api.login(username, password);
    const profile = await api.getProfile();
    setUser(profile);
  };

  const register = async (userData) => {
    await api.register(userData);
    await api.login(userData.username, userData.password);
    const profile = await api.getProfile();
    setUser(profile);
  };

  const logout = () => {
    api.logout();
    setUser(null);
  };

  const value = {
    user,
    login,
    register,
    logout,
    isAuthenticated: !!user,
    loading,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

