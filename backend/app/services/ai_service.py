from __future__ import annotations
from groq import AsyncGroq
from app.models.schemas import (
    GenerateRequest, GenerateResponse,
    EmailType, ReplyLength,
)
from app.utils.logger import log
from config import settings


TYPE_LABELS: dict[str, str] = {
    EmailType.client    : "Client Reply",
    EmailType.hr        : "HR and Recruitment",
    EmailType.sales     : "Sales Outreach",
    EmailType.complaint : "Complaint Response",
    EmailType.followup  : "Follow-Up",
    EmailType.intro     : "Introduction",
    EmailType.meeting   : "Meeting Request",
    EmailType.apology   : "Apology",
}

LENGTH_GUIDE: dict[str, dict] = {
    ReplyLength.brief    : {"label": "Brief",    "desc": "2 to 3 sentences only"},
    ReplyLength.standard : {"label": "Standard", "desc": "1 to 2 short paragraphs"},
    ReplyLength.detailed : {"label": "Detailed", "desc": "3 or more paragraphs"},
}

SYSTEM_PROMPT = """You are a world-class professional email communication expert writing on behalf of AIVONEX, a leading AI and Machine Learning solutions company based in Pakistan.

Your job:
- Write polished, contextually aware, human-sounding email replies
- Match the requested tone with precision
- Respect the requested length strictly
- Sound genuinely professional, never robotic or generic

Strict rules:
1. Output ONLY the email body, nothing else
2. Start with a proper salutation such as Dear [Name],
3. Sign off with: Best regards, then a new line, then [Your Name]
4. NEVER include Subject line, preamble, or any meta-text like Here is your reply
5. Use [Name] and [Your Name] as fill-in placeholders
6. If brief length is requested, be genuinely brief, 2 to 3 sentences maximum
7. Match professional register expected in B2B and corporate communications"""


def _build_prompt(req: GenerateRequest) -> str:
    type_label = TYPE_LABELS[req.email_type]
    len_cfg    = LENGTH_GUIDE[req.length]

    parts = [
        f"Email Type : {type_label}",
        f"Reply Tone : {req.tone}",
        f"Length     : {len_cfg['label']} ({len_cfg['desc']})",
    ]
    # if req.context:
    #     parts.append(f"Context    : {req.context}")
    if req.context:
     parts.append(f"MUST USE THIS IN REPLY - Important Context: {req.context}")
    parts += [
        "",
        "Original email to reply to:",
        "---",
        req.original_email,
        "---",
        "",
        "Write the reply now:",
    ]
    return "\n".join(parts)


class AIEmailService:
    def __init__(self) -> None:
        self._client = AsyncGroq(api_key=settings.GROQ_API_KEY)

    async def generate_reply(self, req: GenerateRequest) -> GenerateResponse:
        log.info(
            f"Generating reply via Groq -> type={req.email_type.value} | "
            f"tone={req.tone.value} | length={req.length.value}"
        )

        completion = await self._client.chat.completions.create(
            model      = settings.MODEL_ID,
            max_tokens = settings.MAX_TOKENS,
            messages   = [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user",   "content": _build_prompt(req)},
            ],
        )

        reply_text = completion.choices[0].message.content.strip()
        word_count = len(reply_text.split())

        log.info(f"Reply ready -> {word_count} words, {len(reply_text)} chars")

        return GenerateResponse(
            success    = True,
            reply      = reply_text,
            email_type = req.email_type.value,
            tone       = req.tone.value,
            length     = req.length.value,
            word_count = word_count,
            char_count = len(reply_text),
            model_used = settings.MODEL_ID,
        )

    async def generate_batch(
        self, requests: list[GenerateRequest]
    ) -> tuple[list[GenerateResponse], int]:
        results, failed = [], 0
        for req in requests:
            try:
                results.append(await self.generate_reply(req))
            except Exception as exc:
                log.error(f"Batch item failed: {exc}")
                failed += 1
                results.append(
                    GenerateResponse(
                        success    = False,
                        reply      = "",
                        email_type = req.email_type.value,
                        tone       = req.tone.value,
                        length     = req.length.value,
                        word_count = 0,
                        char_count = 0,
                        model_used = settings.MODEL_ID,
                    )
                )
        return results, failed


ai_service = AIEmailService()
