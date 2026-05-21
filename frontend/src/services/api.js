import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const chatWithAgent = async (message, formData) => {
  try {
    const response = await apiClient.post('/api/chat', {
      message,
      form_data: formData,
    });
    return response.data;
  } catch (error) {
    const backendMessage =
      error.response?.data?.detail ||
      error.response?.data?.error ||
      error.response?.data?.assistant_message;
    throw new Error(backendMessage || error.message || 'Failed to send message');
  }
};

export const getInteractions = async () => {
  try {
    const response = await apiClient.get('/api/interactions');
    return response.data;
  } catch (error) {
    throw new Error('Failed to fetch interactions');
  }
};

export const getInteractionById = async (id) => {
  try {
    const response = await apiClient.get(`/api/interactions/${id}`);
    return response.data;
  } catch (error) {
    throw new Error('Failed to fetch interaction');
  }
};

export default apiClient;
