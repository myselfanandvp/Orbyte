import { useEffect, useState } from "react";
import { useAppDispatch, useAppSelector } from "@/app/hooks";
import { bootstrapAuth, logout } from "@/features/auth/store/authSlice";
import { AuthScreen } from "@/features/auth/components/AuthScreen";
import { DashboardPage } from "@/pages/DashboardPage";
import { ResourcePage } from "@/pages/ResourcePage";
import { Icon } from "@/shared/components/Icon";

const navigation = [
  { label: "Overview", icon: "grid" as const },
  { label: "People", icon: "users" as const },
  { label: "Projects", icon: "folder" as const },
  { label: "Knowledge", icon: "book" as const },
  { label: "Departments", icon: "building" as const },
];

function WorkspaceShell() {
  const dispatch = useAppDispatch();
  const user = useAppSelector((state) => state.auth.user);
  const [active, setActive] = useState("Overview");
  const [mobileOpen, setMobileOpen] = useState(false);
  const initials = `${user?.first_name?.[0] ?? ""}${user?.last_name?.[0] ?? ""}`.toUpperCase() || "U";
  return <div className="min-h-screen bg-background text-on-background">
    {mobileOpen && <button aria-label="Close navigation" onClick={() => setMobileOpen(false)} className="fixed inset-0 z-30 bg-inverse-surface/50 lg:hidden" />}
    <aside className={`fixed inset-y-0 left-0 z-40 flex w-[248px] flex-col border-r border-outline-variant bg-surface-container-low transition-transform duration-200 lg:translate-x-0 ${mobileOpen ? "translate-x-0" : "-translate-x-full"}`}>
      <div className="flex h-16 items-center gap-3 border-b border-outline-variant px-6"><span className="grid size-9 place-items-center rounded-xl bg-primary text-on-primary"><Icon name="grid" className="size-[18px]" /></span><span className="text-lg font-semibold tracking-tight">orbyte</span><span className="ml-auto rounded-md border border-outline-variant px-2 py-1 text-[10px] font-semibold uppercase tracking-wider text-on-surface-variant">Beta</span></div>
      <div className="px-4 pt-6"><p className="px-3 text-[10px] font-semibold uppercase tracking-[0.18em] text-on-surface-variant">Workspace</p><div className="mt-3 flex items-center gap-3 rounded-xl border border-outline-variant bg-surface p-3"><span className="grid size-9 place-items-center rounded-lg bg-primary/10 text-primary"><Icon name="building" className="size-4" /></span><div className="min-w-0"><p className="truncate text-sm font-semibold">Your organization</p><p className="text-xs text-on-surface-variant">Organization space</p></div><Icon name="chevron" className="ml-auto size-4 text-on-surface-variant" /></div></div>
      <nav aria-label="Main navigation" className="mt-7 flex-1 px-4"><p className="px-3 text-[10px] font-semibold uppercase tracking-[0.18em] text-on-surface-variant">Manage</p><div className="mt-3 space-y-1">{navigation.map((item) => <button key={item.label} onClick={() => { setActive(item.label); setMobileOpen(false); }} className={`flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-left text-sm transition-colors ${active === item.label ? "bg-primary/10 font-semibold text-primary" : "text-on-surface-variant hover:bg-surface-container hover:text-on-surface"}`}><Icon name={item.icon} className="size-[18px]" />{item.label}{active === item.label && <span className="ml-auto size-1.5 rounded-full bg-primary" />}</button>)}</div></nav>
      <div className="border-t border-outline-variant p-4"><div className="flex items-center gap-3 rounded-xl p-2"><span className="grid size-9 place-items-center rounded-full bg-primary/15 text-xs font-bold text-primary">{initials}</span><div className="min-w-0 flex-1"><p className="truncate text-sm font-semibold">{user?.first_name} {user?.last_name}</p><p className="truncate text-xs text-on-surface-variant">{user?.role?.replaceAll("_", " ").toLowerCase()}</p></div><button title="Sign out" aria-label="Sign out" onClick={() => void dispatch(logout())} className="rounded-lg p-2 text-on-surface-variant transition hover:bg-surface-container hover:text-on-surface"><Icon name="logout" className="size-4" /></button></div></div>
    </aside>
    <div className="lg:pl-[248px]"><header className="sticky top-0 z-20 flex h-14 items-center justify-between border-b border-outline-variant bg-background/90 px-5 backdrop-blur-xl sm:px-8"><div className="flex items-center gap-3"><button aria-label="Open navigation" onClick={() => setMobileOpen(true)} className="rounded-lg p-2 hover:bg-surface-container lg:hidden"><Icon name="menu" className="size-5" /></button><div className="hidden items-center gap-2 text-xs text-on-surface-variant sm:flex"><span>Workspace</span><Icon name="chevron" className="size-3" /><span className="font-medium text-on-surface">{active}</span></div><span className="text-sm font-semibold sm:hidden">{active}</span></div><div className="flex items-center gap-2"><button aria-label="Search workspace" className="rounded-xl border border-outline-variant p-2.5 text-on-surface-variant transition hover:bg-surface-container"><Icon name="search" className="size-4" /></button><button aria-label="Notifications" className="relative rounded-xl border border-outline-variant p-2.5 text-on-surface-variant transition hover:bg-surface-container"><Icon name="bell" className="size-4" /><span className="absolute right-2 top-2 size-1.5 rounded-full bg-primary" /></button><div className="ml-1 grid size-8 place-items-center rounded-full bg-primary/15 text-xs font-bold text-primary">{initials}</div></div></header>
      <main className="mx-auto max-w-[1360px] p-5 sm:p-8"><div className="mb-7 flex flex-wrap items-end justify-between gap-3"><div><p className="text-xs font-medium text-on-surface-variant">Good to see you, {user?.first_name || "there"}</p><h1 className="mt-1 text-2xl font-semibold tracking-tight">{active}</h1></div><span className="inline-flex items-center gap-2 rounded-full border border-success/25 bg-success-container/40 px-3 py-1.5 text-xs font-medium text-on-success-container"><span className="size-1.5 rounded-full bg-success" /> Connected</span></div>{active === "Overview" ? <DashboardPage /> : <ResourcePage section={active as "People" | "Projects" | "Knowledge" | "Departments"} />}</main></div>
  </div>;
}

export default function App() {
  const dispatch = useAppDispatch();
  const { initialized, status } = useAppSelector((state) => state.auth);
  useEffect(() => { void dispatch(bootstrapAuth()); }, [dispatch]);
  if (!initialized || status === "loading") return <div className="grid min-h-screen place-items-center bg-background"><div className="flex items-center gap-3 text-sm text-on-surface-variant"><span className="size-2 animate-pulse rounded-full bg-primary" /> Preparing your workspace…</div></div>;
  return status === "authenticated" ? <WorkspaceShell /> : <AuthScreen />;
}
