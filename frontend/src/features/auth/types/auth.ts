export interface User {
  id: number;
  email: string;
  first_name: string;
  last_name: string;
  role: string;
  job_title: string;
  organization: number | null;
  date_joined: string;
}

export interface AuthResponse {
  user: User;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterPayload extends LoginCredentials {
  organization_name: string;
  first_name: string;
  last_name: string;
}
