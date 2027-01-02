import { createAsyncThunk, createSlice } from "@reduxjs/toolkit";
import { authService } from "../services/authService";
import type { LoginCredentials, RegisterPayload, User } from "../types/auth";

type AuthStatus = "idle" | "loading" | "authenticated" | "unauthenticated" | "failed";
interface AuthState { user: User | null; status: AuthStatus; error: string | null; initialized: boolean; }
const initialState: AuthState = { user: null, status: "idle", error: null, initialized: false };

export const bootstrapAuth = createAsyncThunk<User, void, { rejectValue: string }>("auth/bootstrap", async (_, { rejectWithValue }) => {
  try { return await authService.currentUser(); }
  catch { return rejectWithValue("No active session"); }
});
export const login = createAsyncThunk<User, LoginCredentials, { rejectValue: string }>("auth/login", async (payload, { rejectWithValue }) => {
  try { return await authService.login(payload); } catch (error) { return rejectWithValue(error instanceof Error ? error.message : "Unable to sign in."); }
});
export const register = createAsyncThunk<User, RegisterPayload, { rejectValue: string }>("auth/register", async (payload, { rejectWithValue }) => {
  try { return await authService.register(payload); } catch (error) { return rejectWithValue(error instanceof Error ? error.message : "Unable to create account."); }
});
export const logout = createAsyncThunk<void, void, { rejectValue: string }>("auth/logout", async (_, { rejectWithValue }) => {
  try { await authService.logout(); } catch (error) { return rejectWithValue(error instanceof Error ? error.message : "Unable to sign out."); }
});

const authSlice = createSlice({
  name: "auth", initialState,
  reducers: { clearAuthError(state) { state.error = null; } },
  extraReducers(builder) {
    builder
      .addCase(bootstrapAuth.pending, (state) => { state.status = "loading"; })
      .addCase(bootstrapAuth.fulfilled, (state, action) => { state.user = action.payload; state.status = "authenticated"; state.initialized = true; state.error = null; })
      .addCase(bootstrapAuth.rejected, (state) => { state.user = null; state.status = "unauthenticated"; state.initialized = true; })
      .addCase(login.pending, (state) => { state.status = "loading"; state.error = null; })
      .addCase(login.fulfilled, (state, action) => { state.user = action.payload; state.status = "authenticated"; state.error = null; })
      .addCase(login.rejected, (state, action) => { state.status = "unauthenticated"; state.error = action.payload ?? "Unable to sign in."; })
      .addCase(register.pending, (state) => { state.status = "loading"; state.error = null; })
      .addCase(register.fulfilled, (state, action) => { state.user = action.payload; state.status = "authenticated"; state.error = null; })
      .addCase(register.rejected, (state, action) => { state.status = "unauthenticated"; state.error = action.payload ?? "Unable to create account."; })
      .addCase(logout.fulfilled, (state) => { state.user = null; state.status = "unauthenticated"; state.error = null; })
      .addCase(logout.rejected, (state, action) => { state.error = action.payload ?? "Unable to sign out."; });
  },
});
export const { clearAuthError } = authSlice.actions;
export default authSlice.reducer;
