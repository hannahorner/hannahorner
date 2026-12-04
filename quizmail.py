import json, sys
sys.path.insert(0,'.')
from render import page, P
from emails import NAME, WEEK, QUIZ
d=json.load(open('quizcopy.json')); T,AU,STUCK=d['T'],d['AU'],d['STUCK']
STUCK_LABELS=['My business','My body and my energy','A big decision',"All of it, if I'm honest"]
PROFILES={
'1/3':"Investigator and experimenter. You need the foundation before you trust anything, so you research it to the bone. Then you test it in real life, and the things that don't work are data, not failures. Your confidence comes from KNOWING.",
'1/4':"Investigator and networker. You research until you're sure, then your opportunities come through the people who already know you. Your next client is far more likely a friend of a friend than a stranger.",
'2/4':"Natural and networker. You're good at things without knowing why, and you need your alone time to stay that way. Then your people call you out of hiding. Let them.",
'2/5':"Natural and fixer. You need time alone to recharge, and people keep pulling you out because they see you as the one who can fix it. Say yes to the calls that light you up, not to all of them.",
'3/5':"Experimenter and fixer. You learn by doing, by bumping into things and finding out what doesn't work. That isn't failing, it's your research. And people look at you as the one with the practical answer when things go sideways. Bonus: you're very good at it.",
'3/6':"Experimenter and role model. The first chapter of your life is trial and error, then you step back, watch and get wise about it, and later people look to you as the one who's lived it. Every bumpy thing counts.",
'4/6':"Networker and role model. Your life runs through your relationships, so everything good comes through people. Over time you become the example others quietly copy.",
'4/1':"Networker with a fixed foundation. You know what you're about and you don't bend to fit in. Your people find you because you stay exactly who you are.",
'5/1':"Fixer and investigator. People expect you to have the answer, and you usually do, because you've done the homework. Keep the foundation solid and the projection works FOR you.",
'5/2':"Fixer and natural. People call you in for the practical solution, and you need real alone time between rescues. Protect it like a client meeting.",
'6/2':"Role model and natural. You live your life in chapters: learning the hard way, stepping back to see the bigger picture, then becoming the living example. You're good at things without trying, and you need your quiet.",
'6/3':"Role model with an experimental streak. You're becoming the example, and you still learn by trying things. The mistakes are part of what makes you trustworthy.",
}
def cond(attr, mapping, fmt, other=""):
    parts=[]
    for i,(k,v) in enumerate(mapping.items()):
        kw='if' if i==0 else 'elif'
        parts.append(f'{{% {kw} contact.{attr} == "{k}" %}}{fmt(k,v)}')
    parts.append(f'{{% else %}}{other}{{% endif %}}')
    return "".join(parts)
H=lambda t:f'<p style="{P}font-size:22px;margin:26px 0 8px;"><strong>{t}</strong></p>'
p=lambda t:f'<p style="{P}">{t}</p>'
type_head=cond('HD_TYPE',T,lambda k,v:f'<p style="{P}font-size:26px;margin-bottom:4px;"><strong>You\'re a {k}.</strong></p><p style="{P}font-style:italic;">{v["tag"]}. Your strategy: {v["str"].lower()}.</p>',
  p(f"Your type didn't make it into this email, so <a href=\"{QUIZ}\">take the quiz again</a> and the whole thing comes through."))
why=cond('HD_TYPE',T,lambda k,v:H("Why your plans never stick (or why you burn out)")+p(v["why"]))
decide=cond('HD_AUTHORITY',AU,lambda k,v:H(f"How you're built to decide: {k.split(' (')[0]}")+p(v))
day=cond('HD_TYPE',T,lambda k,v:H("How to run your day")+p(v["day"]))
prof=cond('HD_PROFILE',PROFILES,lambda k,v:H(f"Your profile: {k}")+p(v))
stuck=cond('HD_STUCK',dict(zip(STUCK_LABELS,STUCK)),lambda k,v:H("Where you're stuck")+p(v))
feel=cond('HD_TYPE',T,lambda k,v:H("How you'll know")+p(f"You're off track when you feel <strong>{v['off'].lower()}</strong>. You're on track when you feel <strong>{v['on'].lower()}</strong>. That feeling is your compass, so check it daily."))
body=[f"Hey {NAME},",
 "Here's your whole result in one place, so you never have to take the quiz again to remember it. Save this one ⭐",
 "RAW:"+type_head+why+decide+day+prof+stuck+feel,
 "And every Monday you get my letter with Your Week, By Design in it. Not a horoscope. What your design means for the week ahead: what to decide now and what to sleep on, where your time goes, and how you'll probably feel.",
 f"BTN:Read this week's|{WEEK}",
 "Hanna",
 "PS:Hit reply and tell me the one line in here that made you go \"okay, that's ME\" 😂"]
open('html/design_0.html','w').write(page({"subject":"Your brain, explained (keep this one)","body":body},"Your type, how you decide, your profile and where you're stuck."))
print('ok')
