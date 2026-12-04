import sys, json, os
sys.path.insert(0, os.path.dirname(__file__))
from emails import SEQUENCES

INK = "#2B1F21"; TERRA = "#D2694A"; CREAM = "#F7F2EC"; BUTTER = "#F5DC86"
P = f'margin:0 0 18px;font-family:Georgia,\'Times New Roman\',serif;font-size:19px;line-height:1.6;color:{INK};'


def para(t):
    if t.startswith("RAW:"):
        return t[4:].replace("<p>", f'<p style="{P}">')
    if t.startswith("BTN:"):
        label, url = t[4:].split("|", 1)
        return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:6px 0 24px;"><tr>'
                f'<td style="background:{TERRA};border-radius:999px;">'
                f'<a href="{url}" style="display:inline-block;padding:15px 30px;font-family:Arial,Helvetica,sans-serif;font-size:15px;font-weight:bold;letter-spacing:2px;text-transform:uppercase;color:#FFFFFF;text-decoration:none;">{label} &rarr;</a>'
                f'</td></tr></table>')
    if t.startswith("PS:"):
        return f'<p style="{P}font-size:17px;margin-top:6px;"><strong>P.S.</strong> {t[3:]}</p>'
    if t.startswith("Q:"):
        return (f'<p style="{P}font-style:italic;border-left:4px solid {TERRA};padding:4px 0 4px 18px;">&ldquo;{t[2:]}&rdquo;</p>')
    if t == "Hanna":
        return f'<p style="{P}margin-top:8px;font-size:22px;font-style:italic;">Hanna</p>'
    return f'<p style="{P}">{t}</p>'


def body_html(body):
    out, bullets = [], []
    def flush():
        if bullets:
            items = "".join(f'<li style="margin:0 0 10px;">{b}</li>' for b in bullets)
            out.append(f'<ul style="margin:0 0 20px;padding-left:22px;font-family:Georgia,\'Times New Roman\',serif;font-size:19px;line-height:1.55;color:{INK};">{items}</ul>')
            bullets.clear()
    for t in body:
        if t.startswith("- "):
            bullets.append(t[2:]); continue
        flush(); out.append(para(t))
    flush()
    return "\n".join(out)


def page(email, preview):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{email["subject"]}</title></head>
<body style="margin:0;padding:0;background:{CREAM};">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">{preview}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{CREAM};"><tr><td align="center" style="padding:28px 14px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px;">
<tr><td style="padding:0 0 18px;text-align:center;font-family:Georgia,'Times New Roman',serif;font-size:26px;color:{INK};">Hanna Horner</td></tr>
<tr><td style="background:#FFFFFF;border-top:6px solid {BUTTER};border-radius:6px;padding:34px 30px 22px;">
{body_html(email["body"])}
</td></tr>
<tr><td style="padding:22px 10px;text-align:center;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:1.7;color:#7A6A6C;">
You're getting this because you signed up for something free on hannahorner.com.<br>
<a href="{{{{ unsubscribe }}}}" style="text-decoration:none;"><span style="color:#7A6A6C;text-decoration:underline;">Unsubscribe</span></a> in one click, anytime.<br>
68 Ventures Ltd, Springbank, Alberta, Canada
</td></tr></table></td></tr></table></body></html>'''


if __name__ == "__main__":
    os.makedirs("/home/claude/emails/html", exist_ok=True)
    manifest = []
    for s in SEQUENCES:
        for i, e in enumerate(s["emails"]):
            if s["key"] == "design" and i == 0:
                continue  # design_0.html comes from quizmail.py (the full quiz result)
            fn = f'/home/claude/emails/html/{s["key"]}_{i}.html'
            open(fn, "w").write(page(e, e["preview"]))
            manifest.append({"seq": s["key"], "i": i, "file": fn, "subject": e["subject"], "name": f'{s["name"]} {i}: {e["subject"]}'[:100]})
    json.dump(manifest, open("/home/claude/emails/manifest.json", "w"), indent=1)
    print(len(manifest))
