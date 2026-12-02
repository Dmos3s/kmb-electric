#!/usr/bin/env python3
"""Turn the Careers page on or off without regenerating the rest of the site.

Edit tools/hiring.json, then run from the repo root:  python3 tools/hiring.py

tools/hiring.json
  {
    "intro": "",        optional sentence from Kyle shown under the heading
    "apply": "",        optional "how to apply" line; default is text or call Kyle
    "roles": [
      {"title": "Journeyman Electrician", "type": "Full time",
       "summary": "One or two plain sentences about the job.",
       "requirements": ["Colorado Journeyman or Residential Wireman license"],
       "pay": ""}       leave pay empty unless Kyle or Melissa stated it
    ]
  }

With one or more roles this writes careers.html (with job posting data for Google), adds a
Careers link to the footer of every page, and lists /careers in sitemap.xml. With an empty
"roles" list it removes all three. Facts only: never invent a role, a requirement or pay.
"""
import datetime, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
os.chdir(ROOT)
CFG = os.path.join(HERE, "hiring.json")

cfg = json.load(open(CFG))
roles = cfg.get("roles") or []
today = datetime.date.today().isoformat()
changed = False
for r in roles:
    assert r.get("title"), "every role needs a title"
    if not r.get("posted"):
        r["posted"] = today
        changed = True
if changed:
    open(CFG, "w").write(json.dumps(cfg, indent=2) + "\n")

sys.path.insert(0, HERE)
import gen_pages  # reads hiring.json at import, so it sees the roles above

LI = '          <li><a href="/careers">Careers</a></li>\n'
ANCHOR = re.compile(r'(          <li><a href="/projects">Projects</a></li>\n)(          <li><a href="/careers">Careers</a></li>\n)?')

if roles:
    html = gen_pages.careers_page()
    assert not re.search("[\u2013\u2014]", html), "dash in careers page"
    open("careers.html", "w").write(html)
    print("wrote careers.html with", len(roles), "role(s)")
elif os.path.exists("careers.html"):
    os.remove("careers.html")
    print("removed careers.html")

for f in sorted(glob.glob("*.html")):
    s = open(f).read()
    if not ANCHOR.search(s):
        continue
    new = ANCHOR.sub(lambda m: m.group(1) + (LI if roles else ""), s, count=1)
    if new != s:
        open(f, "w").write(new)
        print(("added" if roles else "removed"), "Careers link:", f)

print("sitemap urls:", gen_pages.write_sitemap())
print("hiring is", "ON" if roles else "OFF")
