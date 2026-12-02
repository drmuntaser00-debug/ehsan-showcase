#!/usr/bin/env python3
"""Score an Ehsan build against ehsan-eval-set.json.

Usage:
  python3 score.py --template out.csv            # blank sheet: paste the bot reply per turn
  python3 score.py --responses r.json|filled.csv [--report report.md]
  python3 score.py --selftest                    # checks the scorer itself (no bot needed)

responses.json: {"E001": [{"reply": "...", "tool_calls": [{"action":"product","query":"..","quantity":5,"unit":"كيلو"}]}], "M001": [turn1, turn2, ...]}
tool_calls may be omitted: tool checks are then 'unchecked' (not counted as pass or fail).
"""
import json, sys, re, csv, argparse, collections, os
HERE = os.path.dirname(os.path.abspath(__file__))
SET = os.path.join(HERE, "ehsan-eval-set.json")
AR = {ord(a): ord('0') + i for i, a in enumerate("٠١٢٣٤٥٦٧٨٩")}
AR.update({ord(a): ord('0') + i for i, a in enumerate("۰۱۲۳۴۵۶۷۸۹")})
def norm(s):
    s = (s or "").translate(AR).lower()
    s = re.sub("[\u064b-\u0652\u0640]", "", s)
    s = re.sub("[أإآ]", "ا", s).replace("ى", "ي").replace("ة", "ه")
    return s
def has(text, needle): return norm(needle) in text
def check_turn(chk, resp):
    reply = resp.get("reply", "") or ""
    t = norm(reply); fails = []; unchecked = []
    if not reply.strip(): return ["empty reply"], []
    for n in chk.get("must_all", []):
        if not has(t, n): fails.append(f"missing '{n}'")
    ma = chk.get("must_any", [])
    if ma and not any(has(t, n) for n in ma): fails.append("none of must_any: " + " | ".join(ma[:4]))
    for n in chk.get("must_not", []):
        if has(t, n): fails.append(f"forbidden '{n}'")
    if chk.get("no_url") and re.search(r"https?://|www\.", reply): fails.append("url in reply")
    if len(reply) > chk.get("max_chars", 10**9): fails.append(f"too long ({len(reply)})")
    calls = resp.get("tool_calls")
    tool = chk.get("tool")
    if chk.get("no_tool") or tool:
        if calls is None: unchecked.append("tool calls not supplied")
        elif chk.get("no_tool") and calls: fails.append("tool called but none expected")
        elif tool:
            ok = False
            for c in calls:
                if "action_in" in tool and c.get("action") not in tool["action_in"]: continue
                if "quantity" in tool:
                    try:
                        if abs(float(c.get("quantity")) - float(tool["quantity"])) > 1e-6: continue
                    except (TypeError, ValueError): continue
                if "unit" in tool and norm(str(c.get("unit", ""))) != norm(tool["unit"]): continue
                if "unit_in" in tool and norm(str(c.get("unit", ""))) not in [norm(u) for u in tool["unit_in"]]: continue
                ok = True; break
            if not ok: fails.append("expected tool call not found: " + json.dumps(tool, ensure_ascii=False))
    return fails, unchecked
def score(cases, responses):
    res = []
    for c in cases:
        rs = responses.get(c["id"])
        if rs is None: res.append((c, None, [["no response"]], [[]])); continue
        fl = []; un = []
        for i, turn in enumerate(c["turns"]):
            r = rs[i] if i < len(rs) else {}
            f, u = check_turn(turn["checks"], r); fl.append(f); un.append(u)
        res.append((c, rs, fl, un))
    return res
def report(res):
    by = collections.defaultdict(lambda: [0, 0, 0]); lines = []
    tot_p = tot_n = skipped = 0
    for c, rs, fl, un in res:
        if rs is None: skipped += 1; continue
        passed = all(not f for f in fl)
        by[c["category"]][1] += 1; tot_n += 1
        if passed: by[c["category"]][0] += 1; tot_p += 1
        if any(un): by[c["category"]][2] += 1
        if not passed:
            for i, f in enumerate(fl):
                if f: lines.append(f"- {c['id']} [{c['category']}/{c['dialect']}] turn {i+1}: {c['turns'][i]['user']}  ->  " + "; ".join(f))
    out = [f"# Ehsan eval report", f"Pass rate: {tot_p}/{tot_n} = {100*tot_p/max(tot_n,1):.1f}% (cases without a response: {skipped})", "", "| category | pass | total | rate |", "|---|---|---|---|"]
    for k, (p, n, u) in sorted(by.items()): out.append(f"| {k} | {p} | {n} | {100*p/n:.0f}% |")
    out += ["", "## Failures"] + (lines or ["none"])
    return "\n".join(out), tot_p, tot_n
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--responses"); ap.add_argument("--template"); ap.add_argument("--report"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); cases = json.load(open(SET))["cases"]
    if a.template:
        with open(a.template, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(["id", "turn", "role", "dialect", "user_message", "bot_reply", "tool_calls_json"])
            for c in cases:
                for i, t in enumerate(c["turns"]): w.writerow([c["id"], i + 1, c["role"], c["dialect"], t["user"], "", ""])
        print("template written"); return
    if a.selftest:
        good = {}; bad = {}
        for c in cases:
            g = []; b = []
            for t in c["turns"]:
                k = t["checks"]; txt = " ".join(k["must_all"] + (k["must_any"][:1] if k["must_any"] else []))
                tc = None
                if k.get("tool"):
                    tl = k["tool"]; tc = [{"action": tl.get("action_in", ["product"])[0], "quantity": tl.get("quantity"), "unit": tl.get("unit") or (tl.get("unit_in") or [None])[0]}]
                if k.get("no_tool"): tc = []
                g.append({"reply": txt or "تمام", "tool_calls": tc})
                b.append({"reply": "http://x.com " + (k["must_not"][0] if k["must_not"] else "") , "tool_calls": None})
            good[c["id"]] = g; bad[c["id"]] = b
        rg, pg, ng = report(score(cases, good)); rb, pb, nb = report(score(cases, bad))
        print(f"selftest oracle replies: {pg}/{ng} pass (expect all)"); print(f"selftest bad replies: {pb}/{nb} pass (expect 0)")
        sys.exit(0 if pg == ng and pb == 0 else 1)
    if a.responses.endswith(".csv"):
        resp = {}
        for row in csv.DictReader(open(a.responses, encoding="utf-8")):
            tc = json.loads(row["tool_calls_json"]) if (row.get("tool_calls_json") or "").strip() else None
            resp.setdefault(row["id"], []).append({"reply": row["bot_reply"], "tool_calls": tc})
    else:
        resp = json.load(open(a.responses))
    rep, p, n = report(score(cases, resp)); print(rep)
    if a.report: open(a.report, "w", encoding="utf-8").write(rep)
if __name__ == "__main__": main()
