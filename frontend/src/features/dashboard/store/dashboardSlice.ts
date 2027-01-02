import { createAsyncThunk, createSlice } from "@reduxjs/toolkit";
import { dashboardService, type DashboardData } from "../services/dashboardService";

interface DashboardState { data: DashboardData | null; status: "idle" | "loading" | "succeeded" | "failed"; error: string | null; }
const initialState: DashboardState = { data: null, status: "idle", error: null };

export const loadDashboard = createAsyncThunk<DashboardData, void, { rejectValue: string }>("dashboard/load", async (_, { rejectWithValue }) => {
  try { return await dashboardService.load(); }
  catch (error) { return rejectWithValue(error instanceof Error ? error.message : "Unable to load workspace."); }
});
const dashboardSlice = createSlice({
  name: "dashboard", initialState, reducers: {},
  extraReducers(builder) {
    builder.addCase(loadDashboard.pending, (state) => { state.status = "loading"; state.error = null; })
      .addCase(loadDashboard.fulfilled, (state, action) => { state.status = "succeeded"; state.data = action.payload; })
      .addCase(loadDashboard.rejected, (state, action) => { state.status = "failed"; state.error = action.payload ?? "Unable to load workspace."; });
  },
});
export default dashboardSlice.reducer;
