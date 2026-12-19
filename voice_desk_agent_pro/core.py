"""VoiceDesk Agent Pro - original voice-command desktop assistant toolkit.

Concept inspired by public demos of screen-aware AI assistants; this is an
independent implementation. It plans tasks and requires human approval before
any external send. It does not secretly control a computer.
"""
from __future__ import annotations
import csv, json, re
from dataclasses import dataclass, field, asdict
from pathlib import Path

@dataclass
class Task:
    intent: str
    query: str
    steps: list = field(default_factory=list)
    needs_approval: bool = False
    risk: str = "low"

INTENTS = [
    ("search_people", r"(search|find|dhund|khoj).*(people|contact|person|directory)|directory.*search"),
    ("analyze_chart", r"(chart|stock|nifty|support|resistance|matching low)"),
    ("edit_video", r"(video|edit|silence|cut).*(video|silence|edit|cut)"),
    ("send_message", r"(mail|email|message|chat).*(send|bhej)|send.*(mail|message)"),
    ("research", r"(research|search|find).*(topic|news|market|web)"),
]

def parse_command(text: str) -> Task:
    t = text.strip().lower()
    intent = "general"
    for name, pat in INTENTS:
        if re.search(pat, t):
            intent = name; break
    plans = {
        "search_people": ["Load directory", "Match name/group", "Show top results"],
        "analyze_chart": ["Load price CSV", "Find swing lows/highs", "Mark support/resistance", "Summarize - not financial advice"],
        "edit_video": ["Detect silence with ffmpeg", "Build cut list", "Render only after approval"],
        "send_message": ["Draft message", "Show exact text", "WAIT for human approval", "Send via chosen app"],
        "research": ["Search sources", "Summarize with links", "Save notes"],
        "general": ["Understand goal", "Break into steps", "Ask approval for risky steps", "Execute + verify"],
    }
    needs = intent in ("send_message", "edit_video")
    return Task(intent, text, plans[intent], needs, "high" if intent=="send_message" else "medium" if needs else "low")

def plan_many(commands):
    return [asdict(parse_command(c)) for c in commands]

def search_people(rows, query):
    q = query.lower()
    scored=[]
    for r in rows:
        hay=" ".join(str(v).lower() for v in r.values())
        score=sum(1 for w in q.split() if w in hay)
        if score: scored.append((score,r))
    return [r for _,r in sorted(scored, key=lambda x:-x[0])]

def load_people(path):
    p=Path(path)
    if p.suffix==".json": return json.loads(p.read_text())
    with p.open(newline="") as f: return list(csv.DictReader(f))

def analyze_chart(prices):
    """Find swing lows/highs, support/resistance, matching lows. Research only."""
    if len(prices)<5: raise ValueError("need at least 5 prices")
    lows=[(i,prices[i]) for i in range(1,len(prices)-1) if prices[i]<=prices[i-1] and prices[i]<=prices[i+1]]
    highs=[(i,prices[i]) for i in range(1,len(prices)-1) if prices[i]>=prices[i-1] and prices[i]>=prices[i+1]]
    support=min(v for _,v in lows) if lows else min(prices)
    resistance=max(v for _,v in highs) if highs else max(prices)
    matching=[v for _,v in lows if abs(v-support)/support<0.01] if support else []
    return {"support":support,"resistance":resistance,"swing_lows":lows,"swing_highs":highs,
            "matching_lows":matching,"last":prices[-1],
            "note":"Research/education only, not financial advice."}

def silence_cut_plan(silences, duration, pad=0.15):
    """silences: [(start,end)] -> keep segments."""
    keep=[]; cur=0.0
    for s,e in sorted(silences):
        s=max(cur,s+pad); 
        if s>cur: keep.append((round(cur,2),round(s,2)))
        cur=max(cur,e-pad)
    if cur<duration: keep.append((round(cur,2),round(duration,2)))
    return {"keep":keep,"removed_seconds":round(duration-sum(b-a for a,b in keep),2)}

def parse_ffmpeg_silence(log):
    starts=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",log)]
    ends=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",log)]
    return list(zip(starts,ends))

class ApprovalGate:
    """No external send/render without explicit approval of exact payload."""
    def __init__(self): self.pending=None
    def propose(self, action, payload):
        self.pending={"action":action,"payload":payload,"approved":False}; return self.pending
    def approve(self, exact_payload):
        if not self.pending: raise ValueError("nothing pending")
        if exact_payload!=self.pending["payload"]: raise ValueError("payload changed - re-approve")
        self.pending["approved"]=True; return True
    def execute(self, fn):
        if not self.pending or not self.pending["approved"]:
            raise PermissionError("approval required before execution")
        result=fn(self.pending["payload"]); self.pending=None; return result

def draft_message(to, subject, body):
    return {"to":to,"subject":subject,"body":body,"status":"DRAFT - approval required"}
