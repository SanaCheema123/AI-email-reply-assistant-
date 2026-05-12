import axios from "axios"
const api = axios.create({
  baseURL: "/api/v1/email",
  headers: { "Content-Type": "application/json" },
  timeout: 30000,
})
export const generateReply = (payload) => api.post("/generate", payload)
export const getHistory    = (limit = 10) => api.get("/history?limit=" + limit)
export const getOptions    = () => api.get("/options")
export const clearHistory  = () => api.delete("/history")