import { useEffect, useMemo, useState } from "react";
import { useAppDispatch } from "@/app/hooks";
import { loadDashboard } from "@/features/dashboard/store/dashboardSlice";
import { useAppSelector } from "@/app/hooks";
import type { ResourceItem } from "@/features/dashboard/services/dashboardService";
import { Icon } from "@/shared/components/Icon";

const resourceConfig = {
  People: { title: "People directory", description: "The people and roles connected to your organization.", key: "employees" as const, icon: "users" as const },
  Projects: { title: "Projects", description: "A shared view of the work moving your organization forward.", key: "projects" as const, icon: "folder" as const },
  Knowledge: { title: "Knowledge sources", description: "The sources your organization can use to build shared context.", key: "sources" as const, icon: "book" as const },
  Departments: { title: "Departments", description: "The teams and departments that make up your organization.", key: "departments" as const, icon: "building" as const },
};

function displayValue(item: ResourceItem): string {
  const candidate = item.name ?? item.title ?? item.email;
  return typeof candidate === "string" && candidate.length > 0 ? candidate : `Record #${item.id}`;
}

export function ResourcePage({ section }: { section: keyof typeof resourceConfig }) {
  const dispatch = useAppDispatch();
  const config = resourceConfig[section];
  const { data, status, error } = useAppSelector((state) => state.dashboard);
  const [query, setQuery] = useState("");
  useEffect(() => { if (status === "idle") void dispatch(loadDashboard()); }, [dispatch, status]);
  const items = data?.[config.key] ?? [];
  const filtered = useMemo(() => items.filter((item) => {
    const searchText = [displayValue(item), item.email, item.status, item.role].filter((value): value is string => typeof value === "string").join(" ").toLowerCase();
    return searchText.includes(query.toLowerCase());
  }), [items, query]);
  return <section className="space-y-5">
    <div className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between"><div><p className="text-xs font-semibold uppercase tracking-[0.16em] text-primary">Organization workspace</p><h2 className="mt-1 text-xl font-semibold">{config.title}</h2><p className="mt-1 text-sm text-on-surface-variant">{config.description}</p></div><label className="relative block w-full sm:max-w-xs"><span className="sr-only">Search {section.toLowerCase()}</span><Icon name="search" className="absolute left-3 top-1/2 size-4 -translate-y-1/2 text-on-surface-variant" /><input value={query} onChange={(event) => setQuery(event.target.value)} placeholder={`Search ${section.toLowerCase()}…`} className="w-full rounded-xl border border-outline-variant bg-surface-container py-2.5 pl-9 pr-3 text-sm outline-none focus:border-primary focus:ring-2 focus:ring-primary/15" /></label></div>
    {status === "loading" && <div className="rounded-2xl border border-outline-variant bg-surface-container p-8 text-sm text-on-surface-variant">Loading {section.toLowerCase()}…</div>}
    {status === "failed" && <div role="alert" className="rounded-2xl border border-error/30 bg-error-container/40 p-5 text-sm">{error ?? "Unable to load this workspace."}</div>}
    {status === "succeeded" && <div className="overflow-hidden rounded-2xl border border-outline-variant bg-surface-container"><div className="flex items-center justify-between border-b border-outline-variant px-5 py-4"><div className="flex items-center gap-2"><span className="grid size-8 place-items-center rounded-lg bg-primary/10 text-primary"><Icon name={config.icon} className="size-4" /></span><span className="text-sm font-semibold">{filtered.length} {section.toLowerCase()}</span></div><span className="text-xs text-on-surface-variant">Synced from Orbyte API</span></div>
      {filtered.length === 0 ? <div className="px-5 py-14 text-center"><span className="mx-auto grid size-11 place-items-center rounded-xl bg-surface-bright text-on-surface-variant"><Icon name={config.icon} className="size-5" /></span><p className="mt-4 text-sm font-semibold">{query ? "No matching records" : `No ${section.toLowerCase()} yet`}</p><p className="mt-1 text-xs text-on-surface-variant">{query ? "Try another search term." : "Records will appear here when they are added to your organization."}</p></div> : <div className="divide-y divide-outline-variant">{filtered.map((item) => <article key={item.id} className="flex items-center gap-3 px-5 py-4 transition-colors hover:bg-surface-bright/50"><span className="grid size-9 place-items-center rounded-full bg-primary/10 text-xs font-bold uppercase text-primary">{displayValue(item).slice(0, 2)}</span><div className="min-w-0 flex-1"><p className="truncate text-sm font-medium">{displayValue(item)}</p><p className="mt-0.5 truncate text-xs text-on-surface-variant">{typeof item.email === "string" ? item.email : typeof item.role === "string" ? item.role.replaceAll("_", " ").toLowerCase() : `ID ${item.id}`}</p></div>{typeof item.status === "string" && <span className="rounded-full border border-outline-variant px-2.5 py-1 text-xs text-on-surface-variant">{item.status}</span>}<span className="text-xs tabular-nums text-on-surface-variant">#{item.id}</span></article>)}</div>}</div>}
  </section>;
}
