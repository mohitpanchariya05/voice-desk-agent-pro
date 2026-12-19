# VoiceDesk Agent Pro 🎙️🤖

**Bol ke kaam karwao — lekin approval tumhare haath me.**

An original, open-source voice-command desktop assistant toolkit by **Mohit Panchariya / Vector Insight Global**. Inspired by the public wave of screen-aware AI assistants (people are calling them "real-life Jarvis"), this is an **independent implementation** — no copied code, no takedown bait, pure Python stdlib, zero dependencies.

## Why this exists
New AI assistants promise: *"bas bolo, PC khud chala lega."* Powerful — but risky if an agent sends mail or edits files without asking. VoiceDesk Agent Pro keeps the magic and adds the guardrail: **plan first, approve exact payload, then execute.**

## Features
- 🗣️ **Command parser** — Hinglish/English intents: people search, chart analysis, video edit, send message, research
- 👥 **People directory search** — CSV/JSON, ranked matching
- 📈 **Chart analyzer** — swing lows/highs, support/resistance, matching lows (research only, not financial advice)
- 🎬 **Video silence-cut planner** — parses ffmpeg `silencedetect` logs into keep-segments
- ✉️ **Message drafting** — draft-only by default
- 🛡️ **ApprovalGate** — nothing external executes until a human approves the *exact* payload; changed payload = re-approve
- 🖥️ **CLI** — `plan | chart | people | demo`

## Quick start
```bash
python3 -m voice_desk_agent_pro demo
python3 -m voice_desk_agent_pro plan "send mail edit is ready"
python3 -m voice_desk_agent_pro chart 100,98,101,97,102,97.5,105
python3 -m voice_desk_agent_pro people examples/people.csv team
python3 tests/test_core.py   # 7 tests
```

## Demo output
One voice command → 4 planned tasks (directory search, chart support at 97 with matching lows, silence-cut plan removing 2.9s, mail draft waiting for approval).

## Safety by design
- No secret screen control, no auto-send, no credential handling
- Risk levels per intent; sends = high risk + approval
- Chart output labelled research/education only

## Roadmap
- [ ] Speech-to-text adapter (Whisper/local)
- [ ] Screenshot context + OCR adapter
- [ ] App adapters (mail/calendar) behind ApprovalGate
- [ ] Hindi voice pack

## Author
Mohit Panchariya — Vector Insight Global (vectorinsightglobal.com) · AI agents, GEO & AI visibility.
MIT License.
