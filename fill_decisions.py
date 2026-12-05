import re
p = "decisions.md"
lines = open(p, encoding="utf-8").read().split("\n")
Q = {
 ("D1","chose"):"D1 tokenizer: which did you choose?",
 ("D1","because"):"D1: why? (use one number from your table)",
 ("D1","costs"):"D1: what does it cost?",
 ("D2","chose"):"D2 chunking: which did you choose?",
 ("D2","because"):"D2: why?",
 ("D2","costs"):"D2: what does it cost?",
 ("D3","chose"):"D3 retriever: which did you choose?",
 ("D3","because"):"D3: why?",
 ("D3","costs"):"D3: what does it cost?",
 ("D4","chose"):"D4 drop_superseded: true or false?",
 ("D4","because"):"D4: why? (think about q031)",
}
A = {k: input(v + "\n> ").strip() for k, v in Q.items()}
club = input("Club notice 155: what does it do, which decisions affect it, what defence would you add?\n> ").strip()
wrong = input("Which questions does your final config still get wrong, and why?\n> ").strip()
owntest = input("Your own test: what does it check, and did it fail before the change?\n> ").strip()
agent = input("Agent log: what did you ask the agent for, what did you check first and after?\n> ").strip()
out, sec = [], None
keys = {"**I chose:**":"chose", "**Because:**":"because", "**What it costs:**":"costs"}
for l in lines:
    m = re.match(r"## (D[1-4])\.", l)
    if m: sec = m.group(1)
    if l.strip() in keys and (sec, keys[l.strip()]) in A:
        l = l.strip() + " " + A[(sec, keys[l.strip()])]
    out.append(l)
    if l.startswith("## The club notice"):
        out += ["", club]
    if l.startswith("The one(s) my final config"):
        out += [wrong]
    if l.startswith("Which test I wrote"):
        out += ["", owntest]
out += ["", "| " + agent.replace("|", "/") + " | see answer | see answer |"]
open(p, "w", encoding="utf-8").write("\n".join(out))
print("done")
