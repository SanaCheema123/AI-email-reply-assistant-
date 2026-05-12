import { Mail, FileText, Sparkles, X } from "lucide-react"
import { EMAIL_TYPES, TONES, LENGTHS } from "../constants"

function Label({ text }) {
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 12 }}>
      <div style={{ width: 4, height: 16, borderRadius: 2, background: "linear-gradient(180deg,#A8E63D,#6DB82E)" }} />
      <span style={{ fontSize: 10.5, fontWeight: 800, color: "#3A5A1A", letterSpacing: "0.1em", textTransform: "uppercase" }}>{text}</span>
    </div>
  )
}

function Spinner() {
  return <div style={{ width: 18, height: 18, flexShrink: 0, border: "3px solid rgba(255,255,255,0.25)", borderTopColor: "#fff", borderRadius: "50%", animation: "spin 0.75s linear infinite" }} />
}

export default function ConfigPanel({ emailType, setEmailType, tone, setTone, length, setLength, original, setOriginal, context, setContext, loading, error, setError, onGenerate }) {

  const clearEmail = () => {
    setOriginal("")
    setContext("")
    setError("")
  }

  return (
    <aside style={{ background: "#fff", borderRight: "1.5px solid #D4EFB0", overflowY: "auto", maxHeight: "calc(100vh - 66px)", padding: "24px 22px 32px" }}>

      <div style={{ marginBottom: 26 }}>
        <Label text="Email Type" />
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 8 }}>
          {EMAIL_TYPES.map(t => {
            const a = emailType === t.id
            return (
              <button key={t.id} onClick={() => setEmailType(t.id)} style={{ padding: "10px 11px", borderRadius: 10, cursor: "pointer", border: a ? "2px solid "+t.border : "1.5px solid #E0F0D0", background: a ? t.bg : "#F8FCF4", display: "flex", alignItems: "center", gap: 8, transition: "all 0.15s", textAlign: "left" }}>
                <div style={{ width: 28, height: 28, borderRadius: 7, background: t.bg, border: "1.5px solid "+t.border, display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0, fontSize: 13 }}>{t.emoji}</div>
                <span style={{ fontSize: 12, fontWeight: a ? 700 : 500, color: a ? t.color : "#2D4A1A", lineHeight: 1.25 }}>{t.label}</span>
              </button>
            )
          })}
        </div>
      </div>

      <div style={{ marginBottom: 26 }}>
        <Label text="Reply Tone" />
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 8 }}>
          {TONES.map(t => {
            const a = tone === t.id
            return (
              <button key={t.id} onClick={() => setTone(t.id)} style={{ padding: "9px 11px", borderRadius: 9, cursor: "pointer", border: a ? "2px solid #6DB82E" : "1.5px solid #E0F0D0", background: a ? "#EAF5D8" : "#F8FCF4", textAlign: "left", transition: "all 0.15s" }}>
                <div style={{ fontSize: 13, fontWeight: a ? 700 : 600, color: a ? "#3A7A10" : "#1E2D0E", marginBottom: 3 }}>{t.id}</div>
                <div style={{ fontSize: 11, color: a ? "#6DB82E" : "#7A9A6A", fontWeight: 500 }}>{t.desc}</div>
              </button>
            )
          })}
        </div>
      </div>

      <div style={{ marginBottom: 26 }}>
        <Label text="Reply Length" />
        <div style={{ display: "flex", gap: 8 }}>
          {LENGTHS.map(l => {
            const a = length === l.id
            return (
              <button key={l.id} onClick={() => setLength(l.id)} style={{ flex: 1, padding: "10px 7px", borderRadius: 9, cursor: "pointer", border: a ? "2px solid #6DB82E" : "1.5px solid #E0F0D0", background: a ? "#EAF5D8" : "#F8FCF4", textAlign: "center", transition: "all 0.15s" }}>
                <div style={{ fontSize: 12.5, fontWeight: 700, color: a ? "#3A7A10" : "#1E2D0E", marginBottom: 3 }}>{l.name}</div>
                <div style={{ fontSize: 10.5, color: a ? "#6DB82E" : "#7A9A6A", fontWeight: 500 }}>{l.desc}</div>
              </button>
            )
          })}
        </div>
      </div>

      <div style={{ marginBottom: 18 }}>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: 9 }}>
          <label style={{ fontSize: 13, fontWeight: 700, color: "#1E2D0E", display: "flex", alignItems: "center", gap: 7 }}>
            <Mail size={13} color="#6DB82E" strokeWidth={2.2} />
            Original Email <span style={{ color: "#EF4444", fontSize: 14 }}>*</span>
          </label>
          {original && (
            <button onClick={clearEmail} style={{ display: "flex", alignItems: "center", gap: 4, padding: "3px 10px", borderRadius: 20, border: "1.5px solid #FCA5A5", background: "#FEE2E2", color: "#B91C1C", fontSize: 11.5, fontWeight: 700, cursor: "pointer", transition: "all 0.15s" }}>
              <X size={11} /> Clear
            </button>
          )}
        </div>
        <textarea rows={7} value={original} onChange={e => { setOriginal(e.target.value); setError("") }} placeholder="Paste the email you received and want to reply to..."
          style={{ width: "100%", borderRadius: 10, padding: "12px 14px", border: error ? "2px solid #EF4444" : "1.5px solid #C8E8A0", background: "#fff", color: "#111827", fontSize: 13, lineHeight: 1.7, resize: "vertical" }} />
        {error && <div style={{ fontSize: 12.5, color: "#DC2626", marginTop: 7, fontWeight: 600 }}>⚠ {error}</div>}
      </div>

      <div style={{ marginBottom: 22 }}>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: 9 }}>
          <label style={{ fontSize: 13, fontWeight: 700, color: "#1E2D0E", display: "flex", alignItems: "center", gap: 7 }}>
            <FileText size={13} color="#6DB82E" strokeWidth={2.2} />
            Context <span style={{ fontSize: 11.5, color: "#7A9A6A", fontWeight: 500 }}>(optional)</span>
          </label>
          {context && (
            <button onClick={() => setContext("")} style={{ display: "flex", alignItems: "center", gap: 4, padding: "3px 10px", borderRadius: 20, border: "1.5px solid #FCA5A5", background: "#FEE2E2", color: "#B91C1C", fontSize: 11.5, fontWeight: 700, cursor: "pointer" }}>
              <X size={11} /> Clear
            </button>
          )}
        </div>
        <textarea rows={3} value={context} onChange={e => setContext(e.target.value)} placeholder="E.g. Agreed 15% discount, deadline Friday, client name Ahmed..."
          style={{ width: "100%", borderRadius: 10, padding: "11px 14px", border: "1.5px solid #C8E8A0", background: "#fff", color: "#111827", fontSize: 13, lineHeight: 1.7, resize: "vertical" }} />
      </div>

      <button onClick={onGenerate} disabled={loading} style={{ width: "100%", padding: "14px 20px", borderRadius: 12, border: "none", cursor: loading ? "not-allowed" : "pointer", background: loading ? "linear-gradient(135deg,#7AAA3A,#5A8A1A)" : "linear-gradient(135deg,#A8E63D,#6DB82E)", color: loading ? "#fff" : "#1A2E05", fontSize: 14, fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center", gap: 10, boxShadow: loading ? "none" : "0 6px 24px rgba(109,184,46,0.45)", transition: "all 0.2s" }}>
        {loading ? <><Spinner /><span style={{ color: "#fff" }}>Generating Reply...</span></> : <><Sparkles size={16} strokeWidth={2.2} /><span>Generate Professional Reply</span></>}
      </button>
    </aside>
  )
}