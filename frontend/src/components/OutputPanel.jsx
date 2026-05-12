import { useState } from "react"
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
        <p style={{ fontSize: 13, color: "#5A8A3A", marginTop: 6, fontWeight: 500 }}>Created by AIVONEX</p>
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
              <span style={{ fontSize: 12, color: "#7A9A6A", fontWeight: 600 }}>AIVONEX AI </span>
            </div>
          </div>
        </div>
      )}
    </main>
  )
}