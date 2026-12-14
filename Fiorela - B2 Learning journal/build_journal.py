# -*- coding: utf-8 -*-
"""Build Fio's B2 Journal.html from journal_data.py + the word-family notebook + progress.xlsx.
Run:  python -X utf8 build_journal.py
"""
import html, re, sys, datetime
sys.dont_write_bytecode = True  # keep the folder clean (no __pycache__)
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import journal_data as D  # noqa: E402
from openpyxl import load_workbook  # noqa: E402

OUT = HERE / "Fio's B2 Journal.html"


# ------------------------------------------------------------------ helpers
def md(t):
    t = html.escape(t or "", quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"~~(.+?)~~", r'<span class="w">\1</span>', t)
    t = re.sub(r"\+\+(.+?)\+\+", r'<span class="r">\1</span>', t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    return t


def badge(text, kind):
    return f'<span class="badge {kind}">{md(text)}</span>'


HW_LABEL = {"done": "Done", "pend": "To do", "check": "To check in class"}


def word_families():
    ws = load_workbook(ROOT / "4 - Vocabulary" / "Word families - my notebook.xlsx", data_only=True)["Word families"]
    fams = []
    for r in ws.iter_rows(min_row=5, values_only=True):
        if not r[0] or not any(r[1:7]):
            continue
        verb, noun, person, adj, neg, adv, es, ex, ses = r[1:10]
        parts = []
        for lab, v in (("verb", verb), ("noun", noun), ("person", person), ("adj", adj), ("negative", neg), ("adv", adv)):
            if v:
                parts.append((lab, str(v)))
        fams.append(dict(parts=parts, es=es or "", ex=ex or "", ses=ses or ""))
    return fams


def scores():
    ws = load_workbook(ROOT / "progress.xlsx", data_only=True)["Progress"]
    rows = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        date, paper, task, raw, mx = r[:5]
        if not paper:
            continue
        task = re.sub(r"\s*\(.*?\)", "", str(task or "")).strip()   # drop teacher details in brackets
        rows.append(dict(date=date, paper=paper, task=task, raw=raw, max=mx))
    rows.sort(key=lambda x: x["date"] or datetime.datetime.min)
    return rows


def fmt_date(d):
    return d.strftime("%-d %b") if hasattr(d, "strftime") and sys.platform != "win32" else (
        f"{d.day} {d.strftime('%b')}" if hasattr(d, "strftime") else str(d or ""))


# ------------------------------------------------------------------ sections
def recap_card(c, open_=False):
    st = {"done": badge("Done in class", "done"),
          "partly": badge("Part of it done", "done") + badge("Some parts still to do", "pend"),
          "next": badge("Next class", "pend")}[c["status"]]
    h = [f'<details class="card recap"{" open" if open_ else ""} id="class{c["num"]}">',
         f'<summary><div class="num">{c["num"]}</div><div class="t"><b>{md(c["title"])}</b>'
         f'<span>Class {c["num"]} · {md(c["date"])}</span></div><div class="chev">›</div></summary>',
         f"<p>{st}</p>"]
    if c.get("learned"):
        h.append("<h3>What we learned</h3><ul>" + "".join(f"<li><b>{md(a)}</b>: {md(b)}</li>" for a, b in c["learned"]) + "</ul>")
    if c.get("vocab"):
        h.append("<h3>Key vocabulary</h3><div>" + "".join(f'<span class="chip">{md(v)}</span>' for v in c["vocab"]) + "</div>")
    if c.get("grammar"):
        h.append("<h3>Grammar</h3><ul>" + "".join(f"<li>{md(g)}</li>" for g in c["grammar"]) + "</ul>")
    if c.get("examples"):
        h.append("<h3>Examples</h3>" + "".join(f'<div class="ex">{md(e)}</div>' for e in c["examples"]))
    if c.get("mistakes"):
        h.append("<h3>Your mistakes → correct</h3>" + "".join(
            f'<div class="fix"><span>{md(w)}</span><span>{md(r)}</span><span class="why">{md(y)}</span></div>'
            for w, r, y in c["mistakes"]))
    for t in c.get("tips", []):
        h.append(f'<div class="tipbox"><b>Pamela\'s tip:</b> {md(t)}</div>')
    if c.get("practice"):
        h.append("<h3>Practice</h3><ul>" + "".join(f"<li>{md(p)}</li>" for p in c["practice"]) + "</ul>")
    if c.get("pending"):
        h.append("<h3>Still to do</h3><ul>" + "".join(f"<li>{badge('To do', 'pend')} {md(p)}</li>" for p in c["pending"]) + "</ul>")
    if c.get("homework"):
        h.append("<h3>Homework</h3><ul>" + "".join(
            f"<li>{badge(HW_LABEL[s], 'done' if s == 'done' else 'pend')} {md(t)}</li>" for t, s in c["homework"]) + "</ul>")
    h.append("</details>")
    return "\n".join(h)


def sec_recaps():
    out = ['<h2 id="recaps">Class recaps</h2>',
           '<p class="legend">One card per class · 5-minute review · newest first. Tap a card to open it.</p>']
    n = D.NEXT_CLASS
    if n:
        out.append(f'<div class="card next"><div class="nexthead"><div class="num">{n["num"]}</div><div class="t">'
                   f'<b>Next class · {md(n["title"])}</b><span>Class {n["num"]} · {md(n["date"])} · planned</span></div></div>'
                   + "<ul>" + "".join(f"<li>{md(i)}</li>" for i in n["items"]) + "</ul>"
                   + '<p class="soon">The full recap appears here after the class.</p></div>')
    recs = sorted(D.RECAPS, key=lambda c: -c["num"])
    for i, c in enumerate(recs):
        out.append(recap_card(c, open_=(i == 0)))
    return "\n".join(out)


def sec_mistakes():
    ms = sorted(D.MISTAKES, key=lambda m: -m["times"])
    out = ['<h2 id="mistakes">My mistakes</h2>',
           '<p class="legend">Test yourself: read the mistake, say the correct version, then tap to check. '
           'Most frequent first (×2 = we have seen it twice).</p>']
    for m in ms:
        out.append(
            '<details class="card mist"><summary>'
            f'<span class="times">×{m["times"]}</span><span class="w">{md(m["w"])}</span><span class="chev">›</span></summary>'
            f'<div class="fix"><span class="r">✔ {md(m["r"])}</span><span class="why">{md(m["why"])}</span></div>'
            + (f'<p><b>Better expression:</b> <i>{md(m["better"])}</i></p>' if m.get("better") else "")
            + (f'<p><b>Practise:</b> {md(m["practice"])}</p>' if m.get("practice") else "")
            + "</details>")
    return "\n".join(out)


def sec_vocab(fams):
    out = ['<h2 id="vocab">Vocabulary</h2>',
           f'<details class="card"><summary><div class="num">{len(fams)}</div><div class="t"><b>Word families</b>'
           '<span>from your notebook · verb → noun → adjective → adverb</span></div><div class="chev">›</div></summary>']
    for f in fams:
        chain = " · ".join(f'<span class="wf"><small>{lab}</small>{md(v)}</span>' for lab, v in f["parts"])
        out.append(f'<div class="fam"><div>{chain}</div><div class="why">{md(f["es"])}</div>'
                   f'<div class="ex">{md(f["ex"])}</div></div>')
    out.append('<div class="tipbox"><b>Pamela\'s tip:</b> -ed = how I feel (<i>I\'m tired</i>) · -ing = the thing (<i>a tiring day</i>).</div></details>')
    out.append("<h3 class='sub'>Words by exam topic</h3>")
    for topic, words in D.TOPICS.items():
        out.append(f'<details class="card"><summary><div class="t"><b>{md(topic)}</b><span>'
                   f'{len(words) or "no"} word{"s" if len(words) != 1 else ""} from class</span></div><div class="chev">›</div></summary>')
        if not words:
            out.append(f'<p class="soon">Nothing from class yet. {badge("Recommended", "tip")} the B2 flashcards for this topic.</p>')
        else:
            out.append('<table class="voc"><tr><th>English</th><th>Spanish</th><th>Example · collocations</th></tr>' + "".join(
                f'<tr><td><b>{md(e)}</b></td><td>{md(s)}</td><td><i>{md(x)}</i>'
                + (f'<br><span class="why">{md(c)}</span>' if c else "") + "</td></tr>" for e, s, x, c in words) + "</table>")
        out.append("</details>")
    return "\n".join(out)


def sec_uoe():
    out = ['<h2 id="uoe">Grammar &amp; Use of English</h2>', "<h3 class='sub'>Grammar we've studied</h3>"]
    for t, cls, rule, ex in D.GRAMMAR:
        out.append(f'<div class="card g"><p><b>{md(t)}</b> {badge(cls, "done")}</p><p>{md(rule)}</p><div class="ex">{md(ex)}</div></div>')
    for t, cls, rule in D.GRAMMAR_NEXT:
        out.append(f'<div class="card g"><p><b>{md(t)}</b> {badge(cls + " · planned", "pend")}</p><p>{md(rule)}</p></div>')
    out.append("<h3 class='sub'>Use of English: the 4 parts</h3>")
    for t, st, what, tip in D.UOE:
        out.append(f'<div class="card"><p><b>{md(t)}</b> {badge("Practised" if st == "done" else "Not studied yet", st)}</p>'
                   f'<p class="why">{md(what)}</p>' + (f'<div class="tipbox"><b>Strategy:</b> {md(tip)}</div>' if tip else "") + "</div>")
    return "\n".join(out)


def sec_speaking():
    out = ['<h2 id="speaking">Speaking</h2>']
    for s in D.SPEAKING:
        open_ = s["part"] == "P2"
        out.append(f'<details class="card"{" open" if open_ else ""}><summary><div class="num">{s["part"]}</div><div class="t">'
                   f'<b>{md(s["title"])}</b><span>{md(s["sub"])}</span></div><div class="chev">›</div></summary>'
                   f'<p>{badge(s["status_text"], s["status"])}</p>')
        if s["todo"]:
            out.append("<h3>What to do</h3><ul>" + "".join(f"<li>{md(x)}</li>" for x in s["todo"]) + "</ul>")
        if s["language"]:
            out.append("<h3>Useful language</h3><div>" + "".join(f'<span class="chip">{md(x)}</span>' for x in s["language"]) + "</div>")
        if s["model"]:
            out.append(f'<h3>Model answer</h3><div class="ex">{md(s["model"])}</div>')
        if s.get("practice"):
            out.append(f'<h3>Practice</h3><p>{md(s["practice"])}</p>')
        if s["todo"]:
            out.append("<h3>My feedback</h3>")
            if s["feedback"]:
                out.append("<ul>" + "".join(f"<li><b>{md(a)}:</b> {md(b)}</li>" for a, b in s["feedback"]) + "</ul>")
            else:
                out.append('<p class="soon">Your teacher\'s feedback appears here after your first try.</p>')
        if not s["todo"]:
            out.append('<p class="soon">Coming soon: strategies, useful language and a model answer.</p>')
        out.append("</details>")
    out.append('<div class="card"><p><b>Don\'t know the word? Describe it!</b> '
               + badge("Class 4 slides", "pend") + "</p><div>"
               + "".join(f'<span class="chip">{md(x)}</span>' for x in D.PARAPHRASE)
               + '</div><div class="tipbox"><b>Pamela\'s tip:</b> never stop and never change to Spanish: '
                 'in the exam, describing the idea is GOOD.</div></div>')
    return "\n".join(out)


def sec_writing():
    w = D.WRITING_DONE
    out = ['<h2 id="writing">Writing</h2>',
           f'<div class="card"><p><b>{md(w["title"])}</b> {badge("Done", "done")}</p><p class="why">{md(w["note"])}</p>'
           + "".join(f'<div class="row"><span>{md(a)}</span><b>{md(b)}</b></div>' for a, b in w["scores"])
           + "<h3>Still to fix</h3><ul>" + "".join(f"<li>{md(x)}</li>" for x in w["still"]) + "</ul></div>",
           "<h3 class='sub'>The 4 marks an examiner gives</h3><div class='card'>"
           + "".join(f'<p><b>{md(a)}</b> · {md(b)}</p>' for a, b in D.WRITING_CRITERIA) + "</div>",
           "<h3 class='sub'>Exam tasks</h3>"]
    for t, part, what, struct in D.WRITING_TYPES:
        out.append(f'<details class="card"><summary><div class="t"><b>{md(t)}</b><span>{md(part)}</span></div>'
                   f'<div class="chev">›</div></summary><p>{badge("Not studied yet", "pend")}</p><p>{md(what)}</p>'
                   f'<p><b>Structure:</b> {md(struct)}</p><p class="soon">Language, linkers and your feedback appear here when we study it.</p></details>')
    return "\n".join(out)


def sec_materials():
    out = ['<h2 id="materials">Class materials</h2>',
           '<p class="why">Your worksheets and Kahoots for each class. Tap to open; the PDFs also work on your tablet without internet once downloaded.</p>']
    for m in D.MATERIALS:
        links = [f'<li>📄 <a href="materials/{html.escape(f)}" target="_blank" rel="noopener">{md(t)}</a></li>' for t, f in m["files"]]
        if m.get("kahoot"):
            links.append(f'<li>🎮 <a href="{html.escape(m["kahoot"])}" target="_blank" rel="noopener">Kahoot · practise again</a></li>')
        body = "<ul>" + "".join(links) + "</ul>" if links else '<p class="why">Everything for this class is in its recap.</p>'
        out.append(f'<div class="card"><h3 class="sub">{md(m["cls"])} · {md(m["topic"])}</h3>{body}</div>')
    return "\n".join(out)


def sec_homework():
    out = ['<h2 id="homework">Homework &amp; self-study</h2><div class="card">']
    for cls, task, st, note in D.HOMEWORK:
        chk = " checked" if st == "done" else ""
        key = re.sub(r"\W+", "", (cls + task))[:40]
        out.append(f'<label class="hw"><input type="checkbox" data-k="{key}"{chk}><span>{md(task)}'
                   f'<br><span class="why">{md(cls)}{" · " + md(note) if note else ""}</span></span></label>')
    out.append('</div><h3 class="sub">Self-study ideas</h3><div class="card"><ul>'
               + "".join(f"<li>{md(x)}</li>" for x in D.SELF_STUDY) + "</ul></div>")
    return "\n".join(out)


def sec_progress(rows):
    out = ['<h2 id="progress">Progress</h2><div class="card">']
    for r in rows:
        if r["raw"] is None or not r["max"]:
            continue
        pct = round(100 * r["raw"] / r["max"])
        out.append(f'<div class="row"><span>{md(str(r["paper"]))} · {md(r["task"])}<br><span class="why">{fmt_date(r["date"])}</span></span>'
                   f'<b>{r["raw"]} / {r["max"]}</b></div><div class="bar"><i style="width:{max(pct, 3)}%"></i></div>')
    out.append('<p class="legend">These are practice scores, not exam results. Mock exams will appear here too.</p></div>')
    out.append('<div class="card two"><div><h3>Strengths</h3><ul>' + "".join(f"<li>{md(x)}</li>" for x in D.STRENGTHS)
               + '</ul></div><div><h3>To improve</h3><ul>' + "".join(f"<li>{md(x)}</li>" for x in D.TO_IMPROVE) + "</ul></div></div>")
    return "\n".join(out)


CSS = """
:root{--sage:#7F9172;--sage-d:#56664B;--sage-l:#DDE5D3;--beige:#F5F0E6;--beige-d:#E8DFCC;--ink:#2E3A2B;--muted:#6E7867;--white:#FFFFFF;--coral:#C8695B;--amber:#C99A3E}
*{box-sizing:border-box}
html{scroll-padding-top:60px}
body{margin:0;background:var(--beige);color:var(--ink);font:16px/1.55 -apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
header{background:var(--sage-d);color:var(--white);padding:22px 18px 16px}
header .in{max-width:760px;margin:0 auto}
header h1{font:600 26px/1.15 Georgia,"Times New Roman",serif;margin:0 0 4px}
header p{margin:0;color:var(--sage-l);font-size:14px}
nav{position:sticky;top:0;z-index:5;background:var(--beige);border-bottom:1px solid var(--beige-d);overflow-x:auto;white-space:nowrap;padding:10px 12px;scrollbar-width:none}
nav a{display:inline-block;margin-right:6px;padding:6px 12px;border-radius:999px;background:var(--white);color:var(--sage-d);text-decoration:none;font-size:14px;border:1px solid var(--beige-d)}
nav a.on{background:var(--sage);color:var(--white);border-color:var(--sage)}
main{max-width:760px;margin:0 auto;padding:12px 14px 60px}
h2{font:600 22px/1.2 Georgia,serif;margin:30px 0 8px;color:var(--sage-d)}
h3{font-size:13px;margin:14px 0 6px;color:var(--sage-d);text-transform:uppercase;letter-spacing:.05em}
h3.sub{margin:20px 0 4px}
.card{background:var(--white);border-radius:14px;padding:14px 16px;margin:10px 0;box-shadow:0 1px 2px rgba(46,58,43,.08)}
.card p{margin:6px 0}
details.card>summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:10px}
details.card>summary::-webkit-details-marker{display:none}
.num{flex:none;width:40px;height:40px;border-radius:10px;background:var(--sage-l);color:var(--sage-d);display:grid;place-items:center;font:700 15px Georgia,serif}
.t{flex:1;min-width:0}
.t b{display:block;font-size:16px;line-height:1.3}
.t span{font-size:13px;color:var(--muted)}
.chev{color:var(--muted);transition:transform .2s;font-size:20px}
details[open]>summary .chev{transform:rotate(90deg)}
.next{border:2px dashed var(--amber);background:#FFFCF5}
.nexthead{display:flex;gap:10px;align-items:center}
.next .num{background:#F3E6C8;color:#7A5A16}
.badge{display:inline-block;font-size:12px;font-weight:600;padding:2px 9px;border-radius:999px;margin:2px 4px 2px 0;font-style:normal}
.done{background:var(--sage-l);color:var(--sage-d)}
.pend{background:#F3E6C8;color:#7A5A16}
.tip{background:#F4DCD7;color:#8A3E33}
ul{margin:6px 0 6px 18px;padding:0}
li{margin:4px 0}
.ex{background:var(--beige);border-left:3px solid var(--sage);padding:8px 10px;border-radius:6px;margin:6px 0;font-style:italic}
.fix{display:grid;gap:3px;margin:8px 0;padding:10px;border-radius:10px;background:var(--beige)}
.w{color:var(--coral);text-decoration:line-through;text-decoration-thickness:1px}
.r{color:var(--sage-d);font-weight:600}
.why{font-size:14px;color:var(--muted)}
.tipbox{background:#FBF1EE;border-radius:10px;padding:10px 12px;margin:8px 0}
.tipbox b{color:var(--coral)}
.chip{display:inline-block;background:var(--beige);border-radius:8px;padding:3px 9px;margin:3px 3px 0 0;font-size:14px}
.mist summary{gap:10px}
.mist summary .w{flex:1}
.times{flex:none;font:700 13px Georgia,serif;color:var(--sage-d);background:var(--sage-l);border-radius:8px;padding:3px 7px}
.fam{border-top:1px solid var(--beige-d);padding:10px 0 4px}
.fam:first-of-type{border-top:0}
.wf{display:inline-block;margin:2px 2px;font-weight:600}
.wf small{display:block;font-size:10px;font-weight:600;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
table.voc{width:100%;border-collapse:collapse;font-size:14px;margin-top:8px}
.voc th{text-align:left;font-size:12px;color:var(--muted);font-weight:600;padding:4px 6px;border-bottom:1px solid var(--beige-d)}
.voc td{padding:7px 6px;border-bottom:1px solid var(--beige);vertical-align:top}
.bar{height:10px;border-radius:99px;background:var(--beige-d);overflow:hidden;margin:4px 0 12px}
.bar i{display:block;height:100%;background:var(--sage);border-radius:99px}
.row{display:flex;justify-content:space-between;gap:10px;font-size:14px;align-items:flex-end}
.row b{white-space:nowrap}
.hw{display:flex;gap:10px;align-items:flex-start;margin:8px 0;cursor:pointer}
.hw input{margin-top:5px;accent-color:var(--sage);width:18px;height:18px;flex:none}
.soon{color:var(--muted);font-size:14px}
.legend{font-size:13px;color:var(--muted);margin:4px 0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media (max-width:520px){.two{grid-template-columns:1fr}.voc th:nth-child(2),.voc td:nth-child(2){width:28%}}
footer{text-align:center;color:var(--muted);font-size:12px;padding:20px}
.top{position:fixed;right:14px;bottom:14px;width:42px;height:42px;border-radius:50%;background:var(--sage-d);color:#fff;display:grid;place-items:center;text-decoration:none;font-size:20px;box-shadow:0 2px 6px rgba(0,0,0,.2)}
@media print{nav,.top{display:none}details{display:block}.card{break-inside:avoid;box-shadow:none;border:1px solid var(--beige-d)}}
"""

JS = """
(function(){
  var box=document.querySelectorAll('.hw input');
  box.forEach(function(b){
    try{var v=localStorage.getItem('fiojournal-'+b.dataset.k); if(v!==null) b.checked=(v==='1');}catch(e){}
    b.addEventListener('change',function(){try{localStorage.setItem('fiojournal-'+b.dataset.k,b.checked?'1':'0');}catch(e){}});
  });
  var links=[].slice.call(document.querySelectorAll('nav a'));
  var cur=-1, secs=links.map(function(a){return document.querySelector(a.getAttribute('href'));});
  function spy(){var y=window.scrollY+90,k=0;secs.forEach(function(s,i){if(s&&s.offsetTop<=y)k=i;});
    if(k!==cur){cur=k;var a=links[k],n=a.parentNode;n.scrollTo({left:a.offsetLeft-n.clientWidth/2+a.offsetWidth/2,behavior:'smooth'});}
    links.forEach(function(a,i){a.classList.toggle('on',i===k);});}
  window.addEventListener('scroll',spy,{passive:true}); spy();
})();
"""


def build():
    fams, rows = word_families(), scores()
    nav = [("recaps", "Class recaps"), ("materials", "Materials"), ("mistakes", "My mistakes"), ("vocab", "Vocabulary"), ("uoe", "Grammar &amp; UoE"),
           ("speaking", "Speaking"), ("writing", "Writing"), ("homework", "Homework"), ("progress", "Progress")]
    body = "\n".join([sec_recaps(), sec_materials(), sec_mistakes(), sec_vocab(fams), sec_uoe(), sec_speaking(),
                      sec_writing(), sec_homework(), sec_progress(rows)])
    page = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fio's B2 First Journal</title>
<style>{CSS}</style>
</head>
<body id="top">
<header><div class="in">
  <h1>Fio's B2 First Journal</h1>
  <p>Your classes, your mistakes, your progress · updated after every class</p>
</div></header>
<nav>{''.join(f'<a href="#{i}">{t}</a>' for i, t in nav)}</nav>
<main>
<p class="legend">{badge("Done in class", "done")}{badge("Still to do", "pend")}{badge("Pamela's tip", "tip")}</p>
{body}
</main>
<footer>Updated after {md(D.UPDATED_AFTER)} · Pamela Laguna · Cambridge exam prep</footer>
<a class="top" href="#top" aria-label="Back to top">↑</a>
<script>{JS}</script>
</body>
</html>"""
    OUT.write_text(page, encoding="utf-8")
    print("saved", OUT, f"({len(page)//1024} KB) · {len(D.RECAPS)} recaps · {len(D.MISTAKES)} mistakes · {len(fams)} families · {len(rows)} scores")


if __name__ == "__main__":
    build()
