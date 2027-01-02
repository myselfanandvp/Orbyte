import { useState, type FormEvent } from "react";
import { useAppDispatch, useAppSelector } from "@/app/hooks";
import { clearAuthError, login, register } from "../store/authSlice";
import { Icon } from "@/shared/components/Icon";

export function AuthScreen() {
  const dispatch = useAppDispatch();
  const { status, error } = useAppSelector((state) => state.auth);
  const [mode, setMode] = useState<"login" | "register">("login");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [organization, setOrganization] = useState("");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const busy = status === "loading";

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    dispatch(clearAuthError());
    if (mode === "login") void dispatch(login({ email, password }));
    else void dispatch(register({ email, password, organization_name: organization, first_name: firstName, last_name: lastName }));
  }

  return <main className="relative grid min-h-screen overflow-hidden bg-background text-on-background lg:grid-cols-[1.05fr_0.95fr]">
    <div className="pointer-events-none absolute -left-40 -top-40 size-[32rem] rounded-full bg-primary/15 blur-[100px]" />
    <section className="relative hidden flex-col justify-between overflow-hidden border-r border-outline-variant bg-surface-container-low p-12 lg:flex">
      <div className="flex items-center gap-3"><span className="grid size-10 place-items-center rounded-xl bg-primary text-on-primary"><Icon name="grid" className="size-5" /></span><span className="text-xl font-semibold tracking-tight">orbyte</span></div>
      <div className="relative max-w-xl"><span className="inline-flex items-center gap-2 rounded-full border border-primary/25 bg-primary/10 px-3 py-1 text-xs font-semibold text-primary"><Icon name="spark" className="size-3.5" /> Organizational intelligence</span><h1 className="mt-7 text-5xl font-semibold leading-[1.08] tracking-tight">The intelligence layer for <span className="text-primary">work that matters.</span></h1><p className="mt-5 max-w-md text-base leading-7 text-on-surface-variant">Bring people, projects and knowledge into one connected workspace. See the bigger picture and move forward together.</p><div className="mt-10 grid grid-cols-3 gap-3">{["People","Projects","Knowledge"].map((item) => <div key={item} className="rounded-2xl border border-outline-variant bg-surface/70 p-4"><div className="mb-3 size-2 rounded-full bg-primary shadow-[0_0_16px_var(--orbyte-primary)]" /><p className="text-sm font-medium">{item}</p><p className="mt-1 text-xs text-on-surface-variant">Connected</p></div>)}</div></div>
      <p className="text-xs text-on-surface-variant">A more connected way to work. © {new Date().getFullYear()} Orbyte.</p>
    </section>
    <section className="relative flex items-center justify-center px-5 py-12 sm:px-10">
      <div className="w-full max-w-md">
        <div className="mb-10 flex items-center gap-3 lg:hidden"><span className="grid size-10 place-items-center rounded-xl bg-primary text-on-primary"><Icon name="grid" className="size-5" /></span><span className="text-xl font-semibold">orbyte</span></div>
        <p className="text-xs font-semibold uppercase tracking-[0.18em] text-primary">{mode === "login" ? "Welcome back" : "Get started"}</p>
        <h2 className="mt-2 text-3xl font-semibold tracking-tight">{mode === "login" ? "Sign in to Orbyte" : "Create your workspace"}</h2>
        <p className="mt-2 text-sm text-on-surface-variant">{mode === "login" ? "Pick up where your team left off." : "Set up your organization and invite your team later."}</p>
        <form onSubmit={submit} className="mt-8 space-y-4">
          {mode === "register" && <><div className="grid grid-cols-2 gap-3"><label className="space-y-2 text-sm font-medium">First name<input required autoComplete="given-name" value={firstName} onChange={(event) => setFirstName(event.target.value)} className="w-full rounded-xl border border-outline-variant bg-surface px-3.5 py-3 text-sm outline-none transition focus:border-primary focus:ring-2 focus:ring-primary/15" /></label><label className="space-y-2 text-sm font-medium">Last name<input required autoComplete="family-name" value={lastName} onChange={(event) => setLastName(event.target.value)} className="w-full rounded-xl border border-outline-variant bg-surface px-3.5 py-3 text-sm outline-none transition focus:border-primary focus:ring-2 focus:ring-primary/15" /></label></div><label className="block space-y-2 text-sm font-medium">Organization name<input required value={organization} onChange={(event) => setOrganization(event.target.value)} className="w-full rounded-xl border border-outline-variant bg-surface px-3.5 py-3 text-sm outline-none focus:border-primary focus:ring-2 focus:ring-primary/15" /></label></>}
          <label className="block space-y-2 text-sm font-medium">Work email<input required type="email" autoComplete="email" value={email} onChange={(event) => setEmail(event.target.value)} className="w-full rounded-xl border border-outline-variant bg-surface px-3.5 py-3 text-sm outline-none focus:border-primary focus:ring-2 focus:ring-primary/15" placeholder="you@company.com" /></label>
          <label className="block space-y-2 text-sm font-medium">Password<input required type="password" minLength={mode === "register" ? 12 : 1} autoComplete={mode === "login" ? "current-password" : "new-password"} value={password} onChange={(event) => setPassword(event.target.value)} className="w-full rounded-xl border border-outline-variant bg-surface px-3.5 py-3 text-sm outline-none focus:border-primary focus:ring-2 focus:ring-primary/15" placeholder={mode === "register" ? "At least 12 characters" : "Enter your password"} /></label>
          {error && <p role="alert" className="rounded-xl border border-error/30 bg-error-container/40 px-3.5 py-3 text-sm text-on-surface">{error}</p>}
          <button disabled={busy} className="flex w-full items-center justify-center gap-2 rounded-xl bg-primary px-4 py-3 text-sm font-semibold text-on-primary transition hover:-translate-y-0.5 hover:shadow-lg hover:shadow-primary/15 disabled:cursor-not-allowed disabled:opacity-60">{busy ? "Please wait…" : mode === "login" ? "Sign in" : "Create account"} <Icon name="arrow" className="size-4" /></button>
        </form>
        <p className="mt-6 text-center text-sm text-on-surface-variant">{mode === "login" ? "New to Orbyte?" : "Already have an account?"} <button type="button" onClick={() => { setMode(mode === "login" ? "register" : "login"); dispatch(clearAuthError()); }} className="font-semibold text-primary hover:underline">{mode === "login" ? "Create an account" : "Sign in"}</button></p>
        <p className="mt-10 flex items-center justify-center gap-2 text-xs text-on-surface-variant"><Icon name="shield" className="size-3.5 text-primary" /> Secure, organization-aware access</p>
      </div>
    </section>
  </main>;
}
