import type { ApiError } from "./types";

const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL ?? "/api/v1").replace(/\/$/, "");
let csrfToken: string | null = null;
let refreshPromise: Promise<boolean> | null = null;

type RequestOptions = Omit<RequestInit, "body"> & { body?: unknown; retryAuth?: boolean };

function readCookie(name: string): string | null {
  const prefix = `${name}=`;
  const item = document.cookie.split("; ").find((cookie) => cookie.startsWith(prefix));
  return item ? decodeURIComponent(item.slice(prefix.length)) : null;
}

async function getCsrfToken(): Promise<string> {
  if (csrfToken) return csrfToken;
  const response = await fetch(`${API_BASE_URL}/auth/csrf/`, { credentials: "include" });
  if (!response.ok) throw new Error("Unable to initialize secure session.");
  const payload = (await response.json()) as { csrfToken?: string };
  csrfToken = payload.csrfToken ?? readCookie("csrftoken");
  if (!csrfToken) throw new Error("The server did not provide a CSRF token.");
  return csrfToken;
}

async function refreshSession(): Promise<boolean> {
  if (!refreshPromise) {
    refreshPromise = (async () => {
      try {
        const token = await getCsrfToken();
        const response = await fetch(`${API_BASE_URL}/auth/refresh/`, {
          method: "POST",
          credentials: "include",
          headers: { "X-CSRFToken": token },
        });
        return response.ok;
      } catch {
        return false;
      } finally {
        refreshPromise = null;
      }
    })();
  }
  return refreshPromise;
}

async function send<T>(path: string, options: RequestOptions = {}, retried = false): Promise<T> {
  const { body, retryAuth = true, headers: suppliedHeaders, ...init } = options;
  const method = (init.method ?? "GET").toUpperCase();
  const headers = new Headers(suppliedHeaders);
  if (body !== undefined && !(body instanceof FormData)) headers.set("Content-Type", "application/json");
  if (["POST", "PUT", "PATCH", "DELETE"].includes(method)) headers.set("X-CSRFToken", await getCsrfToken());
  const response = await fetch(`${API_BASE_URL}${path.startsWith("/") ? path : `/${path}`}`, {
    ...init,
    method,
    headers,
    credentials: "include",
    body: body === undefined ? undefined : body instanceof FormData ? body : JSON.stringify(body),
  });
  if (response.status === 401 && retryAuth && !retried && !path.endsWith("/auth/refresh/")) {
    if (await refreshSession()) return send<T>(path, options, true);
  }
  if (!response.ok) {
    const payload = (await response.json().catch(() => ({}))) as ApiError;
    throw new Error(payload.detail ?? payload.message ?? "Something went wrong. Please try again.");
  }
  if (response.status === 204) return undefined as T;
  return (await response.json()) as T;
}

export const api = {
  get: <T>(path: string) => send<T>(path),
  post: <T>(path: string, body?: unknown) => send<T>(path, { method: "POST", body, retryAuth: false }),
  patch: <T>(path: string, body: unknown) => send<T>(path, { method: "PATCH", body }),
  delete: <T>(path: string) => send<T>(path, { method: "DELETE" }),
  clearCsrf: () => { csrfToken = null; },
};
