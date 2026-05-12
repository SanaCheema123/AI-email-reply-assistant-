export default function Header({ genCount }) {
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
}