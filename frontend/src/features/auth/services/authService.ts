import { api } from "@/shared/api/http";
import type { AuthResponse, LoginCredentials, RegisterPayload, User } from "../types/auth";

export const authService = {
  currentUser: async (): Promise<User> => (await api.get<AuthResponse>("/auth/me/")).user,
  login: async (credentials: LoginCredentials): Promise<User> => (await api.post<AuthResponse>("/auth/login/", credentials)).user,
  register: async (payload: RegisterPayload): Promise<User> => (await api.post<AuthResponse>("/auth/register/", payload)).user,
  logout: async (): Promise<void> => { await api.post<{ detail: string }>("/auth/logout/"); api.clearCsrf(); },
};
