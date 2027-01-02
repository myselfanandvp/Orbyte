import { api } from "@/shared/api/http";
import { collectionItems, type Collection } from "@/shared/api/types";

export interface ResourceItem { id: number; name?: string; title?: string; email?: string; status?: string; role?: string; [key: string]: unknown; }
export interface DashboardData { employees: ResourceItem[]; projects: ResourceItem[]; sources: ResourceItem[]; departments: ResourceItem[]; }

export const dashboardService = {
  async load(): Promise<DashboardData> {
    const [employees, projects, sources, departments] = await Promise.all([
      api.get<Collection<ResourceItem>>("/directory/employees/"),
      api.get<Collection<ResourceItem>>("/projects/"),
      api.get<Collection<ResourceItem>>("/knowledge/sources/"),
      api.get<Collection<ResourceItem>>("/organizations/departments/"),
    ]);
    return { employees: collectionItems(employees), projects: collectionItems(projects), sources: collectionItems(sources), departments: collectionItems(departments) };
  },
};
