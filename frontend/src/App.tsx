import { useEffect, useMemo, useState } from "react";
import { AccountingEntry, RiskSnapshot, RunSummary, UnavailableStatus, apiClient } from "./api/client";

type NavSection =
  | "Overview"
  | "Strategies"
  | "Trades"
  | "Portfolio"
  | "Risk Management"
  | "Backtesting"
  | "System Health";

const NAV_ITEMS: NavSection[] = [
  "Overview",
  "Strategies",
  "Trades",
  "Portfolio",
  "Risk Management",
  "Backtesting",
  "System Health",
];

function formatNowIst(): string {
  const parts = new Intl.DateTimeFormat("en-GB", {
    timeZone: "Asia/Kolkata",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
    hour12: false,
  }).formatToParts(new Date());
  const get = (t: string) => parts.find((p) => p.type === t)?.value ?? "00";
  return `${get("year")}-${get("month")}-${get("day")} ${get("hour")}:${get("minute")}:${get("second")} IST`;
}

function formatNsTimestamp(ns: number | undefined): string {
  if (!ns || !Number.isFinite(ns)) return "N/A";
  const ms = Math.floor(ns / 1_000_000);
  const d = new Date(ms);
  return Number.isNaN(d.getTime()) ? "N/A" : d.toISOString().replace("T", " ").slice(0, 19) + " UTC";
}

function parseNum(val: string | undefined | null): number | null {
  if (val === undefined || val === null || val === "") return null;
  const n = Number(val);
  return Number.isFinite(n) ? n : null;
}

export function App() {
  const [section, setSection] = useState<NavSection>("Overview");
  const [runId, setRunId] = useState("SYNTHETIC_DEMO_RUN_001");
  const [health, setHealth] = useState<string>("CHECKING...");
  const [summary, setSummary] = useState<RunSummary | null>(null);
  const [snapshots, setSnapshots] = useState<RiskSnapshot[]>([]);
  const [entries, setEntries] = useState<AccountingEntry[]>([]);
  const [validation, setValidation] = useState<UnavailableStatus | null>(null);
  const [positions, setPositions] = useState<UnavailableStatus | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [tradeFilter, setTradeFilter] = useState<string>("");
  const [refreshNonce, setRefreshNonce] = useState<number>(0);
  const [nowIst, setNowIst] = useState<string>(() => formatNowIst());

  useEffect(() => {
    const timer = window.setInterval(() => {
      setNowIst(formatNowIst());
    }, 1000);
    return () => window.clearInterval(timer);
  }, []);

  useEffect(() => {
    let active = true;
    setLoading(true);
    setError(null);
    Promise.all([
      apiClient.getHealth(),
      apiClient.getSummary(runId),
      apiClient.getSnapshots(runId),
      apiClient.getEntries(runId),
      apiClient.getValidation(runId),
      apiClient.getPositions(runId),
    ])
      .then(([h, sum, snaps, ents, val, pos]) => {
        if (!active) return;
        setHealth(`${h.status.toUpperCase()} (${h.mode})`);
        setSummary(sum);
        setSnapshots(snaps);
        setEntries(ents);
        setValidation(val);
        setPositions(pos);
      })
      .catch((err: unknown) => {
        if (!active) return;
        setError(err instanceof Error ? err.message : "API unavailable");
        setSummary(null);
        setSnapshots([]);
        setEntries([]);
        setValidation(null);
        setPositions(null);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [runId, refreshNonce]);

  const latestSnap = snapshots.length > 0 ? snapshots[snapshots.length - 1] : null;
  const isSynthetic = /synth|demo/i.test(runId);

  const metrics = useMemo(() => {
    const eq = parseNum(latestSnap?.economic_equity_usd);
    const advEq = parseNum(latestSnap?.adverse_equity_usd);
    const hwm = parseNum(latestSnap?.hwm_usd);
    const dailyPnl = parseNum(latestSnap?.daily_pnl_usd);
    const weeklyPnl = parseNum(latestSnap?.weekly_pnl_usd);

    const drawdownPct =
      hwm !== null && advEq !== null && hwm > 0 ? Math.max(0, ((hwm - advEq) / hwm) * 100) : null;

    const netPnl =
      entries.length > 0
        ? entries.reduce((acc, e) => acc + (parseNum(e.amount_usd) ?? 0), 0)
        : null;

    const uniqueTrades = new Set(entries.map((e) => e.trade_id).filter(Boolean)).size;

    return { eq, advEq, hwm, dailyPnl, weeklyPnl, drawdownPct, netPnl, uniqueTrades };
  }, [latestSnap, entries]);

  const filteredEntries = useMemo(() => {
    const q = tradeFilter.trim().toLowerCase();
    if (!q) return entries;
    return entries.filter(
      (e) =>
        e.entry_id.toLowerCase().includes(q) ||
        e.trade_id.toLowerCase().includes(q) ||
        e.entry_type.toLowerCase().includes(q)
    );
  }, [entries, tradeFilter]);

  const styles = `
    :root {
      --bg-ambient: #08080A;
      --bg-forest: #0C090B;
      --bg-app: #0E0B0D;
      --bg-sidebar: #0A0809;
      --bg-card: #151114;
      --bg-elevated: #1D161A;
      --border: rgba(239, 68, 68, 0.18);
      --lime: #EF4444;
      --emerald: #DC2626;
      --mint: #F87171;
      --pale-lime: #FCA5A5;
      --text-primary: #FAF5F5;
      --text-secondary: #B5A3A6;
      --text-muted: #7D6B6E;
      --negative: #FB7185;
      --warning: #F59E0B;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      background:
        radial-gradient(circle at 15% 10%, rgba(220, 38, 38, 0.14), transparent 45%),
        radial-gradient(circle at 85% 85%, rgba(239, 68, 68, 0.08), transparent 45%),
        var(--bg-ambient);
      color: var(--text-primary);
      font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      font-size: 14px;
      line-height: 1.5;
    }
    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { transition: none !important; animation: none !important; }
    }
    .shell {
      display: grid;
      grid-template-columns: 220px 1fr 310px;
      height: 100vh;
      overflow: hidden;
      background: rgba(10, 8, 9, 0.96);
      border: 1px solid var(--border);
    }
    .sidebar {
      background: linear-gradient(180deg, #0D090B 0%, #090708 100%);
      border-right: 1px solid var(--border);
      padding: 20px 12px;
      display: flex;
      flex-direction: column;
      gap: 6px;
      box-shadow: inset -1px 0 0 rgba(239, 68, 68, 0.08);
    }
    .brand {
      font-size: 15px;
      font-weight: 700;
      letter-spacing: 0.06em;
      color: var(--pale-lime);
      padding: 10px 12px 14px;
      border-bottom: 1px solid var(--border);
      margin-bottom: 10px;
      display: flex;
      align-items: center;
      gap: 9px;
      background: radial-gradient(circle at left center, rgba(239, 68, 68, 0.14), transparent 70%);
      border-radius: 10px;
    }
    .brand-dot {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: var(--lime);
      box-shadow: 0 0 10px rgba(239, 68, 68, 0.75);
    }
    .nav-btn {
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-secondary);
      text-align: left;
      padding: 9px 12px;
      min-height: 38px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 13px;
      font-weight: 500;
      display: flex;
      align-items: center;
      justify-content: space-between;
      transition: background 0.15s, color 0.15s, border-color 0.15s;
    }
    .nav-btn:hover { background: var(--bg-elevated); color: var(--text-primary); }
    .nav-btn:focus-visible, .input:focus-visible, .btn-retry:focus-visible {
      outline: 2px solid var(--lime);
      outline-offset: 2px;
    }
    .nav-btn.active {
      background: linear-gradient(90deg, rgba(239, 68, 68, 0.22), rgba(220, 38, 38, 0.08));
      color: var(--pale-lime);
      border-color: rgba(239, 68, 68, 0.45);
    }
    .nav-pill { font-size: 10px; color: var(--text-muted); border: 1px solid var(--border); padding: 1px 5px; border-radius: 4px; }
    .main-wrap { display: flex; flex-direction: column; min-width: 0; height: 100vh; overflow-y: auto; scrollbar-width: none; -ms-overflow-style: none; }
    .main-wrap::-webkit-scrollbar { display: none; }
    .topbar {
      background:
        radial-gradient(circle at 50% 0%, rgba(239, 68, 68, 0.16), transparent 65%),
        linear-gradient(180deg, rgba(22, 16, 19, 0.96), rgba(12, 9, 11, 0.94));
      backdrop-filter: blur(12px);
      border-bottom: 2px solid rgba(239, 68, 68, 0.45);
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.48);
      padding: 15px 22px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      position: sticky;
      top: 0;
      z-index: 10;
      font-weight: 600;
    }
    .topbar-group { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
    .badge {
      font-size: 11px;
      font-weight: 600;
      padding: 3px 8px;
      border-radius: 5px;
      letter-spacing: 0.03em;
    }
    .badge-lime { background: rgba(239, 68, 68, 0.16); color: var(--pale-lime); border: 1px solid rgba(239, 68, 68, 0.38); }
    .badge-amber { background: rgba(242, 190, 98, 0.14); color: var(--warning); border: 1px solid rgba(242, 190, 98, 0.35); }
    .badge-emerald { background: rgba(239, 68, 68, 0.14); color: var(--mint); border: 1px solid rgba(239, 68, 68, 0.35); }
    .badge-red { background: rgba(241, 111, 121, 0.14); color: var(--negative); border: 1px solid rgba(241, 111, 121, 0.35); }
    .input {
      background: var(--bg-app);
      border: 1px solid var(--border);
      color: var(--text-primary);
      padding: 6px 10px;
      min-height: 36px;
      border-radius: 6px;
      font-size: 13px;
    }
    .input-run-id { min-width: 220px; width: 235px; max-width: 100%; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
    .btn-retry {
      background: var(--bg-elevated);
      border: 1px solid var(--border);
      color: var(--text-primary);
      padding: 6px 12px;
      min-height: 36px;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }
    .btn-retry:hover { border-color: var(--lime); color: var(--lime); }
    .content { padding: 20px; display: flex; flex-direction: column; gap: 18px; }
    .page-header { display: flex; flex-direction: column; gap: 3px; }
    .page-title { margin: 0; font-size: 20px; font-weight: 700; color: var(--text-primary); }
    .page-desc { margin: 0; font-size: 13px; color: var(--text-secondary); }
    .kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 14px; }
    .card {
      background:
        radial-gradient(circle at top right, rgba(239, 68, 68, 0.10), transparent 60%),
        linear-gradient(180deg, rgba(26, 20, 24, 0.96), rgba(16, 12, 15, 0.98));
      backdrop-filter: blur(12px);
      border: 1px solid var(--border);
      border-top: 2px solid rgba(239, 68, 68, 0.45);
      border-radius: 14px;
      padding: 16px 18px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05), 0 8px 24px rgba(0, 0, 0, 0.42);
      transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    }
    .card:hover, .rail-card:hover {
      transform: translateY(-4px);
      border-color: rgba(239, 68, 68, 0.65);
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.08), 0 14px 32px rgba(0, 0, 0, 0.58), 0 0 22px rgba(239, 68, 68, 0.18);
    }
    .kpi-label { font-size: 11px; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em; }
    .kpi-value { font-size: 22px; font-weight: 700; margin-top: 6px; color: var(--text-primary); font-variant-numeric: tabular-nums; letter-spacing: -0.01em; }
    .kpi-sub { font-size: 12px; color: var(--text-secondary); margin-top: 4px; }
    .two-col { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 14px; }
    .section-title { font-size: 14px; font-weight: 600; margin: 0 0 10px; color: var(--text-primary); }
    .right-rail {
      background: var(--bg-sidebar);
      border-left: 1px solid var(--border);
      padding: 18px 14px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    .rail-card {
      background:
        radial-gradient(circle at top right, rgba(239, 68, 68, 0.10), transparent 65%),
        linear-gradient(180deg, rgba(29, 22, 26, 0.94), rgba(18, 13, 16, 0.98));
      backdrop-filter: blur(10px);
      border: 1px solid var(--border);
      border-top: 2px solid rgba(239, 68, 68, 0.42);
      border-radius: 14px;
      padding: 14px 16px;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05), 0 6px 20px rgba(0, 0, 0, 0.38);
      transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    }
    .rail-title { font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--mint); margin: 0 0 8px; }
    .table-wrap { width: 100%; overflow-x: auto; }
    table { width: 100%; border-collapse: collapse; font-size: 13px; }
    th, td { text-align: left; padding: 9px 10px; border-bottom: 1px solid var(--border); font-variant-numeric: tabular-nums; }
    th { color: var(--text-muted); font-weight: 600; font-size: 11px; text-transform: uppercase; }
    .muted { color: var(--text-secondary); }
    .progress-track { height: 8px; background: var(--bg-app); border-radius: 4px; overflow: hidden; margin-top: 6px; }
    .progress-fill { height: 100%; background: linear-gradient(90deg, var(--emerald), var(--lime)); }
    @media (max-width: 1180px) {
      .shell { grid-template-columns: 200px 1fr; height: auto; overflow: visible; }
      .main-wrap { height: auto; overflow-y: visible; }
      .right-rail { grid-column: 1 / -1; border-left: none; border-top: 1px solid var(--border); display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }
    }
    @media (max-width: 780px) {
      .shell { grid-template-columns: 1fr; }
      .sidebar { flex-direction: row; overflow-x: auto; border-right: none; border-bottom: 1px solid var(--border); padding: 10px; }
      .brand { border-bottom: none; margin-bottom: 0; padding: 0 8px; }
    }
  `;

  return (
    <div className="shell">
      <style>{styles}</style>
      <aside className="sidebar" aria-label="Primary Navigation">
        <div className="brand">
          <span className="brand-dot" aria-hidden="true" />
          <span>GOLDQUANT v2</span>
        </div>
        {NAV_ITEMS.map((item) => {
          const isUnavailable = item === "Strategies" || item === "Portfolio" || item === "Backtesting";
          return (
            <button
              key={item}
              type="button"
              className={`nav-btn ${section === item ? "active" : ""}`}
              onClick={() => setSection(item)}
            >
              <span>{item}</span>
              {isUnavailable && <span className="nav-pill">N/A</span>}
            </button>
          );
        })}
      </aside>

      <div className="main-wrap">
        <header className="topbar">
          <div className="topbar-group">
            <span className="muted">RUN ID:</span>
            <input
              className="input input-run-id"
              value={runId}
              onChange={(e) => setRunId(e.target.value)}
              aria-label="Run ID"
            />
            <button
              type="button"
              className="btn-retry"
              onClick={() => setRefreshNonce((n) => n + 1)}
              aria-label="Refresh run data"
            >
              Refresh
            </button>
            {isSynthetic && <span className="badge badge-amber">SYNTHETIC DEMO</span>}
            <span className="badge badge-lime">READ-ONLY</span>
          </div>
          <div className="topbar-group">
            <span className="muted" style={{ fontVariantNumeric: "tabular-nums" }}>Live: {nowIst}</span>
            <span className={`badge ${error ? "badge-red" : "badge-emerald"}`}>
              {error ? `ERROR: ${error}` : `API: ${health}`}
            </span>
          </div>
        </header>

        <main className="content">
          <div className="page-header">
            <h1 className="page-title">{section}</h1>
            <p className="page-desc">
              Emerald AI Command Centre — Read-only SQLite journal view for run <code>{runId || "N/A"}</code>.
            </p>
          </div>

          {error && (
            <div className="card" role="alert" style={{ borderColor: "rgba(241, 111, 121, 0.45)", display: "flex", justifyContent: "space-between", alignItems: "center", gap: 12, flexWrap: "wrap" }}>
              <span>
                <strong>API Connection Error ({error}):</strong> Read-only FastAPI backend is not reachable at{" "}
                <code>127.0.0.1:8000</code>.
              </span>
              <button type="button" className="btn-retry" onClick={() => setRefreshNonce((n) => n + 1)}>
                Retry
              </button>
            </div>
          )}

          {loading && <div className="card muted">Loading read-only journal data...</div>}

          {section === "Overview" && (
            <>
              <div className="card" style={{ display: "flex", flexWrap: "wrap", justifyContent: "space-between", alignItems: "center", gap: 12, borderTop: "2px solid var(--lime)", background: "linear-gradient(90deg, rgba(239, 68, 68, 0.10), rgba(21, 17, 20, 0.95))" }}>
                <div style={{ display: "flex", gap: 18, flexWrap: "wrap", fontSize: 12 }}>
                  <span><span className="muted">INSTRUMENT:</span> <strong>XAUUSDm</strong></span>
                  <span><span className="muted">ACCOUNT STATE:</span> <strong>{latestSnap?.account_state ?? "N/A"}</strong></span>
                  <span><span className="muted">RUIN FLOOR:</span> <strong>$8,000.00</strong></span>
                  <span><span className="muted">DAILY / WEEKLY LIMIT:</span> <strong>-$200 / -$400</strong></span>
                </div>
                <span className="badge badge-lime">{validation ? validation.status : "AI MODEL: UNAVAILABLE"}</span>
              </div>
              <div className="kpi-grid">
                <div className="card">
                  <div className="kpi-label">Account Equity</div>
                  <div className="kpi-value">{metrics.eq !== null ? `$${metrics.eq.toFixed(2)}` : "N/A"}</div>
                  <div className="kpi-sub">Adverse: {metrics.advEq !== null ? `$${metrics.advEq.toFixed(2)}` : "N/A"}</div>
                </div>
                <div className="card">
                  <div className="kpi-label">Net P&amp;L (Entries)</div>
                  <div className="kpi-value">
                    {metrics.netPnl !== null ? `${metrics.netPnl >= 0 ? "+" : "-"}$${Math.abs(metrics.netPnl).toFixed(2)}` : "N/A"}
                  </div>
                  <div className="kpi-sub">Entries: {summary?.entries_count ?? "N/A"}</div>
                </div>
                <div className="card">
                  <div className="kpi-label">Drawdown</div>
                  <div className="kpi-value">{metrics.drawdownPct !== null ? `${metrics.drawdownPct.toFixed(2)}%` : "N/A"}</div>
                  <div className="kpi-sub">HWM: {metrics.hwm !== null ? `$${metrics.hwm.toFixed(2)}` : "N/A"}</div>
                </div>
                <div className="card">
                  <div className="kpi-label">Win Rate</div>
                  <div className="kpi-value">N/A</div>
                  <div className="kpi-sub">Not computed by read-only API</div>
                </div>
                <div className="card">
                  <div className="kpi-label">Number of Trades</div>
                  <div className="kpi-value">{entries.length > 0 ? metrics.uniqueTrades : "N/A"}</div>
                  <div className="kpi-sub">Last Seq: {summary?.last_sequence ?? "N/A"}</div>
                </div>
                <div className="card">
                  <div className="kpi-label">Trade Confidence</div>
                  <div className="kpi-value">{summary?.confidence_pct ?? "UNAVAILABLE"}</div>
                  <div className="kpi-sub">Phase 8 / Statistical Gate</div>
                </div>
              </div>

              <div className="two-col">
                <section className="card">
                  <h2 className="section-title">Equity Snapshot Comparison</h2>
                  {snapshots.length === 0 ? (
                    <div className="muted">No risk snapshots persisted for this run.</div>
                  ) : snapshots.length === 1 && latestSnap ? (
                    <div>
                      <svg viewBox="0 0 420 135" width="100%" height="135" role="img" aria-labelledby="eq-snap-title eq-snap-desc" style={{ filter: "drop-shadow(0 0 8px rgba(34, 201, 133, 0.22))" }}>
                        <title id="eq-snap-title">Equity Snapshot Comparison</title>
                        <desc id="eq-snap-desc">Single persisted snapshot comparing Economic Equity, Adverse Equity, and High-Water Mark.</desc>
                        {[
                          { label: "Economic Equity", val: metrics.eq, color: "#EF4444", y: 18 },
                          { label: "Adverse Equity", val: metrics.advEq, color: "#F87171", y: 58 },
                          { label: "High-Water Mark", val: metrics.hwm, color: "#DC2626", y: 98 },
                        ].map((row) => {
                          const maxVal = Math.max(metrics.eq ?? 0, metrics.advEq ?? 0, metrics.hwm ?? 0, 1);
                          const barW = row.val !== null ? Math.max(8, (row.val / maxVal) * 210) : 0;
                          return (
                            <g key={row.label}>
                              <text x="4" y={row.y + 14} fill="#A4B0A6" fontSize="12">{row.label}</text>
                              <rect x="130" y={row.y} width={barW} height="18" rx="4" fill={row.color} />
                              <text x={138 + barW} y={row.y + 13} fill="#F3F7F2" fontSize="12" fontWeight="600">
                                {row.val !== null ? `$${row.val.toFixed(2)}` : "N/A"}
                              </text>
                            </g>
                          );
                        })}
                      </svg>
                      <div className="kpi-sub">Single snapshot observation — historical trend requires at least 2 snapshots.</div>
                    </div>
                  ) : (
                    <svg viewBox="0 0 400 120" width="100%" height="120" role="img" aria-label="Equity Curve">
                      <title>Equity Curve</title>
                      <polyline
                        fill="none"
                        stroke="#EF4444"
                        strokeWidth="2.5"
                        points={snapshots
                          .map((s, i) => {
                            const x = (i / (snapshots.length - 1)) * 380 + 10;
                            const y = 100 - Math.min(90, Math.max(10, ((parseNum(s.economic_equity_usd) ?? 10000) - 8000) / 40));
                            return `${x},${y}`;
                          })
                          .join(" ")}
                      />
                    </svg>
                  )}
                </section>

                <section className="card">
                  <h2 className="section-title">Accounting Movement</h2>
                  {entries.length === 0 ? (
                    <div className="muted">No accounting entries persisted for this run.</div>
                  ) : (
                    <div>
                      <svg viewBox="0 0 420 135" width="100%" height="135" role="img" aria-labelledby="acct-mov-title acct-mov-desc" style={{ filter: "drop-shadow(0 0 8px rgba(184, 243, 74, 0.20))" }}>
                        <title id="acct-mov-title">Accounting Movement Breakdown</title>
                        <desc id="acct-mov-desc">Positive and negative accounting entry contributions and net journal movement in USD.</desc>
                        {entries.slice(0, 4).map((e, idx) => {
                          const amt = parseNum(e.amount_usd) ?? 0;
                          const maxAbs = Math.max(...entries.map((x) => Math.abs(parseNum(x.amount_usd) ?? 0)), Math.abs(metrics.netPnl ?? 0), 1);
                          const barW = Math.max(6, (Math.abs(amt) / maxAbs) * 160);
                          const y = 14 + idx * 28;
                          const sign = amt >= 0 ? "+" : "-";
                          return (
                            <g key={e.entry_id}>
                              <text x="4" y={y + 13} fill="#A4B0A6" fontSize="11">{e.entry_type}</text>
                              <rect x="130" y={y} width={barW} height="16" rx="4" fill={amt >= 0 ? "#F8FAFC" : "#EF4444"} />
                              <text x={138 + barW} y={y + 12} fill="#F3F7F2" fontSize="11" fontWeight="600">
                                {sign}${Math.abs(amt).toFixed(2)}
                              </text>
                            </g>
                          );
                        })}
                      </svg>
                      <div className="kpi-sub">
                        Net Journal Movement:{" "}
                        <strong>
                          {metrics.netPnl !== null ? `${metrics.netPnl >= 0 ? "+" : "-"}$${Math.abs(metrics.netPnl).toFixed(2)}` : "N/A"}
                        </strong>
                      </div>
                    </div>
                  )}
                </section>
              </div>
            </>
          )}

          {section === "Trades" && (
            <section className="card">
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 12, gap: 10, flexWrap: "wrap" }}>
                <h2 className="section-title" style={{ margin: 0 }}>Trade &amp; Accounting Ledger</h2>
                <input className="input" placeholder="Filter by ID or type..." value={tradeFilter} onChange={(e) => setTradeFilter(e.target.value)} aria-label="Filter trades" />
              </div>
              {filteredEntries.length === 0 ? (
                <div className="muted">NO ACCOUNTING ENTRIES PERSISTED</div>
              ) : (
                <div className="table-wrap">
                  <table>
                    <thead>
                      <tr>
                        <th>Seq</th>
                        <th>Entry ID</th>
                        <th>Trade ID</th>
                        <th>Type</th>
                        <th>Amount (USD)</th>
                        <th>Timestamp</th>
                      </tr>
                    </thead>
                    <tbody>
                      {filteredEntries.map((e) => (
                        <tr key={e.entry_id}>
                          <td>{e.sequence_no}</td>
                          <td>{e.entry_id}</td>
                          <td>{e.trade_id}</td>
                          <td>{e.entry_type}</td>
                          <td>${e.amount_usd}</td>
                          <td className="muted">{formatNsTimestamp(e.timestamp_ns)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </section>
          )}

          {section === "Risk Management" && (
            <section className="card">
              <h2 className="section-title">Risk Limits &amp; Utilization</h2>
              {latestSnap ? (
                <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
                  <div>
                    <div>Daily Loss Utilization (Limit: $200.00) — Current: ${latestSnap.daily_pnl_usd}</div>
                    <div className="progress-track">
                      <div className="progress-fill" style={{ width: `${Math.min(100, Math.max(0, (-(metrics.dailyPnl ?? 0) / 200) * 100))}%` }} />
                    </div>
                  </div>
                  <div>
                    <div>Weekly Loss Utilization (Limit: $400.00) — Current: ${latestSnap.weekly_pnl_usd}</div>
                    <div className="progress-track">
                      <div className="progress-fill" style={{ width: `${Math.min(100, Math.max(0, (-(metrics.weeklyPnl ?? 0) / 400) * 100))}%` }} />
                    </div>
                  </div>
                  <div>
                    <div>Max Drawdown (Limit: 15.0%) — Current: {metrics.drawdownPct !== null ? `${metrics.drawdownPct.toFixed(2)}%` : "N/A"}</div>
                    <div className="progress-track">
                      <div className="progress-fill" style={{ width: `${Math.min(100, ((metrics.drawdownPct ?? 0) / 15) * 100)}%` }} />
                    </div>
                  </div>
                </div>
              ) : (
                <div className="muted">NO RISK SNAPSHOTS PERSISTED</div>
              )}
            </section>
          )}

          {section === "System Health" && (
            <section className="card">
              <h2 className="section-title">System Health &amp; Read-Only Endpoints</h2>
              <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
                <div>API Status: {error ? `ERROR (${error})` : health}</div>
                <div>Positions Endpoint: {positions ? `${positions.status} — ${positions.reason}` : "UNAVAILABLE"}</div>
                <div>Validation Endpoint: {validation ? `${validation.status} — ${validation.reason}` : "UNAVAILABLE"}</div>
              </div>
            </section>
          )}

          {(section === "Strategies" || section === "Portfolio" || section === "Backtesting") && (
            <section className="card">
              <h2 className="section-title">{section}</h2>
              <div className="muted">UNAVAILABLE — No read-only backend endpoint is exposed for {section} in Phase 7/7B.</div>
            </section>
          )}
        </main>
      </div>

      <aside className="right-rail" aria-label="AI Intelligence and System Rail">
        <section className="rail-card" style={{ boxShadow: "0 0 18px rgba(34, 201, 133, 0.08)" }}>
          <h2 className="rail-title">A. AI Intelligence</h2>
          <div className="muted" style={{ fontSize: 12 }}>
            {summary?.confidence_pct
              ? `Model Confidence: ${summary.confidence_pct}`
              : "AI analysis unavailable for this run. No model inference supplied."}
          </div>
          <div style={{ marginTop: 8 }}>
            <span className="badge badge-lime">{validation ? validation.status : "MODEL: UNAVAILABLE"}</span>
          </div>
        </section>

        <section className="rail-card">
          <h2 className="rail-title">B. System Notifications</h2>
          <div style={{ fontSize: 12, display: "flex", flexDirection: "column", gap: 6 }}>
            <div>API: <strong>{error ? "UNREACHABLE" : health}</strong></div>
            <div>Mode: <strong>READ-ONLY</strong></div>
            <div>Account State: <strong>{latestSnap?.account_state ?? "N/A"}</strong></div>
          </div>
        </section>

        <section className="rail-card">
          <h2 className="rail-title">C. Recent Journal Activity</h2>
          {entries.length === 0 ? (
            <div className="muted" style={{ fontSize: 12 }}>No persisted entries.</div>
          ) : (
            <div style={{ display: "flex", flexDirection: "column", gap: 6, fontSize: 12 }}>
              {entries.slice(0, 4).map((e) => {
                const amt = parseNum(e.amount_usd) ?? 0;
                return (
                  <div key={e.entry_id} style={{ display: "flex", justifyContent: "space-between", gap: 8 }}>
                    <span>#{e.sequence_no} {e.entry_type}</span>
                    <strong>{amt >= 0 ? "+" : "-"}${Math.abs(amt).toFixed(2)}</strong>
                  </div>
                );
              })}
            </div>
          )}
        </section>

        <section className="rail-card">
          <h2 className="rail-title">D. Risk Overview</h2>
          <div style={{ fontSize: 12, display: "flex", flexDirection: "column", gap: 5 }}>
            <div>Daily Limit: <strong>-$200.00</strong></div>
            <div>Weekly Limit: <strong>-$400.00</strong></div>
            <div>Ruin Floor: <strong>$8,000.00</strong></div>
            <div>Current Drawdown: <strong>{metrics.drawdownPct !== null ? `${metrics.drawdownPct.toFixed(2)}%` : "N/A"}</strong></div>
          </div>
        </section>
      </aside>
    </div>
  );
}
