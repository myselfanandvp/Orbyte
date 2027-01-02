import { useEffect, useMemo, useState } from "react";
import { useAppDispatch, useAppSelector } from "@/app/hooks";
import { AuthScreen, bootstrapAuth, logout } from "@/features/auth";
import { DashboardPage } from "@/pages/DashboardPage";
import { WorkspacePage, workspaceScreens } from "@/features/workspace/WorkspacePages";
import { Icon } from "@/shared/components/Icon";

const groupOrder = ["Workspace", "Projects", "Employee", "Organization Admin", "Super Admin", "Identity", "System", "Platform"];
const groupIcons: Record<string, "grid" | "folder" | "users" | "building" | "shield" | "book"> = {
  Workspace: "grid", Projects: "folder", Employee: "users", "Organization Admin": "building", "Super Admin": "shield", Identity: "users", System: "book", Platform: "grid",
};

function WorkspaceShell() {
  const dispatch = useAppDispatch();
  const user = useAppSelector((state) => state.auth.user);
  const [active, setActive] = useState("overview");
  const [mobileOpen, setMobileOpen] = useState(false);
  const [sidebarSearch, setSidebarSearch] = useState("");
  const [dark, setDark] = useState(true);
  const initials = `${user?.first_name?.[0] ?? ""}${user?.last_name?.[0] ?? ""}`.toUpperCase() || "U";
  const groups = useMemo(() => groupOrder.map((group) => ({ group, items: workspaceScreens.filter((screen) => screen.group === group && screen.title.toLowerCase().includes(sidebarSearch.toLowerCase())) })).filter((item) => item.items.length), [sidebarSearch]);
  const activeTitle = active === "overview" ? "Overview" : workspaceScreens.find((screen) => screen.id === active)?.title ?? "Workspace";

  useEffect(() => { document.documentElement.classList.toggle("dark", dark); }, [dark]);

  return <div className="min-h-screen bg-background text-on-background">
    {mobileOpen && <button aria-label="Close navigation" onClick={() => setMobileOpen(false)} className="fixed inset-0 z-30 bg-inverse-surface/50 lg:hidden" />}
    <aside className={`fixed inset-y-0 left-0 z-40 flex w-[276px] flex-col border-r border-outline-variant bg-surface-container-low transition-transform duration-200 lg:translate-x-0 ${mobileOpen ? "translate-x-0" : "-translate-x-full"}`}>
      <div className="flex h-16 shrink-0 items-center gap-3 border-b border-outline-variant px-5"><span className="grid size-9 place-items-center rounded-xl bg-primary text-on-primary"><Icon name="grid" className="size-[18px]" /></span><span className="text-lg font-semibold tracking-tight">orbyte</span><span className="ml-auto rounded-md border border-outline-variant px-2 py-1 text-[10px] font-semibold uppercase tracking-wider text-on-surface-variant">Beta</span></div>
      <div className="px-4 pt-4"><div className="flex items-center gap-3 rounded-xl border border-outline-variant bg-surface p-3"><span className="grid size-9 place-items-center rounded-lg bg-primary/10 text-primary"><Icon name="building" className="size-4" /></span><div className="min-w-0"><p className="truncate text-sm font-semibold">Your organization</p><p className="text-xs text-on-surface-variant">Organization space</p></div><Icon name="chevron" className="ml-auto size-4 text-on-surface-variant" /></div></div>
      <div className="px-4 pt-4"><label className="relative block"><Icon name="search" className="absolute left-3 top-1/2 size-4 -translate-y-1/2 text-on-surface-variant"/><input value={sidebarSearch} onChange={e=>setSidebarSearch(e.target.value)} placeholder="Find a page…" className="w-full rounded-xl border border-outline-variant bg-surface py-2.5 pl-9 pr-3 text-xs outline-none focus:border-primary"/></label></div>
      <nav aria-label="Workspace navigation" className="mt-4 flex-1 space-y-5 overflow-y-auto px-3 pb-4">
        <div><p className="px-3 pb-2 text-[10px] font-semibold uppercase tracking-[.18em] text-on-surface-variant">Workspace</p><button aria-current={active==="overview"?"page":undefined} onClick={()=>{setActive("overview");setMobileOpen(false);}} className={`flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-left text-sm transition-colors ${active==="overview"?"bg-primary/10 font-semibold text-primary":"text-on-surface-variant hover:bg-surface-container hover:text-on-surface"}`}><Icon name="grid" className="size-[17px]"/>Overview</button></div>
        {groups.map(({group,items})=><div key={group}><p className="flex items-center gap-2 px-3 pb-2 text-[10px] font-semibold uppercase tracking-[.16em] text-on-surface-variant"><Icon name={groupIcons[group]} className="size-3.5"/>{group}</p><div className="space-y-0.5">{items.map((item)=><button key={item.id} aria-current={active===item.id?"page":undefined} title={item.title} onClick={()=>{setActive(item.id);setMobileOpen(false);}} className={`flex w-full items-center gap-2.5 rounded-lg px-3 py-2 text-left text-[11px] leading-4 transition-colors ${active===item.id?"bg-primary/10 font-semibold text-primary":"text-on-surface-variant hover:bg-surface-container hover:text-on-surface"}`}><span className={`size-1.5 shrink-0 rounded-full ${active===item.id?"bg-primary":"bg-outline"}`}/><span className="min-w-0 flex-1 truncate">{item.title}</span>{active===item.id&&<span className="size-1.5 rounded-full bg-primary"/>}</button>)}</div></div>)}
        {groups.length===0&&<p className="px-3 py-5 text-xs text-on-surface-variant">No pages match your search.</p>}
      </nav>
      <div className="shrink-0 border-t border-outline-variant p-3"><div className="flex items-center gap-3 rounded-xl p-2"><span className="grid size-9 place-items-center rounded-full bg-primary/15 text-xs font-bold text-primary">{initials}</span><div className="min-w-0 flex-1"><p className="truncate text-sm font-semibold">{user?.first_name} {user?.last_name}</p><p className="truncate text-xs text-on-surface-variant">{user?.role?.replaceAll("_"," ").toLowerCase()}</p></div><button title="Sign out" aria-label="Sign out" onClick={()=>void dispatch(logout())} className="rounded-lg p-2 text-on-surface-variant transition hover:bg-surface-container hover:text-on-surface"><Icon name="logout" className="size-4"/></button></div></div>
    </aside>
    <div className="lg:pl-[276px]"><header className="sticky top-0 z-20 flex h-14 items-center justify-between border-b border-outline-variant bg-background/90 px-4 backdrop-blur-xl sm:px-8"><div className="flex min-w-0 items-center gap-3"><button aria-label="Open navigation" onClick={()=>setMobileOpen(true)} className="rounded-lg p-2 hover:bg-surface-container lg:hidden"><Icon name="menu" className="size-5"/></button><div className="hidden items-center gap-2 text-xs text-on-surface-variant sm:flex"><span>Orbyte</span><Icon name="chevron" className="size-3"/><span className="truncate font-medium text-on-surface">{activeTitle}</span></div><span className="truncate text-sm font-semibold sm:hidden">{activeTitle}</span></div><div className="flex shrink-0 items-center gap-2"><span className="hidden text-[10px] text-on-surface-variant md:inline">Workspace preview</span><button aria-label={dark?"Switch to light theme":"Switch to dark theme"} title="Toggle theme" onClick={()=>setDark(v=>!v)} className="rounded-xl border border-outline-variant p-2.5 text-on-surface-variant transition hover:bg-surface-container"><Icon name="activity" className="size-4"/></button><button aria-label="Notifications" className="relative rounded-xl border border-outline-variant p-2.5 text-on-surface-variant transition hover:bg-surface-container"><Icon name="bell" className="size-4"/></button><div className="ml-1 grid size-8 place-items-center rounded-full bg-primary/15 text-xs font-bold text-primary">{initials}</div></div></header>
      <main className="mx-auto max-w-[1440px] p-5 sm:p-8"><div className="mb-7 flex flex-wrap items-end justify-between gap-3"><div><p className="text-xs font-medium text-on-surface-variant">Good to see you, {user?.first_name||"there"}</p><h1 className="mt-1 text-2xl font-semibold tracking-tight">{activeTitle}</h1></div><span className="inline-flex items-center gap-2 rounded-full border border-success/25 bg-success-container/40 px-3 py-1.5 text-xs font-medium text-on-success-container"><span className="size-1.5 rounded-full bg-success"/>Connected</span></div>{active==="overview"?<DashboardPage/>:<WorkspacePage screenId={active}/>}</main>
    </div>
  </div>;
}

export default function App() {
  const dispatch = useAppDispatch();
  const { initialized, status } = useAppSelector((state) => state.auth);
  useEffect(() => { void dispatch(bootstrapAuth()); }, [dispatch]);
  if (!initialized || status === "loading") return <div className="grid min-h-screen place-items-center bg-background"><div className="flex items-center gap-3 text-sm text-on-surface-variant"><span className="size-2 animate-pulse rounded-full bg-primary"/>Preparing your workspace…</div></div>;
  return status === "authenticated" ? <WorkspaceShell/> : <AuthScreen/>;
}
