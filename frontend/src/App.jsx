import { useState, useEffect } from 'react'

const STAGES = ["Locating profile", "Reading recent posts", "Computing engagement metrics",
  "Auditing profile completeness", "Benchmarking against category", "Compiling diagnosis"]
const SEV = { critical: '#B4231E', high: '#B4541E', medium: '#B48A1E', low: '#8A8578' }
const fmt = n => n >= 1e6 ? (n / 1e6).toFixed(1) + 'M' : n >= 1e3 ? (n / 1e3).toFixed(1) + 'K' : Math.round(n)

export default function App() {
  const [handle, setHandle] = useState('')
  const [phase, setPhase] = useState('idle')
  const [stage, setStage] = useState(0)
  const [tab, setTab] = useState('report')
  const [d, setD] = useState(null)
  const [dir, setDir] = useState([])

  useEffect(() => { fetch('/api/profiles').then(r => r.json()).then(setDir).catch(() => {}) }, [])
  useEffect(() => {
    if (phase !== 'loading') return
    const t = setInterval(() => setStage(s => Math.min(s + 1, STAGES.length - 1)), 700)
    return () => clearInterval(t)
  }, [phase])

  async function run(h) {
    const u = (h || handle).replace('@', '').trim()
    if (!u) return
    setHandle(u); setPhase('loading'); setStage(0); setTab('report')
    const t0 = Date.now()
    try {
      const j = await (await fetch(`/api/analyze/${u}`)).json()
      await new Promise(r => setTimeout(r, Math.max(0, 4200 - (Date.now() - t0))))
      setD(j)
    } catch { setD({ error: 'Backend unreachable' }) }
    setPhase('done')
  }

  const ok = phase === 'done' && d && !d.error

  return (
    <div className="min-h-screen">
      <header className="border-b border-[--color-line] px-8 py-5 flex justify-between items-center sticky top-0 bg-[--color-paper] z-20">
        <button onClick={() => setPhase('idle')} className="font-display text-2xl">
          Brand<span className="text-[--color-accent]">Lens</span>
        </button>
        {ok ? (
          <nav className="flex gap-8 text-xs uppercase tracking-[0.15em]">
            {['report', 'comparison', 'actions'].map(t => (
              <button key={t} onClick={() => setTab(t)}
                className={`pb-1 border-b-2 transition-colors ${tab === t ? 'border-[--color-accent] text-[--color-accent]' : 'border-transparent text-[--color-muted] hover:text-[--color-ink]'}`}>
                {t === 'actions' ? 'Action plan' : t}
              </button>
            ))}
          </nav>
        ) : (
          <span className="text-xs text-[--color-muted] tracking-[0.2em] uppercase">Instagram Business Intelligence</span>
        )}
      </header>

      {phase === 'idle' && <Landing {...{ handle, setHandle, run, dir }} />}
      {phase === 'loading' && <Loading handle={handle} stage={stage} />}
      {phase === 'done' && d?.error && <Err d={d} back={() => setPhase('idle')} />}
      {ok && tab === 'report' && <Report d={d} />}
      {ok && tab === 'comparison' && <Comparison d={d} />}
      {ok && tab === 'actions' && <Actions d={d} />}
    </div>
  )
}

/* ============ LANDING ============ */
function Landing({ handle, setHandle, run, dir }) {
  const real = dir.filter(p => p.source === 'extracted')
  const est = dir.filter(p => p.source === 'estimated')
  return (
    <main className="max-w-3xl mx-auto px-8 pt-20 pb-20">
      <h1 className="font-display text-6xl leading-[1.05] text-center">
        Any Instagram business,<br /><em className="text-[--color-accent]">understood in seconds.</em>
      </h1>
      <p className="text-[--color-muted] mt-6 text-lg text-center max-w-xl mx-auto">
        Extraction, metric analysis, category benchmarking and a prescriptive diagnosis — from a single handle.
      </p>
      <div className="mt-12 flex gap-2">
        <div className="flex-1 flex items-center border border-[--color-line] bg-white px-5 py-4">
          <span className="text-[--color-muted] mr-1">@</span>
          <input value={handle} onChange={e => setHandle(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && run()} placeholder="nike"
            className="flex-1 outline-none bg-transparent text-lg" />
        </div>
        <button onClick={() => run()}
          className="bg-[--color-ink] text-[--color-paper] px-8 text-sm tracking-[0.15em] uppercase hover:bg-[--color-accent] transition-colors">
          Analyse
        </button>
      </div>

      <Dir title={`Extracted profiles — ${real.length}`} items={real} run={run} />
      <Dir title={`Benchmark reference set — ${est.length} (estimated)`} items={est} run={run} muted />
    </main>
  )
}

const Dir = ({ title, items, run, muted }) => items.length > 0 && (
  <div className="mt-14">
    <p className="text-xs uppercase tracking-[0.2em] text-[--color-muted] mb-4">{title}</p>
    <div className="grid grid-cols-2 gap-x-8">
      {items.map(p => (
        <button key={p.username} onClick={() => run(p.username)}
          className="flex justify-between items-baseline py-2.5 border-b border-[--color-line] text-left group">
          <span className={`text-sm group-hover:text-[--color-accent] transition-colors ${muted ? 'text-[--color-muted]' : ''}`}>
            @{p.username}
          </span>
          <span className="text-xs text-[--color-muted] tabular-nums">{fmt(p.followers)}</span>
        </button>
      ))}
    </div>
  </div>
)

function Loading({ handle, stage }) {
  return (
    <main className="max-w-md mx-auto px-8 pt-40">
      <p className="font-display text-4xl mb-12">@{handle}</p>
      {STAGES.map((s, i) => (
        <div key={s} className={`flex items-center gap-4 py-2.5 transition-all duration-500 ${i <= stage ? 'opacity-100' : 'opacity-20'}`}>
          <span className={`w-1.5 h-1.5 rounded-full ${i < stage ? 'bg-[--color-accent]' : i === stage ? 'bg-[--color-accent] animate-pulse' : 'bg-[--color-line]'}`} />
          <span className="text-sm">{s}</span>
        </div>
      ))}
    </main>
  )
}

const Err = ({ d, back }) => (
  <main className="max-w-lg mx-auto px-8 pt-40 text-center">
    <p className="font-display text-3xl mb-4">Not found</p>
    <p className="text-[--color-muted] text-sm mb-8">{d.error}</p>
    <button onClick={back} className="text-sm text-[--color-accent]">← Back</button>
  </main>
)

/* ============ PAGE 1 — REPORT ============ */
function Report({ d }) {
  const { profile: p, metrics: m, benchmark: b, diagnosis: dg, audit, posts } = d
  return (
    <main className="max-w-5xl mx-auto px-8 py-12">
      <div className="flex justify-between items-start border-b border-[--color-line] pb-10">
        <div className="max-w-xl">
          <p className="font-display text-5xl">{p.full_name}</p>
          <p className="text-[--color-muted] mt-1">@{p.username}</p>
          <p className="text-sm mt-5 leading-relaxed">{p.biography}</p>
          <div className="flex gap-2 mt-5 flex-wrap">
            <Tag>{p.category}</Tag><Tag>{m.follower_tier}</Tag>
            <Tag accent={m.activity_status !== 'active'}>{m.activity_status}</Tag>
            {p.source === 'estimated' && <Tag accent>estimated data</Tag>}
          </div>
        </div>
        <Score value={dg.health_score} grade={dg.grade} />
      </div>

      <div className="grid grid-cols-4 gap-px bg-[--color-line] mt-px">
        <Stat label="Followers" value={fmt(m.followers)} />
        <Stat label="Engagement rate" value={m.engagement_rate + '%'} />
        <Stat label="Posts / week" value={m.posts_per_week} sub={m.cadence_confidence === 'low' ? 'low confidence' : null} />
        <Stat label="Last post" value={m.days_since_last_post + 'd ago'} />
        <Stat label="Reels" value={m.reel_pct + '%'} />
        <Stat label="Avg likes" value={fmt(m.avg_likes)} />
        <Stat label="Profile complete" value={audit.completeness_score + '%'} />
        <Stat label="Follower:following" value={m.follower_following_ratio + ':1'} />
      </div>

      <Section title="Engagement by post" note={`${posts.length} most recent`}>
        <Bars posts={posts} />
        <Legend items={[['Reel', 'var(--color-accent)'], ['Static', 'var(--color-ink)']]} />
      </Section>

      <div className="grid grid-cols-[280px_1fr] gap-12 mt-14">
        <div>
          <H>Content mix</H>
          <Donut reel={m.reel_pct} />
          <div className="mt-6 space-y-1.5 text-xs">
            <Row k="Reels" v={m.reel_pct + '%'} />
            <Row k="Static" v={(100 - m.reel_pct) + '%'} />
            <Row k="Avg hashtags" v={m.avg_hashtags} />
            <Row k="Geo-tagged" v={m.location_tag_pct + '%'} />
          </div>
        </div>
        <div>
          <H>Deviation from {b.available ? b.scope : 'category'} average</H>
          {b.available && <Deviation dims={b.dimensions} />}
        </div>
      </div>

      {m.top_hashtags.length > 0 && (
        <Section title="Dominant hashtags">
          <div className="flex flex-wrap gap-2">{m.top_hashtags.map(t => <Tag key={t}>#{t}</Tag>)}</div>
        </Section>
      )}
    </main>
  )
}

/* ============ PAGE 2 — COMPARISON ============ */
function Comparison({ d }) {
  const { profile: p, metrics: m, benchmark: b } = d
  const [metric, setMetric] = useState('followers')

  if (!b.available) return <main className="max-w-5xl mx-auto px-8 py-20 text-[--color-muted]">No peer data available.</main>

  const all = [
    { username: p.username, full_name: p.full_name, source: p.source, isMe: true,
      followers: m.followers, engagement_rate: m.engagement_rate, posts_per_week: m.posts_per_week,
      reel_pct: m.reel_pct, avg_likes: m.avg_likes, avg_comments: m.avg_comments,
      avg_hashtags: m.avg_hashtags, activity_status: m.activity_status,
      days_since_last_post: m.days_since_last_post },
    ...b.peer_detail.map(x => ({ ...x, isMe: false })),
  ]

  const METRICS = [
    ['followers', 'Audience size', fmt],
    ['engagement_rate', 'Engagement rate %', v => v + '%'],
    ['posts_per_week', 'Posts per week', v => v],
    ['reel_pct', 'Reel adoption %', v => v + '%'],
    ['avg_likes', 'Average likes', fmt],
    ['avg_hashtags', 'Hashtags per post', v => v],
  ]
  const label = METRICS.find(x => x[0] === metric)[1]
  const fmtFn = METRICS.find(x => x[0] === metric)[2]

  return (
    <main className="max-w-5xl mx-auto px-8 py-12">
      <p className="font-display text-5xl">Category comparison</p>
      <p className="text-[--color-muted] mt-2">
        @{p.username} against {b.peer_count} {b.scope} peers
      </p>

      <div className="flex gap-2 mt-8 flex-wrap">
        {METRICS.map(([k, l]) => (
          <button key={k} onClick={() => setMetric(k)}
            className={`text-xs px-3 py-1.5 border transition-colors ${metric === k
              ? 'border-[--color-accent] text-[--color-accent]'
              : 'border-[--color-line] text-[--color-muted] hover:border-[--color-muted]'}`}>
            {l}
          </button>
        ))}
      </div>

      <Section title={label}>
        <HBars rows={all} field={metric} fmtFn={fmtFn} />
      </Section>

            <div className="grid grid-cols-[1fr_320px] gap-12 mt-14">
        <div>
          <H>Multi-dimensional profile</H>
          <Radar rows={all} />
        </div>
        <div>
          <H>Rank by dimension</H>
          <RankStack rows={all} me={p.username} />
        </div>
      </div>

      <Section title="Full matrix">
        <table className="w-full text-sm">
          <thead>
            <tr className="text-[10px] uppercase tracking-wider text-[--color-muted] border-b border-[--color-line]">
              <th className="text-left py-2 font-normal">Profile</th>
              <th className="text-right font-normal">Followers</th>
              <th className="text-right font-normal">Eng %</th>
              <th className="text-right font-normal">Posts/wk</th>
              <th className="text-right font-normal">Reels</th>
              <th className="text-right font-normal">Avg likes</th>
              <th className="text-right font-normal">Last post</th>
              <th className="text-right font-normal">Status</th>
            </tr>
          </thead>
          <tbody>
            {[...all].sort((a, c) => c.followers - a.followers).map(x => (
              <tr key={x.username} className={`border-b border-[--color-line] ${x.isMe ? 'bg-[#F1ECE3] font-medium' : 'text-[--color-muted]'}`}>
                <td className="py-2.5">
                  @{x.username}
                  {x.source === 'estimated' && <span className="ml-2 text-[9px] uppercase tracking-wider opacity-50">est</span>}
                </td>
                <td className="text-right tabular-nums">{fmt(x.followers)}</td>
                <td className="text-right tabular-nums">{x.engagement_rate}%</td>
                <td className="text-right tabular-nums">{x.posts_per_week}</td>
                <td className="text-right tabular-nums">{x.reel_pct}%</td>
                <td className="text-right tabular-nums">{fmt(x.avg_likes)}</td>
                <td className="text-right tabular-nums">{x.days_since_last_post}d</td>
                <td className="text-right text-xs">{x.activity_status}</td>
              </tr>
            ))}
          </tbody>
        </table>
        <p className="text-[10px] text-[--color-muted] mt-4">
          Rows marked <span className="uppercase tracking-wider">est</span> are estimated benchmark
          references, not extracted data.
        </p>
      </Section>
    </main>
  )
}

/* ============ PAGE 3 — ACTION PLAN ============ */
function Actions({ d }) {
  const { profile: p, diagnosis: dg, audit, metrics: m } = d
  const [done, setDone] = useState({})
  const SEV_W = { critical: 30, high: 15, medium: 8, low: 3 }

  const counts = ['critical', 'high', 'medium', 'low']
    .map(s => ({ sev: s, n: dg.weaknesses.filter(w => w.severity === s).length }))
  const recoverable = dg.weaknesses.reduce((a, w) => a + SEV_W[w.severity], 0)
  const projected = Math.min(100, dg.health_score + Object.keys(done).length * 8)

  return (
    <main className="max-w-5xl mx-auto px-8 py-12">
      <div className="flex justify-between items-start">
        <div>
          <p className="font-display text-5xl">Action plan</p>
          <p className="text-[--color-muted] mt-2">@{p.username} · {dg.weaknesses.length} findings</p>
        </div>
        <div className="text-right">
          <p className="text-[10px] uppercase tracking-wider text-[--color-muted]">Projected score</p>
          <p className="font-display text-5xl tabular-nums">
            {dg.health_score}<span className="text-[--color-muted]"> → </span>
            <span className="text-[--color-accent]">{projected}</span>
          </p>
          <p className="text-[10px] text-[--color-muted]">{recoverable} pts recoverable</p>
        </div>
      </div>

      <Section title="Findings by severity">
        <div className="flex items-end gap-6 h-40 border-b border-[--color-line]">
          {counts.map(c => {
            const max = Math.max(...counts.map(x => x.n), 1)
            return (
              <div key={c.sev} className="flex-1 flex flex-col items-center justify-end h-full">
                <span className="font-display text-3xl mb-2">{c.n}</span>
                <div className="w-full transition-all duration-1000"
                  style={{ height: `${(c.n / max) * 60}%`, background: SEV[c.sev], minHeight: c.n ? 4 : 0 }} />
                <span className="text-[10px] uppercase tracking-wider text-[--color-muted] mt-2">{c.sev}</span>
              </div>
            )
          })}
        </div>
      </Section>

      <div className="grid grid-cols-2 gap-12 mt-14">
        <div>
          <H>Diagnosed weaknesses</H>
          <div className="space-y-5 mt-5">
            {dg.weaknesses.map((w, i) => (
              <div key={i} className="border-l-2 pl-4" style={{ borderColor: SEV[w.severity] }}>
                <div className="flex items-baseline gap-2">
                  <span className="text-[10px] uppercase tracking-wider" style={{ color: SEV[w.severity] }}>
                    {w.severity} · −{SEV_W[w.severity]}pts
                  </span>
                </div>
                <p className="text-sm font-medium mt-0.5">{w.title}</p>
                <p className="text-xs text-[--color-muted] mt-1 leading-relaxed">{w.detail}</p>
              </div>
            ))}
            {!dg.weaknesses.length && <p className="text-sm text-[--color-muted]">None detected.</p>}
          </div>
          {dg.strengths.length > 0 && (
            <>
              <H className="mt-10">Strengths</H>
              <div className="space-y-2 mt-4">
                {dg.strengths.map((s, i) => (
                  <p key={i} className="text-xs text-[--color-muted] border-l-2 border-[#4A7A3A] pl-4 leading-relaxed">{s}</p>
                ))}
              </div>
            </>
          )}
        </div>

        <div>
          <H>Prioritised actions</H>
          <p className="text-[10px] text-[--color-muted] mt-1 mb-5">Tick to model the score impact</p>
          <div className="space-y-3">
            {dg.actions.map((a, i) => {
              const on = done[i]
              return (
                <button key={i} onClick={() => setDone(s => ({ ...s, [i]: !s[i] }))}
                  className={`w-full flex gap-4 text-left p-4 border transition-all ${on
                    ? 'border-[#4A7A3A] bg-[#F2F5EF]' : 'border-[--color-line] hover:border-[--color-muted]'}`}>
                  <span className={`w-4 h-4 border shrink-0 mt-0.5 flex items-center justify-center text-[10px] ${on
                    ? 'bg-[#4A7A3A] border-[#4A7A3A] text-white' : 'border-[--color-muted]'}`}>
                    {on ? '✓' : ''}
                  </span>
                  <span className={`text-sm leading-relaxed ${on ? 'line-through opacity-50' : ''}`}>{a}</span>
                </button>
              )
            })}
          </div>

          <H className="mt-10">Profile completeness</H>
          <div className="mt-4 space-y-2">
            {Object.entries(audit.checks).map(([k, v]) => (
              <div key={k} className="flex justify-between text-xs border-b border-[--color-line] pb-1.5">
                <span className={v ? '' : 'text-[--color-muted]'}>{k.replace(/_/g, ' ')}</span>
                <span style={{ color: v ? '#4A7A3A' : '#B4231E' }}>{v ? '✓' : '✕'}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </main>
  )
}

/* ============ PRIMITIVES ============ */
const H = ({ children, className = '' }) => (
  <p className={`text-xs uppercase tracking-[0.2em] text-[--color-muted] ${className}`}>{children}</p>
)
const Tag = ({ children, accent }) => (
  <span className={`text-[11px] px-2.5 py-1 border ${accent ? 'border-[--color-accent] text-[--color-accent]' : 'border-[--color-line] text-[--color-muted]'}`}>{children}</span>
)
const Row = ({ k, v }) => (
  <div className="flex justify-between border-b border-[--color-line] pb-1">
    <span className="text-[--color-muted]">{k}</span><span className="tabular-nums">{v}</span>
  </div>
)
const Stat = ({ label, value, sub }) => (
  <div className="bg-[--color-paper] py-6 px-1">
    <p className="text-[10px] uppercase tracking-wider text-[--color-muted]">{label}</p>
    <p className="font-display text-3xl mt-1 tabular-nums">{value}</p>
    {sub && <p className="text-[10px] text-[--color-accent] mt-0.5">{sub}</p>}
  </div>
)
const Section = ({ title, note, children }) => (
  <div className="mt-14">
    <div className="flex justify-between items-baseline mb-5">
      <H>{title}</H>{note && <span className="text-xs text-[--color-muted]">{note}</span>}
    </div>
    {children}
  </div>
)
const Legend = ({ items }) => (
  <div className="flex gap-5 mt-4">
    {items.map(([l, c]) => (
      <span key={l} className="flex items-center gap-2 text-[10px] text-[--color-muted]">
        <span className="w-3 h-3" style={{ background: c }} />{l}
      </span>
    ))}
  </div>
)

function Score({ value, grade }) {
  const r = 52, c = 2 * Math.PI * r
  const [v, setV] = useState(0)
  useEffect(() => { const t = setTimeout(() => setV(value), 100); return () => clearTimeout(t) }, [value])
  const col = value >= 70 ? '#4A7A3A' : value >= 40 ? '#B4841E' : '#B4231E'
  return (
    <div className="relative shrink-0">
      <svg width="140" height="140" className="-rotate-90">
        <circle cx="70" cy="70" r={r} fill="none" stroke="var(--color-line)" strokeWidth="6" />
        <circle cx="70" cy="70" r={r} fill="none" stroke={col} strokeWidth="6"
          strokeDasharray={c} strokeDashoffset={c - (v / 100) * c}
          style={{ transition: 'stroke-dashoffset 1.4s cubic-bezier(.2,.8,.2,1)' }} />
      </svg>
      <div className="absolute inset-0 flex flex-col items-center justify-center">
        <span className="font-display text-5xl leading-none">{grade}</span>
        <span className="text-xs text-[--color-muted] mt-1">{value}/100</span>
      </div>
    </div>
  )
}

function Bars({ posts }) {
  const max = Math.max(...posts.map(p => p.likes + p.comments), 1)
  return (
    <div className="flex items-end gap-3 h-52 border-b border-[--color-line]">
      {posts.map((p, i) => {
        const t = p.likes + p.comments
        return (
          <div key={i} className="flex-1 flex flex-col items-center justify-end h-full group">
            <span className="text-[10px] tabular-nums mb-1 opacity-0 group-hover:opacity-100 transition-opacity">{fmt(t)}</span>
            <div className="w-full transition-all duration-700"
              style={{ height: `${(t / max) * 88}%`, background: p.is_reel ? 'var(--color-accent)' : 'var(--color-ink)' }} />
            <span className="text-[10px] text-[--color-muted] mt-2">{p.days_ago}d</span>
          </div>
        )
      })}
    </div>
  )
}

function HBars({ rows, field, fmtFn }) {
  const sorted = [...rows].sort((a, b) => b[field] - a[field])
  const max = Math.max(...sorted.map(r => r[field]), 1)
  return (
    <div className="space-y-2.5">
      {sorted.map((r, i) => (
        <div key={r.username} className="flex items-center gap-4">
          <span className={`w-52 text-xs truncate text-right ${r.isMe ? 'font-medium' : 'text-[--color-muted]'}`}>
            @{r.username}
            {r.source === 'estimated' && <span className="ml-1.5 text-[9px] uppercase opacity-40">est</span>}
          </span>
          <div className="flex-1 h-6 relative">
            <div className="h-full transition-all duration-700"
              style={{
                width: `${Math.max((r[field] / max) * 100, 0.6)}%`,
                background: r.isMe ? 'var(--color-accent)' : 'var(--color-line)',
                transitionDelay: `${i * 50}ms`,
              }} />
            <span className="absolute left-2 top-0 h-full flex items-center text-[10px] tabular-nums"
              style={{ color: r.isMe ? 'white' : 'var(--color-muted)' }}>
              {fmtFn(r[field])}
            </span>
          </div>
        </div>
      ))}
    </div>
  )
}



function Donut({ reel }) {
  const r = 58, c = 2 * Math.PI * r
  return (
    <svg width="150" height="150" className="mt-4 -rotate-90">
      <circle cx="75" cy="75" r={r} fill="none" stroke="var(--color-ink)" strokeWidth="18" />
      <circle cx="75" cy="75" r={r} fill="none" stroke="var(--color-accent)" strokeWidth="18"
        strokeDasharray={`${(reel / 100) * c} ${c}`}
        style={{ transition: 'stroke-dasharray 1.2s ease-out' }} />
    </svg>
  )
}

function Deviation({ dims }) {
  return (
    <div className="mt-4 space-y-4">
      {Object.values(dims).map(d => {
        const pct = Math.max(-100, Math.min(200, d.delta_pct))
        const w = Math.min(Math.abs(pct) / 2, 50)
        return (
          <div key={d.label}>
            <div className="flex justify-between text-xs mb-1.5">
              <span>{d.label}</span>
              <span className="text-[--color-muted] tabular-nums">
                {d.value} vs {d.peer_avg} · #{d.rank}/{d.of}
              </span>
            </div>
            <div className="relative h-1.5 bg-[--color-line]">
              <div className="absolute inset-y-0 left-1/2 w-px bg-[--color-muted] z-10" />
              <div className="absolute inset-y-0 transition-all duration-1000"
                style={{
                  left: pct >= 0 ? '50%' : `${50 - w}%`, width: `${w}%`,
                  background: pct >= 0 ? '#4A7A3A' : '#B4231E',
                }} />
            </div>
          </div>
        )
      })}
    </div>
  )
}
const RADAR_AXES = [
  ['engagement_rate', 'Engagement'],
  ['posts_per_week', 'Cadence'],
  ['reel_pct', 'Reels'],
  ['followers', 'Audience'],
  ['avg_hashtags', 'Hashtags'],
]

function Radar({ rows }) {
  const me = rows.find(r => r.isMe)
  const peers = rows.filter(r => !r.isMe)
  const S = 340, C = S / 2, R = 118
  const [on, setOn] = useState(false)
  useEffect(() => { const t = setTimeout(() => setOn(true), 150); return () => clearTimeout(t) }, [])

  const norm = (field, v) => {
    const vals = rows.map(r => r[field])
    const max = Math.max(...vals, 1)
    return field === 'followers'
      ? Math.log10(Math.max(v, 1)) / Math.log10(max) || 0
      : v / max
  }
  const avg = f => peers.reduce((a, r) => a + norm(f, r[f]), 0) / (peers.length || 1)

  const pt = (i, mag) => {
    const a = (Math.PI * 2 * i) / RADAR_AXES.length - Math.PI / 2
    return [C + Math.cos(a) * R * mag, C + Math.sin(a) * R * mag]
  }
  const poly = fn => RADAR_AXES.map(([f], i) => pt(i, on ? Math.max(fn(f), 0.02) : 0).join(',')).join(' ')

  return (
    <svg viewBox={`0 0 ${S} ${S}`} className="w-full max-w-[400px] mt-4">
      {[0.25, 0.5, 0.75, 1].map(g => (
        <polygon key={g} points={RADAR_AXES.map((_, i) => pt(i, g).join(',')).join(' ')}
          fill="none" stroke="var(--color-line)" strokeWidth="0.5" />
      ))}
      {RADAR_AXES.map((_, i) => {
        const [x, y] = pt(i, 1)
        return <line key={i} x1={C} y1={C} x2={x} y2={y} stroke="var(--color-line)" strokeWidth="0.5" />
      })}

      <polygon points={poly(avg)} fill="#6B655922" stroke="var(--color-muted)"
        strokeWidth="1" strokeDasharray="3 3"
        style={{ transition: 'all 1.1s cubic-bezier(.2,.8,.2,1)' }} />
      <polygon points={poly(f => norm(f, me[f]))} fill="#B4541E28" stroke="var(--color-accent)"
        strokeWidth="2" style={{ transition: 'all 1.1s cubic-bezier(.2,.8,.2,1) .15s' }} />

      {RADAR_AXES.map(([f], i) => {
        const [x, y] = pt(i, on ? Math.max(norm(f, me[f]), 0.02) : 0)
        return <circle key={f} cx={x} cy={y} r="3.5" fill="var(--color-accent)"
          style={{ transition: 'all 1.1s cubic-bezier(.2,.8,.2,1) .15s' }} />
      })}

      {RADAR_AXES.map(([, label], i) => {
        const [x, y] = pt(i, 1.22)
        return (
          <text key={label} x={x} y={y} fontSize="11" fill="var(--color-muted)"
            textAnchor={Math.abs(x - C) < 12 ? 'middle' : x > C ? 'start' : 'end'}
            dominantBaseline="middle">{label}</text>
        )
      })}
    </svg>
  )
}

function RankStack({ rows, me }) {
  const dims = [
    ['followers', 'Audience'], ['engagement_rate', 'Engagement'],
    ['posts_per_week', 'Cadence'], ['reel_pct', 'Reels'], ['avg_hashtags', 'Hashtags'],
  ]
  return (
    <div className="mt-4 space-y-5">
      {dims.map(([f, label]) => {
        const sorted = [...rows].sort((a, b) => b[f] - a[f])
        const pos = sorted.findIndex(r => r.username === me) + 1
        const total = sorted.length
        const top = pos <= Math.ceil(total / 3)
        return (
          <div key={f}>
            <div className="flex justify-between items-baseline mb-2">
              <span className="text-xs">{label}</span>
              <span className="text-xs tabular-nums" style={{ color: top ? '#4A7A3A' : 'var(--color-muted)' }}>
                #{pos} of {total}
              </span>
            </div>
            <div className="flex gap-1">
              {sorted.map((r, i) => (
                <div key={r.username} className="flex-1 h-6 transition-all duration-500"
                  title={`@${r.username}`}
                  style={{
                    background: r.username === me ? 'var(--color-accent)' : 'var(--color-line)',
                    transitionDelay: `${i * 40}ms`,
                  }} />
              ))}
            </div>
          </div>
        )
      })}
      <p className="text-[10px] text-[--color-muted] pt-2 leading-relaxed">
        Each block is one profile, ordered best to worst. Highlighted block is the analysed account.
      </p>
    </div>
  )
}