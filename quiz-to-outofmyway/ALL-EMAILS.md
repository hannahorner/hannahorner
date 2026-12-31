# The four emails after the quiz

Drafts, ready to paste into Brevo. Nothing is switched on. They go to people who took the quiz on hannahorner.com/design, and they follow what she answered in the quiz: OUT OF MY WAY ($497 CAD) for most, GO GET IT ($3,000 CAD) for the ones who say they want it one on one.

| Email | Goes out | Subject | Replaces today's |
|---|---|---|---|
| 0 | Right away | Your brain, explained (keep this one) | Quiz 0, same email, small fixes |
| 1 | Day 1 (the day after the quiz) | you found out your Human Design. now what?? | Quiz 1 |
| 2 | Day 3 | I sold planners | Quiz 2 |
| 3 | Day 5 | picture this | Quiz 3 and Quiz 4 (they sold GO GET IT to everybody) |

**What changed in email 0:** the line about the 3 pm crash and the 3 AM replay is out, and so is "you sleep like a rock" (both sounded like health promises). The ending points to email 1. Everything else is yours, word for word.

**Lines between {% and %}** are Brevo's: they pick the right text for her type. Leave them exactly as they are.

## Into Brevo, step by step
1. Make four new email templates. In each one choose to paste your own code and paste the whole HTML file. Copy the subject and preview line from here. Sender: Hanna Horner, with a reply address you read.
2. Set each template to active.
3. Open the quiz automation. Changing an old template does nothing, because the automation keeps its own copy. So point each step at the new template: email 0 right away, email 1 after 1 day, email 2 after 2 more days, email 3 after 2 more days.
4. Take out the steps that send the old Quiz 3 and Quiz 4.
5. Emails 1 to 3 only between 7 am and 8 pm, if your plan lets you set it.
6. Take the quiz yourself with your own email and read all four before anybody else gets them.
7. If Brevo knows who has bought OUT OF MY WAY, let that end the series. If it doesn't: emails 1 to 3 have a line at the bottom for people who are already in.


---

## Email 0 · Right away
File: `email-0-your-brain-explained.html`  
**Subject:** Your brain, explained (keep this one)  
**Preview line:** Your type, how you decide, your profile and where you're stuck.  
**The one ask:** reply

Hey {{ contact.FIRSTNAME | default:"girlfriend" }},

Here's your whole result in one place, so you never have to take the quiz again to remember it. Save this one ⭐

{% if contact.HD_TYPE == "Manifesting Generator" %}

**You're a Manifesting Generator.**

Built to respond, then move fast. Your strategy: wait to respond, then inform.

{% elif contact.HD_TYPE == "Generator" %}

**You're a Generator.**

Built for mastery. Your strategy: wait to respond.

{% elif contact.HD_TYPE == "Projector" %}

**You're a Projector.**

Built to guide. Your strategy: wait for the invitation.

{% elif contact.HD_TYPE == "Manifestor" %}

**You're a Manifestor.**

Built to start things. Your strategy: inform before you act.

{% elif contact.HD_TYPE == "Reflector" %}

**You're a Reflector.**

Built to reflect. Your strategy: wait about a month (a lunar cycle) for big decisions.

{% else %}

Your type didn't make it into this email, so [take the quiz again](https://hannahorner.com/design/) and the whole thing comes through.

{% endif %}{% if contact.HD_TYPE == "Manifesting Generator" %}

**Why your plans never stick (or why you burn out)**

Your plans never stick because they were never meant to stay the same. You see the shortcut, skip the steps you don't need and get there anyway. The trouble starts when you say yes with your HEAD. Then you drag yourself through things your gut said no to weeks ago, and everyone calls it a discipline problem. It isn't.

{% elif contact.HD_TYPE == "Generator" %}

**Why your plans never stick (or why you burn out)**

You were never built to chase. When you push things into happening by force, you end up stuck in the frustration of a life you said yes to with your head. Your power comes from what you respond to, and from going deep on it until you're the one people come to.

{% elif contact.HD_TYPE == "Projector" %}

**Why your plans never stick (or why you burn out)**

You see how people and systems could work better, often before anyone else notices a problem. Burnout comes from trying to keep up with the people around you, and bitterness from offering your gift before anyone asked for it. That was never a you problem.

{% elif contact.HD_TYPE == "Manifestor" %}

**Why your plans never stick (or why you burn out)**

You get an urge and you make it happen, without waiting for permission. The pushback you keep hitting isn't because you're too much. It's because the people around you were caught by surprise.

{% elif contact.HD_TYPE == "Reflector" %}

**Why your plans never stick (or why you burn out)**

You take in everything: the people, the room, the mood of a whole place. Feeling different on different days isn't inconsistency, it's the design. Disappointment comes from being rushed into decisions and from staying in places that don't feel right.

{% else %}{% endif %}{% if contact.HD_AUTHORITY == "Emotional" %}

**How you're built to decide: Emotional**

Never decide at the high or the low. Ride the wave: sleep on it, sometimes more than once. Your clarity comes over time, not in the moment, and when it comes it's calm.

{% elif contact.HD_AUTHORITY == "Sacral" %}

**How you're built to decide: Sacral**

Your gut answers in the moment with a sound, uh-huh or uh-uh. Ask yourself yes or no questions out loud and listen to your body before your head joins in.

{% elif contact.HD_AUTHORITY == "Splenic" %}

**How you're built to decide: Splenic**

A quiet, instant knowing that only speaks once. Trust the first hit. It won't repeat itself.

{% elif contact.HD_AUTHORITY == "Ego" %}

**How you're built to decide: Ego**

Ask: do I actually WANT this, and will I put my heart into it? If your willpower isn't in it, it's a no.

{% elif contact.HD_AUTHORITY == "Self-Projected" %}

**How you're built to decide: Self-Projected**

Talk it out and listen to what you say. Your truth shows up in your own voice.

{% elif contact.HD_AUTHORITY == "Mental (outer authority)" %}

**How you're built to decide: Mental**

Talk it through with a few people you trust, in places that feel right. You're not asking for their advice, you're hearing yourself think.

{% elif contact.HD_AUTHORITY == "Lunar" %}

**How you're built to decide: Lunar**

Give big decisions about a month and notice how they feel on different days.

{% else %}{% endif %}{% if contact.HD_TYPE == "Manifesting Generator" %}

**How to run your day**

Let things come to you, then respond: an idea, a request, a message. If your gut lights up, go all in and go fast. Tell the people it affects before you take off, one sentence is enough. Several things at once is fine. Pivoting is fine. Not finishing what stopped lighting you up is fine. Work in bursts, and stop when the energy is spent.

{% elif contact.HD_TYPE == "Generator" %}

**How to run your day**

Let life bring things to you, then check your gut: "uh-huh" or "uh-uh". Go all in on the uh-huhs. Use your energy up every day on work you love. Quit the "shoulds" one at a time.

{% elif contact.HD_TYPE == "Projector" %}

**How to run your day**

Wait for the invitation for the big things: the client, the role, the relationship. Work in focused bursts on the people who recognize you, then rest before you're exhausted, not after. Rest is how your gift stays sharp.

{% elif contact.HD_TYPE == "Manifestor" %}

**How to run your day**

Before you act, inform: "I'm doing this." Not asking, telling. Watch the resistance melt. Work in big bursts when the urge is there, then rest properly until the next one comes.

{% elif contact.HD_TYPE == "Reflector" %}

**How to run your day**

Choose your environment like your life depends on it, because your energy does. Give big decisions time, about a month, and talk them through with people you trust to hear yourself think.

{% else %}{% endif %}{% if contact.HD_PROFILE == "1/3" %}

**Your profile: 1/3**

Investigator and experimenter. You need the foundation before you trust anything, so you research it to the bone. Then you test it in real life, and the things that don't work are data, not failures. Your confidence comes from KNOWING.

{% elif contact.HD_PROFILE == "1/4" %}

**Your profile: 1/4**

Investigator and networker. You research until you're sure, then your opportunities come through the people who already know you. Your next client is far more likely a friend of a friend than a stranger.

{% elif contact.HD_PROFILE == "2/4" %}

**Your profile: 2/4**

Natural and networker. You're good at things without knowing why, and you need your alone time to stay that way. Then your people call you out of hiding. Let them.

{% elif contact.HD_PROFILE == "2/5" %}

**Your profile: 2/5**

Natural and fixer. You need time alone to recharge, and people keep pulling you out because they see you as the one who can fix it. Say yes to the calls that light you up, not to all of them.

{% elif contact.HD_PROFILE == "3/5" %}

**Your profile: 3/5**

Experimenter and fixer. You learn by doing, by bumping into things and finding out what doesn't work. That isn't failing, it's your research. And people look at you as the one with the practical answer when things go sideways. Bonus: you're very good at it.

{% elif contact.HD_PROFILE == "3/6" %}

**Your profile: 3/6**

Experimenter and role model. The first chapter of your life is trial and error, then you step back, watch and get wise about it, and later people look to you as the one who's lived it. Every bumpy thing counts.

{% elif contact.HD_PROFILE == "4/6" %}

**Your profile: 4/6**

Networker and role model. Your life runs through your relationships, so everything good comes through people. Over time you become the example others quietly copy.

{% elif contact.HD_PROFILE == "4/1" %}

**Your profile: 4/1**

Networker with a fixed foundation. You know what you're about and you don't bend to fit in. Your people find you because you stay exactly who you are.

{% elif contact.HD_PROFILE == "5/1" %}

**Your profile: 5/1**

Fixer and investigator. People expect you to have the answer, and you usually do, because you've done the homework. Keep the foundation solid and the projection works FOR you.

{% elif contact.HD_PROFILE == "5/2" %}

**Your profile: 5/2**

Fixer and natural. People call you in for the practical solution, and you need real alone time between rescues. Protect it like a client meeting.

{% elif contact.HD_PROFILE == "6/2" %}

**Your profile: 6/2**

Role model and natural. You live your life in chapters: learning the hard way, stepping back to see the bigger picture, then becoming the living example. You're good at things without trying, and you need your quiet.

{% elif contact.HD_PROFILE == "6/3" %}

**Your profile: 6/3**

Role model with an experimental streak. You're becoming the example, and you still learn by trying things. The mistakes are part of what makes you trustworthy.

{% else %}{% endif %}{% if contact.HD_STUCK == "My business" %}

**Where you're stuck**

In your business: build it around how YOU are built, not how the guru on Instagram is built. The strategy above is your sales strategy too.

{% elif contact.HD_STUCK == "My body and my energy" %}

**Where you're stuck**

In your body and energy: look at what you spend it on before you look for more of it. Go back to "How to run your day" and pick ONE thing from there to do your way tomorrow.

{% elif contact.HD_STUCK == "A big decision" %}

**Where you're stuck**

On your big decision: use your authority above, not your list of pros and cons. Your head is brilliant at many things. Deciding isn't one of them.

{% elif contact.HD_STUCK == "All of it, if I'm honest" %}

**Where you're stuck**

Everywhere? Start with one thing: the next decision you have to make, made your way. Then the next one.

{% else %}{% endif %}{% if contact.HD_TYPE == "Manifesting Generator" %}

**How you'll know**

You're off track when you feel **frustration and anger**. You're on track when you feel **satisfaction and peace**. That feeling is your compass, so check it daily.

{% elif contact.HD_TYPE == "Generator" %}

**How you'll know**

You're off track when you feel **frustration**. You're on track when you feel **satisfaction**. That feeling is your compass, so check it daily.

{% elif contact.HD_TYPE == "Projector" %}

**How you'll know**

You're off track when you feel **bitterness**. You're on track when you feel **success**. That feeling is your compass, so check it daily.

{% elif contact.HD_TYPE == "Manifestor" %}

**How you'll know**

You're off track when you feel **anger**. You're on track when you feel **peace**. That feeling is your compass, so check it daily.

{% elif contact.HD_TYPE == "Reflector" %}

**How you'll know**

You're off track when you feel **disappointment**. You're on track when you feel **surprise and delight**. That feeling is your compass, so check it daily.

{% else %}{% endif %}

And every Monday you get my letter with Your Week, By Design in it. Not a horoscope. What your design means for the week ahead: what to decide now and what to sleep on, where your time goes, and how you'll probably feel. [Read this week's](https://hannahorner.com/notebook/your-week-by-design/)

Tomorrow I'll write about the question everybody has after this one. Okay, and now what??

Hanna

P.S. Hit reply and tell me the one line in here that made you go "okay, that's ME" 😂

*Bottom of every email:* You're getting this because you signed up for something free on hannahorner.com. Unsubscribe in one click, anytime. 68 Ventures Ltd, Springbank, Alberta, Canada


---

**Two versions in one email:** everything after {% if contact.HD_PATH == "one" %} goes to the ones who want one on one, everything after {% else %} goes to everybody else.

---

## Email 1 · Day 1
File: `email-1-now-what.html`  
**Subject:** you found out your Human Design. now what??

Hey {{ contact.FIRSTNAME | default:"girlfriend" }},

So now you know how you're built. You probably nodded at most of it. And then you closed the email and went.... okay, now what??

{% if contact.HD_TYPE == "Manifesting Generator" %}

You know your gut is supposed to say yes before your head does. And this week your head will still say yes to something sensible.

{% elif contact.HD_TYPE == "Generator" %}

You know you're supposed to wait for the uh-huh. And this week you'll still push something that never gave you one.

{% elif contact.HD_TYPE == "Projector" %}

You know to wait for the invitation. And this week you'll still hand somebody the answer before they asked.

{% elif contact.HD_TYPE == "Manifestor" %}

You know to tell people before you take off. And this week you'll still explain yourself afterwards.

{% elif contact.HD_TYPE == "Reflector" %}

You know to take your time with the big ones. And this week you'll still answer the same day so nobody has to wait.

{% else %}

You know how you're built to decide. And this week you'll still decide something the old way.

{% endif %}

So please don't go and get another chart. You could TEACH the class by now, girlfriend. Knowing lives in your head. Doing it lives underneath, in the part of you that runs on autopilot, and nobody told that part about your Human Design.

Here's something to do with it today. Catch ONE moment when you know exactly what you want to do and you start negotiating with yourself. Write down what the noise said, word for word. It's a lot less convincing on paper.

{% if contact.HD_PATH == "one" %}

And you told me how you want it. One on one, with somebody in there with you. That's GO GET IT. Twelve weeks, you and me, and every recording is made for nobody but you. One of my private 12-week clients said this:

“How quickly this came to be surprised me the most. Twelve weeks ago some of this felt impossible.”

[See what the twelve weeks are →](https://hannahorner.com/gogetit/)

{% else %}

Then there's the forty-day version, with me in there with you. It's hypnosis, not more Human Design, and it's called OUT OF MY WAY. One of my private 12-week clients said this about working with me one on one:

“It's the same ideas I've heard from therapists and books before, but now I believe it on a much deeper level.”

[See what the forty days are →](https://hannahorner.com/outofmyway/)

{% endif %}

Hanna

Already in there with me? Then skip this one and go press play.

You're getting this because you signed up for something free on hannahorner.com. [Unsubscribe]({{ unsubscribe }}) in one click, anytime.

68 Ventures Ltd, Springbank, Alberta, Canada

---

## Email 2 · Day 3
File: `email-2-i-sold-planners.html`  
**Subject:** I sold planners

Hey {{ contact.FIRSTNAME | default:"girlfriend" }},

Confession. I used to SELL planners.

Before that I bought them, the pretty ones, and used each one for a week or two. Then I made bullet journals. Then I taught planning. And then I made my own planners and sold them, completely sure I'd found the thing that works.

And I still couldn't follow my own plans!!

I get a thousand ideas a day, and I have never met a plan I couldn't make better. So by lunch it's a different plan. Then perimenopause turned the ideas into popcorn, I found the cottage cheese in the cutlery drawer, and what did I do about it? I signed up for more certifications. I tried to LEARN my way out.

More knowing was never going to do it. What did it was changing who I thought I was and what I believed I was capable of. That came first and the rest followed. And then one card on my phone every morning that tells me what to do, so I never have to wonder. Absolutely life-changing.

{% if contact.HD_PATH == "one" %}

So GO GET IT doesn't start with a plan. It starts with my questions, the kind that make grown women go very quiet. You answer them in your own time, and I record from YOUR words. Every week you check in and you get my voice back. There's nothing in there for you to improve until it's not the plan anymore. (I know you.)

[Here's how the twelve weeks work →](https://hannahorner.com/gogetit/)

{% else %}

Those two things are what I put into OUT OF MY WAY. Hypnosis for the part of you that runs on autopilot, and one card a day for forty days. There's no planner in it for you to improve until it's not the plan anymore. (I know you.)

[Here's how the forty days work →](https://hannahorner.com/outofmyway/)

{% endif %}

Hanna

Already in there with me? Then skip this one and go press play.

You're getting this because you signed up for something free on hannahorner.com. [Unsubscribe]({{ unsubscribe }}) in one click, anytime.

68 Ventures Ltd, Springbank, Alberta, Canada

---

## Email 3 · Day 5
File: `email-3-picture-day-40.html`  
**Subject:** picture this

Hey {{ contact.FIRSTNAME | default:"girlfriend" }},

{% if contact.HD_PATH == "one" %}

Picture week 12. The thing you were too embarrassed to write down in week one? You said it out loud this week. To someone who matters. And then you did the first thing about it.

That's a picture and not a promise. It's what we work on in GO GET IT, one on one, and this is how:

- Your own private room opens, and it starts with my questions. You answer in your own time, so there's no call to book.

- You get seven hypnosis recordings, about 20 minutes each, made for nobody but you. You listen at least 3 times a week.

- You check in every week, and I answer every single one with a voice note.

- You can ask me anything in between, and I answer within two working days. The PRYMESTATE app is in there too, all 12 weeks.

It's $3,000 CAD, or 3 payments of $1,000, every 4 weeks. There's a short application first. If it's a yes you book straight away. No sales calls. Ever.

And if you want somebody to do it FOR you while you keep doing the same things, this isn't it. No hard feelings.

{% else %}

Picture Day 40. You wake up and you already know what today is for. No negotiating with yourself. The noise in your head is quiet, and when it does pipe up it's got nothing to hold onto. You said no to three things this week without writing a speech.

That's a picture and not a promise. It's what we work on for forty days in OUT OF MY WAY, and this is how:

- First you listen to my track and float out to December, and you get interviewed as the woman who already lived the year. About an hour and a half, once.

- I turn what you said into a hypnosis recording made just for you. My real voice, your name in it.

- Every day you get one card: which track, one question, one small thing to do. 10 to 20 minutes, with five new recordings I made for this.

- You also get your Journal, a live group hypnosis session with me every month, and the PRYMESTATE app for all 40 days.

It's $497 CAD, one payment, and Day 1 is the day you say yes. Play your tracks and tick your card for 40 days, and if you're not out of your own way by then I make you a second recording, on me.

Two things you should know first. The interview runs in Claude and it's long, so you need a paid Claude plan (Pro or higher), and that isn't included. And if you want somebody to do it FOR you while you keep doing the same things, this isn't it. No hard feelings.

{% endif %}

{% if contact.HD_AUTHORITY == "Emotional" %}

Your result said never decide at the high or the low. So sleep on it. The page will still be there tomorrow.

{% elif contact.HD_AUTHORITY == "Lunar" %}

Your result said take about a month with the big ones. So take it. The page will still be there.

{% else %}

Decide it the way you're built to decide. The page will still be there tomorrow.

{% endif %}

{% if contact.HD_PATH == "one" %}

[Read it all and apply →](https://hannahorner.com/gogetit/)

Rather start smaller? [OUT OF MY WAY](https://hannahorner.com/outofmyway/) is forty days and $497 CAD.

{% else %}

[See everything and say yes →](https://hannahorner.com/outofmyway/)

Read all that and thought.... no Hanna, I want YOU in there with me? That's [GO GET IT](https://hannahorner.com/gogetit/), twelve weeks one on one, $3,000 CAD.

{% endif %}

If it's a no, that's fine too. My letter still lands every Monday.

Hanna

Already in there with me? Then skip this one and go press play.

You're getting this because you signed up for something free on hannahorner.com. [Unsubscribe]({{ unsubscribe }}) in one click, anytime.

68 Ventures Ltd, Springbank, Alberta, Canada

