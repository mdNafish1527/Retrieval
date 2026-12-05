import re, sys
p = "decisions.md"
sec, key, text = sys.argv[1], sys.argv[2], " ".join(sys.argv[3:])
labels = {"chose": "**I chose:**", "because": "**Because:**", "costs": "**What it costs:**"}
anchors = {"club": "## The club notice", "wrong": "The one(s) my final config", "owntest": "Which test I wrote"}
out, cur, done = [], None, False
for l in open(p, encoding="utf-8").read().split("\n"):
    m = re.match(r"## (D[1-4])\.", l)
    if m:
        cur = m.group(1)
    if sec == cur and key in labels and l.startswith(labels[key]) and not done:
        l, done = labels[key] + " " + text, True
    out.append(l)
    if sec in anchors and l.startswith(anchors[sec]) and not done:
        out += ["", text]
        done = True
open(p, "w", encoding="utf-8").write("\n".join(out))
print("written" if done else "NOT FOUND: check the section name")
