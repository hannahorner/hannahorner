import sys, re, html as H
sys.path.insert(0,'.')
from render import page, P
from emails import NAME, WEEK, QUIZ, OOMW
DATE=sys.argv[1] if len(sys.argv)>1 else '2027-01-04'
SITE=sys.argv[2] if len(sys.argv)>2 else '/home/claude/hannahorner'
PLUGIN='https://moneymindandbusiness.com/new-year?utm_source=hannahorner&amp;utm_medium=email&amp;utm_campaign=monday-letter'
src=open(SITE+'/notebook/your-week-by-design/index.html').read()
blocks=re.findall(r'<div class="t"[^>]*><h2>(.*?)</h2>(.*?)</div>',src,re.S)
def sec(body):
    b=re.sub(r'<h3>(.*?)</h3>',r'<p style="'+P+r'margin-bottom:4px;"><strong>\1</strong></p>',body)
    return b.replace('<p>',f'<p style="{P}">')
cond=[]
for i,(name,body) in enumerate(blocks):
    kw='if' if i==0 else 'elif'
    cond.append(f'{{% {kw} contact.HD_TYPE == "{name}" %}}<p style="{P}font-size:22px;"><strong>Your week as a {name}</strong></p>{sec(body)}')
allsec="".join(f'<p style="{P}font-size:22px;"><strong>{n}</strong></p>{sec(b)}' for n,b in blocks)
cond.append(f'{{% else %}}<p style="{P}">Don\'t know your type yet? <a href="{QUIZ}">Take the quiz</a> (about three minutes) and from next Monday you get just yours. Here\'s everyone this week:</p>{allsec}{{% endif %}}')
body=[f"Hey {NAME},",
 "First real work week of the year. The out-of-office comes off, everybody's \"circling back\", and the thing that's been almost done since last spring is STILL almost done.... looking at you from the corner.",
 "So no new goals this week. Let's get that one out the door, so you can stop carrying it around. How you do that depends on how you're built. Here's yours:",
 "RAW:"+"".join(cond),
 f"BTN:Read all five types|{WEEK}",
 "Hanna",
 f"PS:Any AI can write your website. Ours asks why it's still not live. If yours is the almost-done thing, picture it up, with the link sent, and you out for a walk. That's what the Money, Mind &amp; Business plugin is for. <a href=\"{PLUGIN}\">See what that week could look like</a>. It's $197 CAD through January 15. On the 16th it's $297."]
open(f'monday_{DATE}.html','w').write(page({"subject":"Your week, by design 🔮","body":body},"Get the almost-done thing out the door. Here's how, for your type."))
print(len(blocks),[b[0] for b in blocks])
