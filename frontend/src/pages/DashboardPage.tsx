import { useEffect } from "react";
import { useAppDispatch, useAppSelector } from "@/app/hooks";
import { loadDashboard } from "@/features/dashboard";
import { Icon } from "@/shared/components/Icon";
import type { ResourceItem } from "@/features/dashboard";

const number = (value: number) => new Intl.NumberFormat("en").format(value);
const displayName = (item: ResourceItem) => {
  const name = item.name ?? item.title;
  return typeof name === "string" && name.trim() ? name : `Record #${item.id}`;
};

function SectionHeading({ eyebrow, title, action }: { eyebrow: string; title: string; action?: string }) {
  return <div className="mb-4 flex items-end justify-between gap-3">
    <div><p className="text-[11px] font-semibold uppercase tracking-[0.17em] text-primary">{eyebrow}</p><h2 className="mt-1 text-lg font-semibold tracking-tight text-on-surface">{title}</h2></div>
    {action && <span className="text-xs font-medium text-on-surface-variant">{action}</span>}
  </div>;
}

function EmptyState({ title, detail }: { title: string; detail: string }) {
  return <div className="rounded-xl border border-dashed border-outline-variant px-4 py-7 text-center">
    <p className="text-sm font-medium text-on-surface">{title}</p><p className="mt-1 text-xs leading-5 text-on-surface-variant">{detail}</p>
  </div>;
}

export function DashboardPage() {
  const dispatch = useAppDispatch();
  const { data, status, error } = useAppSelector((state) => state.dashboard);
  useEffect(() => { if (status === "idle") void dispatch(loadDashboard()); }, [dispatch, status]);

  const stats = [
    { label: "People", value: data?.employees.length ?? 0, icon: "users" as const, caption: "In your organization" },
    { label: "Active projects", value: data?.projects.filter((item) => item.status === "active").length ?? 0, icon: "folder" as const, caption: `${data?.projects.length ?? 0} total projects` },
    { label: "Knowledge sources", value: data?.sources.length ?? 0, icon: "book" as const, caption: "Connected sources" },
    { label: "Departments", value: data?.departments.length ?? 0, icon: "building" as const, caption: "Teams and structure" },
  ];

  return <div className="space-y-8">
    <section className="relative isolate overflow-hidden rounded-[1.75rem] border border-primary/15 bg-surface-container-low px-6 py-8 sm:px-9 sm:py-10">
      <div className="pointer-events-none absolute -right-16 -top-28 -z-10 size-80 rounded-full bg-primary/15 blur-3xl" />
      <div className="pointer-events-none absolute -bottom-32 left-[38%] -z-10 size-72 rounded-full bg-tertiary/15 blur-3xl" />
      <div className="max-w-2xl">
        <span className="inline-flex items-center gap-2 rounded-full border border-primary/25 bg-primary/10 px-3 py-1 text-[11px] font-semibold text-primary"><Icon name="spark" className="size-3.5" /> ORGANIZATIONAL INTELLIGENCE</span>
        <h2 className="mt-5 text-3xl font-semibold leading-tight tracking-tight text-on-surface sm:text-[2.65rem]">Your organization, <span className="text-primary">in focus.</span></h2>
        <p className="mt-3 max-w-xl text-sm leading-6 text-on-surface-variant sm:text-base">A connected view of your people, projects and knowledge. Find the context you need and move work forward with confidence.</p>
        <div className="mt-6 flex flex-wrap items-center gap-3">
          <a href="#workspace-overview" className="inline-flex items-center gap-2 rounded-xl bg-primary px-4 py-2.5 text-sm font-semibold text-on-primary transition duration-200 hover:-translate-y-0.5 hover:shadow-lg hover:shadow-primary/15">Explore workspace <Icon name="arrow" className="size-4" /></a>
          <span className="inline-flex items-center gap-2 rounded-xl border border-outline-variant bg-surface/70 px-4 py-2.5 text-xs font-medium text-on-surface-variant"><Icon name="shield" className="size-4 text-primary" /> Permission-aware by design</span>
        </div>
      </div>
      <div className="mt-8 grid max-w-xl grid-cols-3 gap-2 sm:mt-0 sm:absolute sm:bottom-8 sm:right-8 sm:w-[330px]">
        {["People", "Projects", "Knowledge"].map((label, index) => <div key={label} className="rounded-xl border border-outline-variant/80 bg-surface/75 p-3 backdrop-blur-sm transition duration-300 hover:-translate-y-1"><span className={`mb-3 block size-1.5 rounded-full ${index === 1 ? "bg-tertiary" : "bg-primary"}`} /><p className="text-xs font-semibold text-on-surface">{label}</p><p className="mt-0.5 text-[10px] text-on-surface-variant">Connected</p></div>)}
      </div>
    </section>

    <section id="workspace-overview" className="scroll-mt-24">
      <SectionHeading eyebrow="Workspace overview" title="At a glance" action="Live workspace data" />
      {status === "loading" && <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">{stats.map((item) => <div key={item.label} className="h-32 animate-pulse rounded-2xl border border-outline-variant bg-surface-container" />)}</div>}
      {status === "failed" && <div role="alert" className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-error/30 bg-error-container/40 p-5 text-sm"><span>{error ?? "Unable to load workspace data."}</span><button onClick={() => void dispatch(loadDashboard())} className="font-semibold text-primary underline underline-offset-4">Try again</button></div>}
      {status === "succeeded" && <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">{stats.map((item, index) => <article key={item.label} className="group rounded-2xl border border-outline-variant bg-surface-container p-5 transition duration-300 hover:-translate-y-1 hover:border-primary/40 hover:shadow-lg hover:shadow-primary/5" style={{ animationDelay: `${index * 70}ms` }}><div className="flex items-center justify-between"><span className="text-sm text-on-surface-variant">{item.label}</span><span className="grid size-9 place-items-center rounded-xl bg-primary/10 text-primary transition duration-300 group-hover:scale-105"><Icon name={item.icon} className="size-[18px]" /></span></div><p className="mt-4 text-3xl font-semibold tracking-tight tabular-nums text-on-surface">{number(item.value)}</p><p className="mt-1 text-xs text-on-surface-variant">{item.caption}</p></article>)}</div>}
    </section>

    <section className="grid gap-5 xl:grid-cols-[1.35fr_1fr]">
      <div className="min-w-0">
        <SectionHeading eyebrow="Work in motion" title="Your projects" action="From your project directory" />
        <div className="space-y-3">
          {status === "succeeded" && data?.projects.length ? data.projects.slice(0, 3).map((project) => <article key={project.id} className="group flex items-center gap-4 rounded-2xl border border-outline-variant bg-surface-container p-4 transition duration-300 hover:-translate-y-0.5 hover:border-primary/35"><span className="grid size-10 shrink-0 place-items-center rounded-xl bg-primary/10 text-primary"><Icon name="folder" className="size-[18px]" /></span><div className="min-w-0 flex-1"><p className="truncate text-sm font-semibold text-on-surface">{displayName(project)}</p><p className="mt-1 truncate text-xs text-on-surface-variant">{typeof project.description === "string" && project.description ? project.description : "Project workspace"}</p></div><span className="rounded-full border border-outline-variant px-2.5 py-1 text-[10px] font-semibold capitalize text-on-surface-variant">{typeof project.status === "string" ? project.status.replaceAll("_", " ") : "Project"}</span><Icon name="chevron" className="size-4 text-on-surface-variant transition group-hover:translate-x-0.5 group-hover:text-primary" /></article>) : status === "succeeded" ? <EmptyState title="No projects yet" detail="Projects assigned to your account will appear here." /> : <div className="h-36 animate-pulse rounded-2xl bg-surface-container" />}
        </div>
      </div>
      <div className="min-w-0">
        <SectionHeading eyebrow="Collective intelligence" title="Recently added knowledge" action="Knowledge sources" />
        <div className="space-y-3">
          {status === "succeeded" && data?.sources.length ? data.sources.slice(0, 3).map((source) => <article key={source.id} className="flex items-center gap-3 rounded-2xl border border-outline-variant bg-surface-container p-4"><span className="grid size-9 shrink-0 place-items-center rounded-xl bg-info-container text-info"><Icon name="book" className="size-4" /></span><div className="min-w-0 flex-1"><p className="truncate text-sm font-semibold text-on-surface">{displayName(source)}</p><p className="mt-1 text-xs capitalize text-on-surface-variant">{typeof source.status === "string" ? source.status : "Knowledge source"}</p></div></article>) : status === "succeeded" ? <EmptyState title="No knowledge sources connected" detail="When your organization adds policies and documents, they will be listed here." /> : <div className="h-36 animate-pulse rounded-2xl bg-surface-container" />}
        </div>
      </div>
    </section>

    <section className="grid gap-5 lg:grid-cols-3">
      <article className="rounded-2xl border border-outline-variant bg-surface-container p-5"><div className="flex items-center gap-2"><span className="grid size-8 place-items-center rounded-lg bg-primary/10 text-primary"><Icon name="users" className="size-4" /></span><h3 className="text-sm font-semibold">People in your organization</h3></div><p className="mt-3 text-sm leading-6 text-on-surface-variant">Discover colleagues, departments and reporting relationships from one connected directory.</p><p className="mt-4 text-xs font-medium text-primary">Directory data · {data?.employees.length ?? 0} records</p></article>
      <article className="rounded-2xl border border-outline-variant bg-surface-container p-5"><div className="flex items-center gap-2"><span className="grid size-8 place-items-center rounded-lg bg-info-container text-info"><Icon name="activity" className="size-4" /></span><h3 className="text-sm font-semibold">Recent conversations</h3></div><p className="mt-3 text-sm leading-6 text-on-surface-variant">Your AI Assistant conversation history will be available here once chat services are connected.</p><span className="mt-4 inline-flex rounded-full border border-outline-variant px-2.5 py-1 text-[10px] font-medium text-on-surface-variant">Coming with AI conversation API</span></article>
      <article className="rounded-2xl border border-outline-variant bg-surface-container p-5"><div className="flex items-center gap-2"><span className="grid size-8 place-items-center rounded-lg bg-warning-container text-warning"><Icon name="clock" className="size-4" /></span><h3 className="text-sm font-semibold">Requests and announcements</h3></div><p className="mt-3 text-sm leading-6 text-on-surface-variant">Employee requests, organization announcements and upcoming holidays will appear here when those modules are enabled.</p><span className="mt-4 inline-flex rounded-full border border-outline-variant px-2.5 py-1 text-[10px] font-medium text-on-surface-variant">Awaiting workflow APIs</span></article>
    </section>
  </div>;
}
