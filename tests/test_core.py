import sys; sys.path.insert(0,'.')
from voice_desk_agent_pro.core import *
def test_intents():
    assert parse_command("search people directory team").intent=="search_people"
    assert parse_command("analyze stock chart support").intent=="analyze_chart"
    assert parse_command("edit video cut silence").intent=="edit_video"
    t=parse_command("send mail to team"); assert t.intent=="send_message" and t.needs_approval
def test_people():
    rows=[{"name":"Demo","group":"Team"},{"name":"X","group":"Clients"}]
    assert search_people(rows,"team")[0]["name"]=="Demo"
def test_chart():
    r=analyze_chart([100,98,101,97,102,97.5,105]); assert r["support"]==97 and r["matching_lows"]
def test_silence():
    r=silence_cut_plan([(2,4)],10); assert r["keep"] and r["removed_seconds"]>0
def test_ffmpeg_parse():
    assert parse_ffmpeg_silence("silence_start: 1.5 silence_end: 3.0")==[(1.5,3.0)]
def test_gate():
    g=ApprovalGate(); g.propose("send","hello")
    try: g.execute(lambda x:x); assert False
    except PermissionError: pass
    g.approve("hello"); assert g.execute(lambda x:x.upper())=="HELLO"
def test_gate_payload_change():
    g=ApprovalGate(); g.propose("send","a")
    try: g.approve("b"); assert False
    except ValueError: pass
if __name__=="__main__":
    for n,f in list(globals().items()):
        if n.startswith("test_"): f(); print(n,"ok")
    print("ALL PASS")
