// Authentication service
import apiClient from './api'

export const authService = {
  register: (username: string, email: string, password: string) =>
    apiClient.post('/auth/register', { username, email, password }),
  
  login: (username: string, password: string) =>
    apiClient.post('/auth/login', { username, password }),
  
  logout: () => {
    localStorage.removeItem('token')
    localStorage.removeItem('user')
  },
}
