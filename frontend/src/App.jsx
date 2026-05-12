import { useState } from "react"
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
}