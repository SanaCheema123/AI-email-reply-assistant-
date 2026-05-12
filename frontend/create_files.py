import os
os.makedirs("src/components", exist_ok=True)
os.makedirs("public", exist_ok=True)

files = {}

files["src/index.css"] = '''*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif;
  background: #F2F9EC;
  color: #1E2D0E;
  min-height: 100vh;
}
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #EAF5D8; }
::-webkit-scrollbar-thumb { background: #A8D96B; border-radius: 4px; }
textarea { font-family: inherit; transition: border-color 0.15s, box-shadow 0.15s; }
textarea:focus { outline: none; border-color: #6DB82E !important; box-shadow: 0 0 0 3px rgba(109,184,46,0.15) !important; }
button { font-family: inherit; }
@keyframes spin    { to { transform: rotate(360deg); } }
@keyframes fadeUp  { from { opacity:0; transform:translateY(10px); } to { opacity:1; transform:translateY(0); } }
@keyframes pulse   { 0%,100%{opacity:1} 50%{opacity:0.4} }'''

files["src/constants.js"] = '''export const EMAIL_TYPES = [
  { id:"client",    label:"Client Reply",       color:"#6D28D9", bg:"#EDE9FE", border:"#C4B5FD", emoji:"💼" },
  { id:"hr",        label:"HR & Recruitment",   color:"#1D4ED8", bg:"#DBEAFE", border:"#93C5FD", emoji:"👥" },
  { id:"sales",     label:"Sales Outreach",     color:"#047857", bg:"#D1FAE5", border:"#6EE7B7", emoji:"📈" },
  { id:"complaint", label:"Complaint Response", color:"#B91C1C", bg:"#FEE2E2", border:"#FCA5A5", emoji:"🛡️" },
  { id:"followup",  label:"Follow-Up",          color:"#B45309", bg:"#FEF3C7", border:"#FCD34D", emoji:"🔁" },
  { id:"intro",     label:"Introduction",       color:"#0E7490", bg:"#CFFAFE", border:"#67E8F9", emoji:"🤝" },
  { id:"meeting",   label:"Meeting Request",    color:"#7C3AED", bg:"#F3E8FF", border:"#C4B5FD", emoji:"📅" },
  { id:"apology",   label:"Apology",            color:"#9D174D", bg:"#FCE7F3", border:"#F9A8D4", emoji:"🙏" },
]
export const TONES = [
  { id:"Professional", desc:"Clear & business-ready"  },
  { id:"Formal",       desc:"Structured & respectful" },
  { id:"Friendly",     desc:"Warm & approachable"     },
  { id:"Concise",      desc:"Brief & to-the-point"    },
  { id:"Empathetic",   desc:"Understanding & caring"  },
  { id:"Assertive",    desc:"Confident & direct"      },
]
export const LENGTHS = [
  { id:"brief",    name:"Brief",    desc:"2-3 sentences"  },
  { id:"standard", name:"Standard", desc:"1-2 paragraphs" },
  { id:"detailed", name:"Detailed", desc:"3+ paragraphs"  },
]'''

files["src/api.js"] = '''import axios from "axios"
const api = axios.create({
  baseURL: "/api/v1/email",
  headers: { "Content-Type": "application/json" },
  timeout: 30000,
})
export const generateReply = (payload) => api.post("/generate", payload)
export const getHistory    = (limit = 10) => api.get("/history?limit=" + limit)
export const getOptions    = () => api.get("/options")
export const clearHistory  = () => api.delete("/history")'''

files["src/components/Header.jsx"] = '''export default function Header({ genCount }) {
  return (
    <header style={{
      background: "linear-gradient(110deg, #1A1E1A 0%, #2A3A1A 50%, #3A5A1A 100%)",
      height: 66, padding: "0 32px",
      display: "flex", alignItems: "center", justifyContent: "space-between",
      boxShadow: "0 2px 20px rgba(109,184,46,0.35)",
      position: "sticky", top: 0, zIndex: 100, flexShrink: 0,
    }}>
      <div style={{ display: "flex", alignItems: "center", gap: 13 }}>
        <img
          src="/logo.png"
          alt="AIVONEX Logo"
          onError={e => { e.target.style.display="none"; e.target.nextSibling.style.display="flex"; }}
          style={{ height: 42, width: "auto", objectFit: "contain" }}
        />
        <div style={{
          display: "none", width: 40, height: 40, borderRadius: 11,
          background: "linear-gradient(135deg,#A8E63D,#6DB82E)",
          alignItems: "center", justifyContent: "center",
          fontWeight: 800, fontSize: 14, color: "#fff",
          boxShadow: "0 4px 12px rgba(168,230,61,0.4)",
        }}>AX</div>
        <div>
          <div style={{ fontSize: 16, fontWeight: 800, color: "#fff", letterSpacing: "-0.025em", lineHeight: 1 }}>AIVONEX</div>
          <div style={{ fontSize: 10, color: "#A8E63D", letterSpacing: "0.12em", textTransform: "uppercase", marginTop: 4, fontWeight: 600 }}>
            AI Email Reply Assistant
          </div>
        </div>
      </div>
      <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
        {genCount > 0 && (
          <div style={{ background: "rgba(168,230,61,0.15)", border: "1px solid rgba(168,230,61,0.3)", borderRadius: 22, padding: "5px 14px", fontSize: 12, color: "#A8E63D", fontWeight: 600 }}>
            {genCount} generated
          </div>
        )}
        <div style={{ display: "flex", alignItems: "center", gap: 7, background: "rgba(52,211,153,0.12)", border: "1px solid rgba(52,211,153,0.25)", borderRadius: 22, padding: "5px 14px" }}>
          <div style={{ width: 7, height: 7, borderRadius: "50%", background: "#34D399", animation: "pulse 2s infinite" }} />
          <span style={{ fontSize: 12, color: "#6EE7B7", fontWeight: 600 }}>AI Online</span>
        </div>
      </div>
    </header>
  )
}'''

files["src/components/ConfigPanel.jsx"] = '''import { Mail, FileText, Sparkles, X } from "lucide-react"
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
}'''

files["src/components/OutputPanel.jsx"] = '''import { useState } from "react"
import { Copy, RefreshCw, Trash2, Check, Mail, Zap } from "lucide-react"
import { EMAIL_TYPES, LENGTHS } from "../constants"

export default function OutputPanel({ reply, loading, emailType, tone, length, onRegenerate, onClear }) {
  const [copied, setCopied] = useState(false)
  const selType = EMAIL_TYPES.find(t => t.id === emailType)
  const selLen  = LENGTHS.find(l => l.id === length)
  const words   = reply ? reply.split(/\s+/).filter(Boolean).length : 0

  const copyReply = () => {
    navigator.clipboard.writeText(reply)
    setCopied(true)
    setTimeout(() => setCopied(false), 2200)
  }

  return (
    <main style={{ padding: "28px", overflowY: "auto", maxHeight: "calc(100vh - 66px)", background: "#F2F9EC" }}>
      <div style={{ marginBottom: 22 }}>
        <h1 style={{ fontSize: 20, fontWeight: 800, color: "#1A2E05", letterSpacing: "-0.025em" }}>Generated Reply</h1>
        <p style={{ fontSize: 13, color: "#5A8A3A", marginTop: 6, fontWeight: 500 }}>AI-crafted by Groq · Professional · Ready to send</p>
      </div>

      {loading ? (
        <div style={{ background: "#fff", borderRadius: 16, border: "1.5px solid #C8E8A0", padding: "56px 40px", textAlign: "center", display: "flex", flexDirection: "column", alignItems: "center", gap: 20, animation: "fadeUp 0.3s ease" }}>
          <div style={{ width: 54, height: 54, borderRadius: 15, background: "#EAF5D8", display: "flex", alignItems: "center", justifyContent: "center" }}>
            <div style={{ width: 26, height: 26, border: "3px solid #C8E8A0", borderTopColor: "#6DB82E", borderRadius: "50%", animation: "spin 0.8s linear infinite" }} />
          </div>
          <div>
            <div style={{ fontSize: 16, fontWeight: 800, color: "#1E2D0E", marginBottom: 7 }}>Crafting your reply...</div>
            <div style={{ fontSize: 13, color: "#5A8A3A", fontWeight: 500 }}>Writing a <b style={{ color: "#6DB82E" }}>{tone?.toLowerCase()}</b> {selType?.label?.toLowerCase()} in <b style={{ color: "#6DB82E" }}>{selLen?.name?.toLowerCase()}</b> format</div>
          </div>
        </div>
      ) : !reply ? (
        <div style={{ background: "#fff", borderRadius: 16, border: "2px dashed #A8D96B", padding: "60px 36px", textAlign: "center", display: "flex", flexDirection: "column", alignItems: "center", gap: 18 }}>
          <div style={{ width: 66, height: 66, borderRadius: 18, background: "#EAF5D8", display: "flex", alignItems: "center", justifyContent: "center" }}>
            <Mail size={30} color="#6DB82E" strokeWidth={1.5} />
          </div>
          <div>
            <div style={{ fontSize: 17, fontWeight: 800, color: "#1E2D0E", marginBottom: 8 }}>Your reply will appear here</div>
            <div style={{ fontSize: 13, color: "#7A9A6A", lineHeight: 1.75, maxWidth: 300, margin: "0 auto", fontWeight: 500 }}>Select email type, choose tone and length, paste the original email, then click Generate.</div>
          </div>
          <div style={{ display: "flex", gap: 8, flexWrap: "wrap", justifyContent: "center" }}>
            {["Client Reply", "HR & Recruitment", "Sales Outreach"].map(t => (
              <span key={t} style={{ fontSize: 12, padding: "5px 13px", borderRadius: 20, background: "#EAF5D8", color: "#4A8A1A", fontWeight: 600 }}>{t}</span>
            ))}
          </div>
        </div>
      ) : (
        <div style={{ background: "#fff", borderRadius: 16, border: "1.5px solid #C8E8A0", overflow: "hidden", boxShadow: "0 4px 24px rgba(109,184,46,0.12)", animation: "fadeUp 0.35s ease" }}>
          <div style={{ padding: "14px 20px", borderBottom: "1.5px solid #EAF5D8", display: "flex", alignItems: "center", justifyContent: "space-between", background: "linear-gradient(135deg,#F8FCF4,#EAF5D8)", flexWrap: "wrap", gap: 10 }}>
            <div style={{ display: "flex", gap: 7, flexWrap: "wrap" }}>
              <span style={{ fontSize: 12, fontWeight: 700, padding: "4px 12px", borderRadius: 20, color: selType?.color, background: selType?.bg, border: "1px solid "+selType?.border }}>{selType?.label}</span>
              <span style={{ fontSize: 12, fontWeight: 600, padding: "4px 12px", borderRadius: 20, color: "#3A5A1A", background: "#EAF5D8", border: "1px solid #C8E8A0" }}>{tone}</span>
              <span style={{ fontSize: 12, fontWeight: 600, padding: "4px 12px", borderRadius: 20, color: "#3A5A1A", background: "#EAF5D8", border: "1px solid #C8E8A0" }}>{selLen?.name}</span>
            </div>
            <div style={{ display: "flex", gap: 7 }}>
              <button onClick={copyReply} style={{ padding: "6px 13px", fontSize: 12, borderRadius: 8, cursor: "pointer", border: "1.5px solid #C8E8A0", background: copied ? "#EAF5D8" : "#fff", color: copied ? "#3A7A10" : "#3A5A1A", fontWeight: 700, display: "flex", alignItems: "center", gap: 6, transition: "all 0.15s" }}>
                {copied ? <Check size={13} color="#3A7A10" /> : <Copy size={13} />}{copied ? "Copied!" : "Copy"}
              </button>
              <button onClick={onRegenerate} style={{ padding: "6px 13px", fontSize: 12, borderRadius: 8, cursor: "pointer", border: "1.5px solid #C8E8A0", background: "#fff", color: "#3A5A1A", fontWeight: 700, display: "flex", alignItems: "center", gap: 6, transition: "all 0.15s" }}>
                <RefreshCw size={13} />Regenerate
              </button>
              <button onClick={onClear} style={{ padding: "6px 13px", fontSize: 12, borderRadius: 8, cursor: "pointer", border: "1.5px solid #FCA5A5", background: "#FEE2E2", color: "#B91C1C", fontWeight: 700, display: "flex", alignItems: "center", gap: 6, transition: "all 0.15s" }}>
                <Trash2 size={13} />Clear All
              </button>
            </div>
          </div>
          <div style={{ padding: "24px 26px" }}>
            <pre style={{ whiteSpace: "pre-wrap", wordBreak: "break-word", fontSize: 14.5, lineHeight: 1.9, color: "#1E293B", fontFamily: "Georgia, Times New Roman, serif" }}>{reply}</pre>
          </div>
          <div style={{ padding: "11px 20px", borderTop: "1.5px solid #EAF5D8", display: "flex", justifyContent: "space-between", alignItems: "center", background: "#F8FCF4" }}>
            <span style={{ fontSize: 12, color: "#7A9A6A", fontWeight: 600 }}>{words} words · {reply.length} characters</span>
            <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
              <Zap size={11} color="#6DB82E" />
              <span style={{ fontSize: 12, color: "#7A9A6A", fontWeight: 600 }}>AIVONEX AI · Groq</span>
            </div>
          </div>
        </div>
      )}
    </main>
  )
}'''

files["src/App.jsx"] = '''import { useState } from "react"
import Header from "./components/Header"
import ConfigPanel from "./components/ConfigPanel"
import OutputPanel from "./components/OutputPanel"
import { generateReply } from "./api"

export default function App() {
  const [emailType, setEmailType] = useState("client")
  const [tone,      setTone]      = useState("Professional")
  const [length,    setLength]    = useState("standard")
  const [original,  setOriginal]  = useState("")
  const [context,   setContext]   = useState("")
  const [reply,     setReply]     = useState("")
  const [loading,   setLoading]   = useState(false)
  const [error,     setError]     = useState("")
  const [genCount,  setGenCount]  = useState(0)

  const handleGenerate = async () => {
    if (!original.trim()) { setError("Please paste the original email first."); return }
    setError(""); setLoading(true); setReply("")
    try {
      const { data } = await generateReply({
        email_type    : emailType,
        tone          : tone,
        length        : length,
        original_email: original.trim(),
        context       : context.trim() || undefined,
      })
      setReply(data.reply)
      setGenCount(c => c + 1)
    } catch (err) {
      setError(err?.response?.data?.detail || "Generation failed. Please try again.")
    } finally {
      setLoading(false)
    }
  }

  const handleClearAll = () => {
    setReply("")
    setOriginal("")
    setContext("")
    setError("")
  }

  return (
    <div style={{ display: "flex", flexDirection: "column", minHeight: "100vh" }}>
      <Header genCount={genCount} />
      <div style={{ display: "grid", gridTemplateColumns: "400px 1fr", flex: 1, overflow: "hidden" }}>
        <ConfigPanel
          emailType={emailType} setEmailType={setEmailType}
          tone={tone}           setTone={setTone}
          length={length}       setLength={setLength}
          original={original}   setOriginal={setOriginal}
          context={context}     setContext={setContext}
          loading={loading}     error={error} setError={setError}
          onGenerate={handleGenerate}
        />
        <OutputPanel
          reply={reply} loading={loading}
          emailType={emailType} tone={tone} length={length}
          onRegenerate={handleGenerate}
          onClear={handleClearAll}
        />
      </div>
    </div>
  )
}'''

for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✓ {path}")

print("\nAll files updated!")