import { apiClient } from './apiClient';
import { API_ENDPOINTS } from '../../../shared/constants';
import { User, LoginForm, RegisterForm, Token } from '../../../shared/types';

class AuthService {
  async login(credentials: LoginForm): Promise<Token> {
    const formData = new FormData();
    formData.append('username', credentials.username);
    formData.append('password', credentials.password);

    return apiClient.post<Token>(API_ENDPOINTS.AUTH.LOGIN, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  }

  async register(userData: RegisterForm): Promise<Token> {
    return apiClient.post<Token>(API_ENDPOINTS.AUTH.REGISTER, userData);
  }

  async getCurrentUser(): Promise<User> {
    return apiClient.get<User>(API_ENDPOINTS.AUTH.ME);
  }

  async refreshToken(): Promise<Token> {
    return apiClient.post<Token>(API_ENDPOINTS.AUTH.REFRESH);
  }
}

export const authService = new AuthService();



