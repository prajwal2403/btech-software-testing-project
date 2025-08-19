import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Types
export interface User {
  id: number;
  username: string;
  email: string;
  is_admin: boolean;
}

export interface LoginData {
  username: string;
  password: string;
}

export interface RegisterData {
  username: string;
  email: string;
  password: string;
}

export interface FeedbackData {
  user_id: number;
  service_type: string;
  rating: number;
  comments: string;
}

export interface Feedback {
  id: number;
  user_id: number;
  service_type: string;
  rating: number;
  comments: string;
  created_at: string;
}

// API functions
export const authAPI = {
  register: async (data: RegisterData) => {
    const formData = new FormData();
    Object.entries(data).forEach(([key, value]) => {
      formData.append(key, value);
    });
    const response = await api.post('/register', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  },

  login: async (data: LoginData) => {
    const formData = new FormData();
    formData.append('username', data.username);
    formData.append('password', data.password);
    const response = await api.post('/login', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  }
};

export const feedbackAPI = {
  submit: async (data: FeedbackData) => {
    const response = await api.post('/feedback', data);
    return response.data;
  },

  getAll: async (): Promise<Feedback[]> => {
    const response = await api.get('/feedback');
    return response.data;
  }
};

export const systemAPI = {
  getStatus: async () => {
    const response = await api.get('/database-status');
    return response.data;
  },

  getHealth: async () => {
    const response = await api.get('/health');
    return response.data;
  }
};

export default api;
