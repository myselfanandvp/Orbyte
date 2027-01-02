import { useEffect } from "react";
import { useAppDispatch, useAppSelector } from "@/app/hooks";
import { loadDashboard } from "@/features/dashboard/store/dashboardSlice";
import { Icon } from "@/shared/components/Icon";

const formatCount = (value: number) => new Intl.NumberFormat("en").format(value);

export function DashboardPage() {
  const dispatch = useAppDispatch();
  const { data, status, error } = useAppSelector((state) => state.dashboard);
  useEffect(() => { if (status === "idle") void dispatch(loadDashboard()); }, [dispatch, status]);

  const stats = [
    { label: "People", value: data?.employees.length ?? 0, icon: "users" as const, note: "Across your organization" },
    { label: "Active projects", value: data?.projects.length ?? 0, icon: "folder" as const, note: "Your work in motion" },
    { label: "Knowledge sources", value: data?.sources.length ?? 0, icon: "book" as const, note: "Collective intelligence" },
    { label: "Departments", value: data?.departments.length ?? 0, icon: "building" as const, note: "Teams and structure" },
  ];
  return <div className="space-y-8">
    <section className="relative overflow-hidden rounded-[1.75rem] border border-outline-variant bg-brand-glow bg-surface-container-low p-7 sm:p-9">
      <div className="pointer-events-none absolute -right-20 -top-28 size-80 rounded-full bg-primary/15 blur-3xl" />
      <div className="pointer-events-none absolute -bottom-28 left-1/3 size-64 rounded-full bg-tertiary/15 blur-3xl" />
      <div className="relative max-w-2xl">
        <span className="inline-flex items-center gap-2 rounded-full border border-primary/25 bg-primary/10 px-3 py-1 text-xs font-semibold text-primary"><Icon name="spark" className="size-3.5" /> Organizational intelligence</span>
        <h2 className="mt-5 text-3xl font-semibold tracking-tight text-on-surface sm:text-4xl">Your work, <span className="text-primary">in focus.</span></h2>
        <p className="mt-3 max-w-xl text-sm leading-6 text-on-surface-variant sm:text-base">A clear view of your people, projects and knowledge. Bring your organization together and make better decisions with confidence.</p>
        <div className="mt-6 flex flex-wrap gap-3"><a href="#workspace" className="inline-flex items-center gap-2 rounded-xl bg-primary px-4 py-2.5 text-sm font-semibold text-on-primary transition-transform duration-200 hover:-translate-y-0.5">Explore workspace <Icon name="arrow" className="size-4" /></a><span className="inline-flex items-center gap-2 rounded-xl border border-outline-variant bg-surface/70 px-4 py-2.5 text-sm text-on-surface-variant"><Icon name="shield" className="size-4 text-primary" /> Private by design</span></div>
      </div>
    </section>
    <section id="workspace">
      <div className="mb-4 flex items-end justify-between gap-4"><div><p className="text-xs font-semibold uppercase tracking-[0.18em] text-primary">Workspace overview</p><h2 className="mt-1 text-xl font-semibold text-on-surface">At a glance</h2></div><span className="text-xs text-on-surface-variant">Live from your workspace</span></div>
      {status === "loading" && <div aria-label="Loading workspace data" className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">{stats.map((item) => <div key={item.label} className="h-32 animate-pulse rounded-2xl border border-outline-variant bg-surface-container" />)}</div>}
      {status === "failed" && <div role="alert" className="rounded-2xl border border-error/30 bg-error-container/40 p-5 text-sm text-on-surface">{error}. Check that the Orbyte API is running and try again. <button onClick={() => void dispatch(loadDashboard())} className="ml-2 font-semibold text-primary underline">Retry</button></div>}
      {status === "succeeded" && <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">{stats.map((item) => <article key={item.label} className="rounded-2xl border border-outline-variant bg-surface-container p-5 transition-all duration-200 hover:-translate-y-1 hover:border-primary/40"><div className="flex items-center justify-between"><span className="text-sm text-on-surface-variant">{item.label}</span><span className="grid size-9 place-items-center rounded-xl bg-primary/10 text-primary"><Icon name={item.icon} className="size-[18px]" /></span></div><p className="mt-4 text-3xl font-semibold tracking-tight tabular-nums text-on-surface">{formatCount(item.value)}</p><p className="mt-1 text-xs text-on-surface-variant">{item.note}</p></article>)}</div>}
    </section>
    <section className="grid gap-4 xl:grid-cols-[1.4fr_1fr]">
      <div className="rounded-2xl border border-outline-variant bg-surface-container p-5 sm:p-6"><div className="flex items-center justify-between"><div><p className="text-xs font-semibold uppercase tracking-[0.16em] text-primary">Workspace pulse</p><h2 className="mt-1 text-lg font-semibold text-on-surface">Your organization</h2></div><Icon name="activity" className="size-5 text-primary" /></div>
        {status === "succeeded" && data ? <div className="mt-6 space-y-4">{[{label:"People in your directory",count:data.employees.length,icon:"users" as const},{label:"Projects in your workspace",count:data.projects.length,icon:"folder" as const},{label:"Knowledge sources connected",count:data.sources.length,icon:"book" as const}].map((item) => <div key={item.label} className="flex items-center gap-3"><span className="grid size-9 place-items-center rounded-xl bg-surface-bright text-primary"><Icon name={item.icon} className="size-4" /></span><span className="flex-1 text-sm text-on-surface">{item.label}</span><span className="text-sm font-semibold tabular-nums text-on-surface">{item.count}</span></div>)}</div> : <p className="mt-6 text-sm text-on-surface-variant">Workspace activity will appear here once data is available.</p>}
      </div>
      <div className="relative overflow-hidden rounded-2xl border border-primary/20 bg-primary/10 p-5 sm:p-6"><div className="pointer-events-none absolute -right-12 -top-12 size-40 rounded-full bg-tertiary/20 blur-3xl" /><div className="relative"><span className="grid size-10 place-items-center rounded-xl bg-primary text-on-primary"><Icon name="spark" className="size-5" /></span><h2 className="mt-5 text-lg font-semibold text-on-surface">Make knowledge useful</h2><p className="mt-2 text-sm leading-6 text-on-surface-variant">Connect your team's knowledge sources and make information easier to discover across your organization.</p><div className="mt-5 inline-flex items-center gap-2 text-sm font-semibold text-primary">Knowledge workspace <Icon name="arrow" className="size-4" /></div></div></div>
    </section>
  </div>;
}
