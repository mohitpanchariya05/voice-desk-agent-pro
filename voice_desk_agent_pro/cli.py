import argparse, json
from .core import parse_command, plan_many, analyze_chart, silence_cut_plan, search_people, load_people
def main():
    p=argparse.ArgumentParser(prog="voice-desk-agent-pro")
    sub=p.add_subparsers(dest="cmd", required=True)
    a=sub.add_parser("plan"); a.add_argument("command", nargs="+")
    b=sub.add_parser("chart"); b.add_argument("prices", help="comma prices")
    c=sub.add_parser("people"); c.add_argument("file"); c.add_argument("query", nargs="+")
    d=sub.add_parser("demo")
    args=p.parse_args()
    if args.cmd=="plan": print(json.dumps(parse_command(" ".join(args.command)).__dict__, indent=2))
    elif args.cmd=="chart": print(json.dumps(analyze_chart([float(x) for x in args.prices.split(",")]), indent=2, default=str))
    elif args.cmd=="people": print(json.dumps(search_people(load_people(args.file)," ".join(args.query)), indent=2))
    elif args.cmd=="demo":
        print(json.dumps(plan_many([
            "Search people in directory for team clients",
            "Analyze stock chart support matching lows",
            "Edit video cut silence",
            "Send mail edit is ready"]), indent=2))
        print(json.dumps(analyze_chart([100,98,101,97,102,97.5,105,103]), indent=2, default=str))
        print(silence_cut_plan([(2,4),(8,9.5)],12))
if __name__=="__main__": main()
