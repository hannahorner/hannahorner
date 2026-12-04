"""All hannahorner.com email copy. One source for Brevo templates and the review doc.
Paragraph markers: "BTN:label|url" button, "- " bullet line, "PS:" postscript, "Q:" quote block.
NAME is the greeting fallback token."""

NAME = '{{ contact.FIRSTNAME | default:"girlfriend" }}'
VAULT = "https://hannahorner.com/vault/"
OOMW = "https://hannahorner.com/outofmyway/"
GGI = "https://hannahorner.com/gogetit/"
WEEK = "https://hannahorner.com/notebook/your-week-by-design/"
QUIZ = "https://hannahorner.com/design/"
YD_ZIP = "https://prymestate.com/downloads/build-my-day.zip"
YD_NSDR = "https://prymestate.com/yourday/nsdr?lang=en"
YD_PAGE = "https://hannahorner.com/yourday/"
MMB = "https://moneymindandbusiness.com/your-team"
FED_ZIP = "https://hannahorner.com/downloads/claude-feeds-you.zip"
APP = "https://prymestate.com"
TRY = "https://prymestate.com/try"
NOTEBOOK = "https://hannahorner.com/notebook/"

MONDAY = f"And every Monday you get my letter with Your Week, By Design in it. Not a horoscope. What your design means for the week ahead: what to decide now and what to sleep on, where your time goes, and how you'll probably feel."

TYPE_BLOCK = (
    'RAW:{% if contact.HD_TYPE == "Manifesting Generator" %}'
    "<p><strong>You're a Manifesting Generator.</strong> You're built to respond, then move FAST. Your gut lights up or goes flat, and that's your yes or no. Skipping steps isn't a flaw, it's your design. Off track feels like frustration (and the odd flash of anger). On track feels like satisfaction.</p>"
    "<p>If your result said Emotional authority, sleep on the big ones. Your gut answers, the wave decides.</p>"
    '{% elif contact.HD_TYPE == "Generator" %}'
    "<p><strong>You're a Generator.</strong> You're built to respond to what comes to you and go deep on what you love. Your gut answers with an uh-huh or an uh-uh, and a \"should\" is always an uh-uh wearing a nice outfit. Off track feels like frustration. On track feels like satisfaction.</p>"
    "<p>If your result said Emotional authority, sleep on the big ones. Your gut answers, the wave decides.</p>"
    '{% elif contact.HD_TYPE == "Projector" %}'
    "<p><strong>You're a Projector.</strong> You're built to guide, not to grind. The big things go best when you're invited in. Rest BEFORE you're exhausted, not after. Off track feels like bitterness. On track feels like success, and being seen for what you actually know.</p>"
    '{% elif contact.HD_TYPE == "Manifestor" %}'
    "<p><strong>You're a Manifestor.</strong> You're built to start things. Tell the people it affects, one sentence, then go. Off track feels like anger. On track feels like peace.</p>"
    '{% elif contact.HD_TYPE == "Reflector" %}'
    "<p><strong>You're a Reflector.</strong> You're built to take your time on big decisions and let the room you're in do a lot of the work. Off track feels like disappointment. On track feels like surprise and delight.</p>"
    "{% else %}"
    f"<p>Your type didn't make it into this email, so take the quiz again and it'll come through: <a href=\"{QUIZ}\">hannahorner.com/design</a></p>"
    "{% endif %}"
)

SEQUENCES = [
  {
    "key": "vault", "list_id": 30, "list": "Freebie: The Vault (hannahorner.com) · EN",
    "name": "HH Vault", "offer": "OUT OF MY WAY",
    "emails": [
      {"subject": "Your Vault is open 🔓", "preview": "Start with this one tonight.", "body": [
        f"Hey {NAME},",
        "You're in. All six recordings are waiting for you in the Vault, and they're yours to keep listening to.",
        f"BTN:Open the Vault|{VAULT}",
        "(If it asks for your email again, just pop it in. Same door.)",
        "Here's how I'd start. Tonight, in bed, play the last one, the one for sleep. Don't try to stay awake for the end. Falling asleep IS the point.",
        "Tomorrow, before your feet hit the floor, play the first one. Seven minutes that tune you into your goals before the day gets a vote. The coffee can wait.",
        "That's it. Two recordings, one day. You don't have to understand it. You press play.",
        "Over the next few days I'll tell you why this works on the woman who has \"tried everything\".... and what I did when I was her.",
        "Hanna",
        "PS:Hit reply and tell me which one you're playing first 👀",
      ]},
      {"subject": "Nobody brushes their teeth once", "preview": "The mistake almost everyone makes with hypnosis.", "body": [
        f"Hey {NAME},",
        "Here's the mistake almost everyone makes with hypnosis.",
        "They play a track once, feel lovely, and then save the rest for when things get bad. Like a fire extinguisher.",
        "Hypnosis isn't a fire extinguisher. It's brushing your teeth. Nobody brushes ONCE and calls it done.",
        "Your brain builds faster roads for whatever you repeat. That's neuroplasticity, and it works in both directions. You've spent years paving the road to \"I'll start Monday\" and \"who am I to want that??\" One listen won't out-pave that. Five mornings in a row starts to.",
        "So here's your little dare: the same recording, five mornings in a row. The first one, to wake up tuned into your goals, or the second one, for when the second guessing starts. Your pick. Then notice what's different on day five.",
        f"BTN:Back to the Vault|{VAULT}",
        "Hanna",
        "PS:Brain fried by 2 pm? That's what the third one is for. Lie down, press play, get your afternoon back.",
      ]},
      {"subject": "I tried to learn my way out", "preview": "More certifications. More courses. More knowing.", "body": [
        f"Hey {NAME},",
        "Confession. When perimenopause turned my fast brain into popcorn, I did what smart women do.",
        "I tried to LEARN my way out of it. More certifications (three on menopause alone). More courses. More knowing.",
        "I could have taught the class. I WAS teaching the class. And nothing moved.",
        "What finally moved it was almost embarrassingly simple. I changed my thoughts about who I was and what I was capable of. The story I kept telling myself about myself.",
        "THEN the rest followed, almost on its own. A clear head. More energy. A much nicer person to live with. And thirty pounds of fluff gone, still gone two years later.",
        "The body was just the proof. The change was the woman.",
        "Knowing lives in your head. Doing lives underneath it, in an operating system still running old code. And you can't think your way out of an operating system.",
        "You can go in there, though. That's what the recordings in your Vault do. Keep pressing play.",
        "Hanna",
      ]},
      {"subject": "40 days in there with you", "preview": "For the woman who did the vision boards.", "body": [
        f"Hey {NAME},",
        "You've done the vision boards. You read the book. You said the affirmations in the car.",
        "And somehow you're still the woman who WANTS it.",
        "You didn't fail at manifesting, girlfriend. The new goals sat on top of the old beliefs and got choked out, because nobody went into your subconscious and updated the manual.",
        "That's what I built OUT OF MY WAY for. Forty days where I go in there with you:",
        "- Five brand new hypnosis tracks: take every part of your life to a 10, clear out the old story, become her, set your morning, and keep building her while you sleep",
        "- One card a day in your inbox: which track, one question, one small thing to do",
        "- The 2027 Journal, with the life wheel",
        "- Live group hypnosis sessions with me",
        "- The whole PRYMESTATE app for all 40 days",
        "- A custom hypnosis recording I write and record just for you, from your Day 1 answers",
        "- Your AI team: the Claude plugin I run my business on. You get out of your own way, Claude gets everything else out of your way",
        "About 10 to 20 minutes a day. NIGHT you listen to as you fall asleep, so that one's basically free.",
        f"BTN:See OUT OF MY WAY|{OOMW}",
        "Hanna",
        "PS:Everyone in by Sunday January 4 also gets the NEW YEAR'S EVE 2027 bonus track. Gone after that.",
      ]},
      {"subject": "Picture day 40", "preview": "And then decide.", "body": [
        f"Hey {NAME},",
        "Last one about this, promise. Picture day 40.",
        "You wake up and you already know what today is for. No negotiating with yourself.",
        "The noise in your head is quiet. And when it pipes up, it's got nothing to hold on to.",
        "You said no to three things this week without writing a speech. And yes to the one that scared you.",
        "The thing you were too embarrassed to write down on day 1? It's moving.",
        "And it doesn't feel like effort. It feels like you.",
        "That's what I want for you. Day 1 is January 1, or the day you join if that's later.",
        "And my promise: play your tracks and tick your card for 40 days. If you're not out of your own way by Day 40, I make you a second custom recording, on me. You keep everything.",
        f"BTN:I'm in|{OOMW}",
        "Not the right time? No hard feelings. Keep the Vault on repeat, and I'll see you in your inbox on Mondays.",
        "Hanna",
        "PS:Your custom recording is included. Your words, your goals, my voice.",
      ]},
    ],
  },
  {
    "key": "design", "list_id": 31, "list": "Freebie: Human Design quiz (hannahorner.com) · EN",
    "name": "HH Brain quiz", "offer": "GO GET IT",
    "emails": [
      {"subject": "Your brain, explained (keep this one)", "preview": "Your type, in one place, and what lands every Monday.", "body": [
        f"Hey {NAME},",
        "Here's your design in one place, so you never have to take the quiz again to remember it.",
        TYPE_BLOCK,
        MONDAY,
        f"BTN:Read this week's|{WEEK}",
        "Hanna",
        "PS:Hit reply and tell me the one line on your result that made you go \"okay, that's ME\" 😂",
      ]},
      {"subject": "I've never followed a plan in my life", "preview": "And it was never a discipline problem.", "body": [
        f"Hey {NAME},",
        "Confession: I have never once done what any of my plans said. I can't follow a plan without making it better, so by Wednesday it's a different plan.",
        "I never wrote in a journal. I forgot to open planners. For years I thought that meant something was wrong with me.",
        "Nothing was wrong with me. I'm a Manifesting Generator. I'm built to respond, move fast and skip steps. The planner was built for somebody else's brain.",
        "What works for mine is one card on my phone every morning that tells me exactly what to do. No wondering. Absolutely life-changing.",
        "So if your plans don't stick.... before you call yourself undisciplined, ask whose brain the plan was built for.",
        "Hanna",
        f"PS:That daily card is free if you want one. Claude builds it for you: <a href=\"{YD_PAGE}\">YOUR DAY</a>",
      ]},
      {"subject": "You could teach the class", "preview": "So why are you still not doing it?", "body": [
        f"Hey {NAME},",
        "You've done a LOT of work on yourself. The books, the courses, the coaches, maybe a therapist or two. You could teach the class.",
        "And you still do the thing you swore you'd stop doing. You still edit the big goal down into something smaller and more sensible every time somebody asks.",
        "It was never a willpower problem.",
        "Nutrition works on your body. Therapy works on your mind. Coaching works on your behaviour. Hypnotherapy works on the operating system running all three.",
        "That's why you can understand EXACTLY why you do what you do.... and still do it. Knowing lives in your head. Doing lives underneath it.",
        "Here's Kim, six months after her twelve weeks with me:",
        "Q:I was already doing everything conventional wisdom would have me do. And I still wasn't feeling like myself. Now 6 months after my 12 weeks with Hanna ended, I can look back and see these twelve weeks as pivotal weeks in my life.",
        "Tomorrow I'll tell you what those twelve weeks are.",
        "Hanna",
      ]},
      {"subject": "The real one. Not the sensible version.", "preview": "Twelve weeks, me in there with you.", "body": [
        f"Hey {NAME},",
        "You know what you want. Not the sensible version. The real one.",
        "The business, the money, the body, the race, the move, the love.... the one you shrink every time somebody asks.",
        "GO GET IT is twelve weeks, one on one, with me in there with you.",
        "- No calls to schedule around. You answer questions so specific I can record from your own words.",
        "- Every other week, a new hypnosis recording made for nobody but you, in my voice.",
        "- Every week you check in, and I send you a voice note back.",
        "- Your own room in the PRYMESTATE app holds all of it.",
        "And week by week, the noise in your head stops negotiating you down.",
        "I love working with the women who have a thousand ideas before breakfast and a business to run. If that's you, read the page. It'll tell you fast.",
        f"BTN:Is this me?|{GGI}",
        "Hanna",
      ]},
      {"subject": "3 AM", "preview": "You know the one.", "body": [
        f"Hey {NAME},",
        "You tell yourself you don't care. Until 3 AM, when it all hits at once.",
        "The goal you quietly dropped. Again. The promise to yourself you broke. Again. Another woman going and getting exactly what you wanted, and the little voice going.... why not me?",
        "Here's what I know after coaching 854 women: you're not too late, you're not too old and you're not broken. You're one piece short. And the piece isn't more knowing.",
        "Picture week 12. You stopped rehearsing that life. You're living it.",
        f"BTN:Is this me?|{GGI}",
        "If it's a no today, that's fine. Your Week, By Design still lands every Monday.",
        "Hanna",
      ]},
    ],
  },
  {
    "key": "yourday", "list_id": 33, "list": "Freebie: YOUR DAY (hannahorner.com) · EN",
    "name": "HH YOUR DAY", "offer": "Money, Mind & Business plugin",
    "emails": [
      {"subject": "Your day, on one card (start here)", "preview": "Three steps, then about an hour, once.", "body": [
        f"Hey {NAME},",
        "Here's YOUR DAY, in case the download didn't start:",
        f"BTN:Download YOUR DAY|{YD_ZIP}",
        "Three steps:",
        "- Save the file. Don't open the zip.",
        "- In Claude, go to Customize, then Skills. Tap +, choose Upload a skill and pick the file.",
        "- Start a new chat and type \"Build my day\".",
        "Check the minimum first: a paid Claude plan (Pro is enough), file creation switched on (Settings, then Capabilities) and one calendar connected.",
        "Then block about an hour, once. That's the interview, and it IS the magic. The more of HER your Claude knows, the more exact every morning gets. Even better: talk it. Tap the sound wave next to the microphone and Claude asks you every question out loud.",
        "Hanna",
        f"PS:The NSDR recording is yours too, for the afternoons your brain is fried: <a href=\"{YD_NSDR}\">play it here</a>",
      ]},
      {"subject": "Three wins. Not 27.", "preview": "How I actually use my card.", "body": [
        f"Hey {NAME},",
        "How I actually use my card, so you skip my early mistakes.",
        "I open it before I open anything else. Not Instagram. Not email. The card.",
        "I read my North Star and feel the moment it's real. Ten seconds. It sets the whole day.",
        "Then three wins. Not 27 tasks. Three, each with a time and a place, and the one that moves my goal gets my sharpest hour.",
        "And every idea that pops up during the day (you know, the thousand before breakfast) goes into the parking lot by voice. I don't chase it. It waits. If it still fits my goal after I've slept on it, it gets a yes.",
        "That last one alone saved my business from me 😅",
        "Hanna",
      ]},
      {"subject": "The undercover dopamine dealer", "preview": "And why I ordered knitting needles.", "body": [
        f"Hey {NAME},",
        "I've run my business on a fast brain for years. Perimenopause made it wild. Then AI showed up. The undercover dopamine dealer.",
        "It did a month's work in a day. And blew the lid off a thousand MORE brilliant ideas. I got NOTHING done.",
        "I actually ordered knitting needles and yarn to get myself off the screens. (Didn't work.)",
        "I didn't need more ideas. I needed focus, and I needed my Claude spending its time on the right things.",
        "The card was step one. Then I taught Claude the rest of how I run my business: the content, the emails, the sales replies, even my website. No bots. No AI twin pretending to be me. Real Claude doing the work, while I stay the human my people buy from.",
        "Tomorrow I'll show you the whole team.",
        "Hanna",
      ]},
      {"subject": "Meet your AI team", "preview": "The Claude plugin I run my business on.", "body": [
        f"Hey {NAME},",
        "YOUR DAY is one skill. Here's the whole team.",
        "Money, Mind & Business is the Claude plugin I run my business on, built with my friend Camilla Gyllensvan. Your day card ties it all together, and around it:",
        "- A content planner that holds every idea and plans your week",
        "- Your emails, written in your voice and set up in the tool you already have",
        "- Sales replies for when someone asks the price (never cold outreach)",
        "- A video editor, carousels and your free guide",
        "- A business coach: one question a day, one decision a week, an honest receipt every Friday",
        "- Build my site, for when your website is an old clunker",
        "- Human Design built in, if you want it",
        "It's a download. You pay once.",
        f"BTN:Meet your AI team|{MMB}",
        "Hanna",
        "PS:Founding price is $97 CAD until December 31. Then it's $147.",
      ]},
      {"subject": "Smart AND hard", "preview": "Not instead of.", "body": [
        f"Hey {NAME},",
        "Everybody says work smarter, not harder. I say smart AND hard.",
        "The future belongs to the people who USE AI and stay very, very human.",
        "You can hand Claude your knowledge and your skills. You can't hand it the connection with your people. That one's yours. That's why they buy from you.",
        "So let Claude do what Claude should be doing. And you go be the human.",
        f"BTN:Meet your AI team|{MMB}",
        "Not now? No problem. Your card keeps running every morning either way, and I'll see you in your inbox on Mondays.",
        "Hanna",
      ]},
    ],
  },
  {
    "key": "fed", "list_id": 32, "list": "Freebie: Claude Feeds You (hannahorner.com) · EN",
    "name": "HH Claude Feeds You", "offer": "PRYMESTATE app",
    "emails": [
      {"subject": "Claude's cooking now 🍳", "preview": "Three steps and you never ask \"what's for dinner?\" again.", "body": [
        f"Hey {NAME},",
        "Here's Claude Feeds You, in case the download didn't start:",
        f"BTN:Download the skill|{FED_ZIP}",
        "Setting it up takes two minutes:",
        "- Save the file. Keep it zipped.",
        "- In Claude, go to Customize, then Skills. Tap +, choose Upload a skill and pick the file.",
        "- In any chat, say \"feed me\".",
        "Claude asks you about ten minutes of questions (talk, don't type): your goal, your rules, your no-gos, who you're feeding and where you shop. Then it plans your week, writes the list and fills your cart. It never pays. You check the cart and hit order.",
        "For the cart part, turn on the Instacart connector in Claude, or have Claude in Chrome ready.",
        "Hanna",
        "PS:Not medical advice. If you have a medical condition, check your targets with your own practitioner.",
      ]},
      {"subject": "Never salads.", "preview": "PROTEIN. That's what we do.", "body": [
        f"Hey {NAME},",
        "People assume I live on salads. Never salads. PROTEIN. That's what we do.",
        "Dinner in my house is meat and veggies, every single night. Protein first at every meal, real whole food, slow carbs and nothing that tastes like punishment.",
        "Why protein first? Muscle. And no, losing it isn't some inevitable thing that just happens to women. Men get weaker too when they stop using it. The research is clear that lifting plus enough protein builds muscle at any age. Dr. Gabrielle Lyon has been beating that drum for years, and I'm happy to join the band 🥁",
        "So when Claude builds your week, it starts with the protein and builds the plate around it. Ask it why, any time. It'll show you the numbers.",
        "Hanna",
        "PS:Ate out last night? Tell Claude. It adjusts. No guilt, no \"cheat meals\", no lecture.",
      ]},
      {"subject": "Same calories. Different plate.", "preview": "What actually changed for me.", "body": [
        f"Hey {NAME},",
        "A few years ago I was in perimenopause, already fit, training all the time.... and the weight just kept creeping on. My brain was fog. My mood was, let's say, noticed by my family.",
        "Then I cut the carbs, upped the protein and kept the same calories. Same amount of food. Different plate.",
        "Thirty pounds of fluff came off, and it's still off two years later. But honestly? That's not the part I'd go back for. The clear head is. The energy. Being a nicer person to live with.",
        "I'm not telling you to do what I did. Your body is yours. I'm telling you food was never just about the scale.",
        "That's why Claude asks about YOUR goal before it plans a single meal.",
        "Hanna",
      ]},
      {"subject": "Where my food actually lives", "preview": "The app I run my whole human on.", "body": [
        f"Hey {NAME},",
        "Claude plans my week. But my day-to-day lives in the PRYMESTATE app.",
        "It's the app I run my whole human on, built with my co-founder Selina Leblanc:",
        "- PRYME Fuel sets your macro targets for you, and you log by photo, barcode, voice or typing",
        "- A weekly review of your food that adjusts with you",
        "- Real training planned for you: strength three times a week, plus cardio",
        "- My hypnosis library, right next to your workouts",
        "When you run a business, your body keeping up with your brain isn't a luxury. There's no big company to lean on when you're sick. Food, sleep and training are the one corner you never get to cut.",
        "$37 a month, or $320 a year.",
        f"BTN:See the app|{APP}",
        "Hanna",
      ]},
      {"subject": "A body that keeps up with your brain", "preview": "Last one about the app, promise.", "body": [
        f"Hey {NAME},",
        "Quick picture.",
        "It's 3 pm. You're not eating whatever's in the car. You're not foggy. The afternoon isn't a write-off.",
        "You trained this morning because that's just what you do now. Dinner is already planned because Claude did that on Sunday.",
        "That's not a fantasy, girlfriend. That's a system. Claude does the planning. PRYMESTATE does the training, the tracking and the recordings. You just live it.",
        f"BTN:See the app|{APP}",
        "Not the right time? No stress. Claude keeps feeding you either way, and I'll see you in your inbox on Mondays.",
        "Hanna",
        f"PS:Want to look around first? Walk around inside it for a whole day, free: <a href=\"{TRY}\">try a day</a>",
      ]},
    ],
  },
  {
    "key": "letter", "list_id": 34, "list": "Weekly letter (hannahorner.com) · EN",
    "name": "HH Weekly letter welcome", "offer": "(none, welcome only)",
    "emails": [
      {"subject": "You're on my Monday list ☕", "preview": "Here's what lands in your inbox.", "body": [
        f"Hey {NAME},",
        "You're in. Every Monday morning you get my letter.",
        "What's in it: Your Week, By Design. What your Human Design means for the week ahead: what to decide now and what to sleep on, where your time goes and how you'll probably feel. Not a horoscope. Plus whatever I'm cooking, building, training or thinking about that week. Chatty, real, never boring.",
        "Don't know your type yet? Take the quiz. About three minutes, and your section goes on top of every Monday letter.",
        f"BTN:Take the quiz|{QUIZ}",
        f"Can't wait till Monday? <a href=\"{NOTEBOOK}\">The Notebook</a> is open.",
        "Hanna",
      ]},
    ],
  },
]
