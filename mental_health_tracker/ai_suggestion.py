import os, json, urllib.request, urllib.error, re

ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "YOUR_API_KEY_HERE")

# ── Keyword clusters for ultra-specific fallback ──────────────────────────────
_KEYWORD_MAP = {
    # LOVE & RELATIONSHIPS
    ("in love","i love","fell in love","love someone","loving","i'm in love","im in love","love her","love him"): {
        "title": "Love is beautiful — here's how to make it last 💕",
        "response": (
            "Being in love is one of life's most powerful feelings — embrace it fully, "
            "but also protect your peace. True love is built on trust, honesty, and mutual respect. "
            "Don't lose yourself in the process — the best relationships are between two whole people, "
            "not two halves desperate for each other.\n\n"
            "Be loyal, be present, and communicate openly. Never fully suppress your own identity "
            "for another person — that creates resentment. Emotional dependency is different from love; "
            "love gives freedom, it doesn't cage. Cherish your partner, but also cherish yourself. "
            "A relationship that makes you a better individual is the one worth keeping. 💛"
        ),
        "tips": [
            "Communicate openly — never bottle up feelings 💬",
            "Give space and independence — love shouldn't feel like a cage 🕊️",
            "Trust completely but also trust your instincts 🧭",
            "Show appreciation in small ways every single day 🌹",
            "Never stop being friends with the person you love 🤝",
        ],
        "breathing": ["Heart breathing: breathe slowly while thinking of what you love about them 💗"],
        "motivation": [
            "The best love story is one where you grow individually while growing together 🌱",
            "True love is loyal, patient, and never has to be forced 💕",
        ],
    },
    # HEARTBREAK / BREAKUP
    ("broke up","break up","breakup","she left","he left","dumped","ended our","relationship ended","ex ","miss her","miss him"): {
        "title": "Heartbreak is real — but it won't last forever 💙",
        "response": (
            "Breakups are one of the most painful human experiences — your feelings are completely valid. "
            "It's okay to grieve the relationship and the future you imagined. Don't rush the healing process. "
            "Cry if you need to, feel everything fully, and then slowly begin to rebuild.\n\n"
            "Remember: a breakup means the relationship ran its course — it doesn't mean you're unworthy of love. "
            "Give yourself time before jumping into anything new. Reconnect with who YOU are outside of that relationship. "
            "Your wholeness was never dependent on that person — reclaim it. 💙"
        ),
        "tips": [
            "Allow yourself to grieve — don't suppress the pain 💙",
            "Avoid checking their social media, it delays healing 📵",
            "Reconnect with friends and activities you love 🌟",
            "Write down what you learned from the relationship 📓",
            "Give it time — healing is not linear but it is real ⏳",
        ],
        "breathing": ["Box breathing: inhale 4 → hold 4 → exhale 4 → hold 4. Repeat until calm 🌬️"],
        "motivation": [
            "The end of one chapter is the beginning of a better one 📖",
            "You deserve a love that doesn't require you to shrink yourself 💛",
        ],
    },
    # FUEL / CAR
    ("out of fuel","ran out of fuel","no fuel","out of petrol","no petrol","out of gas","no gas","car stopped","car broke","engine stopped"): {
        "title": "Stay calm — this is completely fixable 🚗",
        "response": (
            "Don't panic — running out of fuel is frustrating but one of the most solvable problems on the road. "
            "First, safely pull over to the side and turn on your hazard lights immediately. "
            "Then open Google Maps or any map app and search 'petrol station near me' — there's almost always one within walking distance.\n\n"
            "If you're on a highway or feel unsafe walking, call roadside assistance or a trusted contact who can bring a fuel can. "
            "Most areas have fuel delivery apps too. Stay inside your car if traffic is heavy. "
            "This will be resolved within the next hour — breathe and take it one step at a time. ⛽"
        ),
        "tips": [
            "Turn on hazard lights and pull over safely first 🚨",
            "Search 'petrol station near me' on Google Maps 📍",
            "Call roadside assistance or a friend with a fuel can ⛽",
            "Use a fuel delivery app like RescuMe if available 📱",
            "Stay inside the car if you're on a busy road 🚗",
        ],
        "breathing": ["4-4-6 breathing: in for 4, hold 4, out for 6 — calms panic instantly 🌬️"],
        "motivation": [
            "Every problem on the road has a solution — this one is simple 💪",
            "For every problem, there is a way out. You've got this 🌟",
        ],
    },
    # EXAM / STUDY
    ("exam","exams","test tomorrow","study","studying","assignment","homework","deadline","marks","results","failed exam","failed my"): {
        "title": "Academic pressure is real — let's tackle it smartly 📚",
        "response": (
            "Exam stress is one of the most common pressures students face, and it's completely valid. "
            "The key is not to study harder — it's to study smarter. Your brain retains information far better "
            "in focused short bursts than in exhausted marathon sessions.\n\n"
            "Use the Pomodoro method: 25 minutes of deep focus, 5 minute break, repeat. "
            "Write down the 3-5 most important topics and prioritise them. Most importantly — "
            "get at least 7 hours of sleep before the exam. Sleep consolidates memory better than any last-minute cramming. "
            "You've prepared more than you think. Trust the process. 🎯"
        ),
        "tips": [
            "Pomodoro: 25 min focused study, 5 min break ⏱️",
            "Write down only the 3 most important topics and focus there 📝",
            "Sleep 7+ hours — memory consolidates during sleep 😴",
            "Drink water every 30 minutes — dehydration kills focus 💧",
            "Review, don't re-read — test yourself on what you know 🧠",
        ],
        "breathing": ["Before the exam: 4-7-8 breathing — in 4, hold 7, out 8 🌬️"],
        "motivation": [
            "You've survived every difficult exam before this one 💪",
            "Preparation + rest + belief = performance. You have all three 🌟",
        ],
    },
    # JOB / WORK STRESS
    ("lost my job","lost job","fired","laid off","no job","unemployed","job interview","interview tomorrow","boss","work stress","too much work","overworked"): {
        "title": "Work pressure is real — but you have more options than it feels 💼",
        "response": (
            "Whether you've lost a job or are overwhelmed at work, this feeling of pressure is one of the hardest to carry. "
            "But here's the truth: your value is not defined by your employment status or your workload. "
            "If you've lost a job — this is not the end. Many people have used this moment as the catalyst to find something better.\n\n"
            "Update your LinkedIn profile today. Reach out to 3 people in your network. "
            "If you're overwhelmed at work — draw boundaries. Not everything on your plate is equally urgent. "
            "Prioritise the top 2-3 tasks and let the rest wait. One step at a time always beats paralysis. 💼"
        ),
        "tips": [
            "Update your LinkedIn and CV immediately if job hunting 💼",
            "Reach out to 3 contacts in your network today 📧",
            "Prioritise top 2-3 tasks — not everything is equally urgent 📋",
            "Set a hard stop time for work to protect your mental health ⏰",
            "Check Indeed, LinkedIn Jobs and Glassdoor for openings 🔍",
        ],
        "breathing": ["Square breathing: 4 in → 4 hold → 4 out → 4 hold. Resets work anxiety 🟦"],
        "motivation": [
            "Every setback in your career has redirected someone to something better 🚀",
            "Your skills don't disappear when a job does — they come with you 💪",
        ],
    },
    # MONEY / FINANCIAL
    ("no money","broke","financial","debt","bills","can't pay","rent","loan","afford","money problems","financial stress"): {
        "title": "Financial stress is heavy — but clarity always helps 💰",
        "response": (
            "Money stress is one of the most consuming forms of anxiety because it touches every part of daily life. "
            "The first step is always to get a clear, honest picture of your situation — "
            "write down your income and every expense. When it's in your head it feels overwhelming; "
            "on paper it becomes manageable.\n\n"
            "Look for one expense to cut this week. Explore any government schemes or community support available. "
            "If you have debt, prioritise the highest-interest one first. Most importantly — "
            "remember that financial situations are temporary. They change. People recover from far worse. "
            "You are not your bank account. 💛"
        ),
        "tips": [
            "Write down all income and expenses honestly — clarity is power 📊",
            "Identify one expense to cut immediately 💸",
            "Look for local government aid or community support schemes 🏛️",
            "Tackle highest-interest debt first (avalanche method) 📉",
            "Search for freelance or part-time income sources online 💻",
        ],
        "breathing": ["Slow belly breathing: 4 in, 6 out — reduces financial anxiety cortisol 🌬️"],
        "motivation": [
            "Financial situations are always temporary — your resilience is permanent 💛",
            "Many people have rebuilt from zero. You can too 🌟",
        ],
    },
    # FAMILY FIGHT / CONFLICT
    ("fight with","argument with","fighting with","angry at mom","angry at dad","family conflict","parents","siblings","argument at home"): {
        "title": "Family conflict is painful — space and calm are your best tools 🏠",
        "response": (
            "Arguments with family hurt more than most conflicts because the bond runs so deep. "
            "When emotions are high, nothing productive comes from continuing the conversation — "
            "the first thing to do is give everyone 30-60 minutes of space before attempting to resolve anything.\n\n"
            "When you're ready to talk again, lead with how YOU feel — not what THEY did wrong. "
            "'I felt hurt when...' lands very differently from 'You always...' "
            "The goal of the conversation should be understanding, not winning. "
            "Family bonds are stronger than any single argument. Give it time. 💙"
        ),
        "tips": [
            "Take 30-60 minutes apart before continuing the conversation 🕐",
            "Write down what you want to say first so you say it clearly 📝",
            "Use 'I feel' statements, not 'You always' accusations 💬",
            "Focus on the issue, not the person's character 🎯",
            "Remember: the goal is resolution, not victory 🤝",
        ],
        "breathing": ["4-7-8 breathing: in 4, hold 7, out 8 — fastest anger/tension reducer 🌬️"],
        "motivation": [
            "The strongest families are not those who never fight — but those who always repair 💛",
            "One argument doesn't erase years of love 🌟",
        ],
    },
    # LONELINESS
    ("lonely","alone","no friends","isolated","no one to talk","nobody cares","feel invisible","left out"): {
        "title": "You're not as alone as it feels right now 🤝",
        "response": (
            "Loneliness is one of the most painful human experiences — the feeling of being surrounded by a world "
            "but disconnected from it. What you're feeling is real, and you deserve connection. "
            "But here's something important: loneliness often lies to you about how permanent it is.\n\n"
            "Start with the smallest possible action: send one text, go to one public place, join one online community "
            "around something you love. Connection rarely arrives in a flood — it trickles in through small, "
            "consistent actions. The fact that you're aware of your loneliness means you deeply value connection — "
            "that's a strength, not a weakness. Use it. 🤝"
        ),
        "tips": [
            "Send one text to anyone today — even just 'hey, how are you?' 📱",
            "Go somewhere public: café, library, park — proximity to people helps 🌳",
            "Join an online community around a hobby you enjoy 💻",
            "Volunteer somewhere — fastest way to meet genuine people 🙌",
            "Consider a pet — the bond is real and combats loneliness 🐾",
        ],
        "breathing": ["Heart-focused breathing: breathe slowly while imagining warmth around your chest 💗"],
        "motivation": [
            "One genuine connection changes everything. Go find it 🌟",
            "You have more to offer someone than loneliness makes you believe 💛",
        ],
    },
    # ANXIETY / PANIC
    ("anxiety","anxious","panic attack","panicking","can't breathe","nervous","overthinking","scared of","worried about","dread","spiraling"): {
        "title": "You are safe right now — let's ground you 🌿",
        "response": (
            "Anxiety feels very real and very physical — your heart races, your thoughts spiral, "
            "your body prepares for a threat that often isn't there. This is your nervous system being overprotective, "
            "not a sign that something terrible is actually happening.\n\n"
            "The fastest way to interrupt an anxiety spiral is to ground yourself in the present moment. "
            "Name 5 things you can see right now. Feel your feet on the floor. Breathe slowly — "
            "a long exhale activates your parasympathetic nervous system and signals safety to your brain. "
            "This feeling WILL pass. It always has before. You are stronger than this moment. 🌿"
        ),
        "tips": [
            "5-4-3-2-1 ground: name 5 things you see, 4 you hear, 3 you can touch 🌍",
            "Feel your feet flat on the floor — this anchors you to the present ⬇️",
            "Splash cold water on your face — activates the dive reflex, slows heart rate 💧",
            "Write down your exact worry — externalising it reduces its power 📝",
            "Remind yourself: anxiety is a feeling, not a fact 🧠",
        ],
        "breathing": ["Physiological sigh: double inhale through nose, then long slow exhale through mouth 😮‍💨"],
        "motivation": [
            "You have survived every anxious moment that came before this one 💪",
            "Anxiety lies — your actual situation is survivable 🌟",
        ],
    },
    # DEPRESSION / HOPELESS
    ("depressed","depression","hopeless","no point","no purpose","worthless","empty inside","can't get up","don't want to","numb","lost all interest"): {
        "title": "You matter — and this darkness is not permanent 💛",
        "response": (
            "Depression is not weakness and it is not permanent — it is a heavy condition that makes everything "
            "feel impossible and colourless. The lie it tells you loudest is that it will always feel this way. It won't.\n\n"
            "You don't need to solve everything today. Set the smallest possible goal for the next hour: "
            "drink a glass of water, step outside for 5 minutes, send one message to someone you trust. "
            "These tiny acts matter more than they seem — they interrupt the inertia. "
            "Please also consider speaking to a professional; therapy and support can genuinely change the trajectory. "
            "You deserve that support. You are worth fighting for. 💛"
        ),
        "tips": [
            "Set one tiny goal for the next 60 minutes — just one 🎯",
            "Step outside for 5 minutes of daylight — it genuinely helps 🌤️",
            "Reach out to one trusted person today, even briefly 📱",
            "Avoid alcohol — it deepens depressive episodes 🚫",
            "Consider speaking to a therapist or counsellor 🏥",
        ],
        "breathing": ["Slow 4-6 breathing: in for 4, out for 6 — 10 times. Eases the heaviness 🌬️"],
        "motivation": [
            "Depression lies. You have more worth than it tells you 💛",
            "Getting through today is enough. That is genuine courage 🌟",
        ],
    },
    # HAPPY / GOOD NEWS
    ("so happy","feel great","amazing day","wonderful","best day","good news","got the job","got accepted","we won","celebration","achieved","promoted"): {
        "title": "This is your moment — own it completely! 🌟",
        "response": (
            "What a feeling! Genuine happiness and positive moments are worth fully savouring — "
            "don't rush past this. Take a moment to actually feel it, not just move on to the next thing.\n\n"
            "The best thing you can do with positive energy is direct it intentionally. "
            "Celebrate properly, share the joy with people you love, and write down what led to this moment "
            "so you can revisit it on harder days. Use this momentum — when you're feeling this good, "
            "you have the clarity and energy to take one bold step toward your next goal. "
            "Life is giving you a green light today. Use it. ✨"
        ),
        "tips": [
            "Actually stop and celebrate — don't rush to the next thing 🎉",
            "Share this joy with someone who deserves to hear it 📱",
            "Write down what made this happen so you can repeat it 📓",
            "Use this momentum to take one bold next step 🚀",
            "Let this moment remind you what you're capable of 🌟",
        ],
        "breathing": ["Deep joyful breaths: slow in for 5, slow out for 5 — anchor the feeling 🌬️"],
        "motivation": [
            "This is proof of what's possible for you — remember this feeling 🌟",
            "Happiness shared is happiness doubled. Share it today 💛",
        ],
    },
    # GRIEF / LOSS
    ("someone died","passed away","lost my","death","funeral","grieving","grief","miss them","died"): {
        "title": "Grief is the price of love — and it is honourable 🤍",
        "response": (
            "Losing someone you love is one of the heaviest things a human being can carry. "
            "There is no timeline for grief, no right way to do it, and no shortcut through it. "
            "What you're feeling — the waves of sadness, the disbelief, the anger — all of it is valid.\n\n"
            "Be very gentle with yourself right now. Let people in if you can. "
            "Grief is not something to push through quickly; it is something to move through slowly, with care. "
            "The love you had for that person doesn't disappear — it transforms into memory, gratitude, and legacy. "
            "Honour them by allowing yourself to heal. 🤍"
        ),
        "tips": [
            "Allow yourself to grieve without judging the timeline 🤍",
            "Let at least one trusted person be with you or near you 🤝",
            "Eat and drink water even when you don't feel like it 💧",
            "Look at photos, share memories — remembering is part of healing 🖼️",
            "Consider a grief counsellor if the weight feels unmanageable 🏥",
        ],
        "breathing": ["Gentle slow breathing: simply notice each breath with no force 🌬️"],
        "motivation": [
            "Grief is love with nowhere to go — it is not weakness 💛",
            "Healing is not forgetting. It's learning to carry them with you 🤍",
        ],
    },
    # STRESSED / OVERWHELMED
    ("so stressed","overwhelmed","too much","can't handle","falling apart","too many","no time","deadline","pressure","burnout","burned out"): {
        "title": "You're overwhelmed — let's bring it down one step at a time 🧘",
        "response": (
            "When everything demands your attention at once, your brain goes into overload and decision-making collapses. "
            "This is not failure — this is a system that needs to be reset.\n\n"
            "Stop trying to manage everything simultaneously. Get a piece of paper and list every single thing "
            "stressing you out. Then cross off everything you cannot control. "
            "From what remains — pick just ONE thing to focus on for the next 30 minutes. "
            "Progress on one thing beats paralysis on ten. Your overwhelm is temporary. Your capacity is real. 🧘"
        ),
        "tips": [
            "Write down everything — externalising stress reduces its power 📝",
            "Cross off things you cannot control right now 🚫",
            "Pick ONE task for the next 30 minutes only ⏱️",
            "Take a 5-minute walk outside — resets the nervous system 🌿",
            "Say no to one non-urgent thing today 🛑",
        ],
        "breathing": ["Box breathing: 4 in → 4 hold → 4 out → 4 hold. Repeat 4 cycles 🟦"],
        "motivation": [
            "You don't have to do everything — just the next right thing 💡",
            "You've handled hard days before. This is another one you'll get through 💪",
        ],
    },
    # TIRED / EXHAUSTED
    ("so tired","exhausted","no energy","drained","can't sleep","insomnia","haven't slept","fatigued","worn out"): {
        "title": "Your body is asking for care — listen to it 😴",
        "response": (
            "Exhaustion — physical or emotional — is your body's most honest signal. "
            "It's not asking for more productivity; it's demanding recovery. "
            "Pushing through sustained fatigue always costs more than it gives.\n\n"
            "If you can take a 20-minute nap, do it now — it resets cognitive function better than coffee. "
            "If sleep has been poor, prioritise ruthlessly: drop what's non-essential, "
            "cut screens an hour before bed, and keep your sleep time consistent. "
            "Rest is not laziness — it is the foundation everything else is built on. "
            "You cannot pour from an empty cup. Refill it. 🔋"
        ),
        "tips": [
            "Take a 20-minute nap now if possible — set a timer 😴",
            "Cut screens 1 hour before bed — blue light disrupts sleep 📵",
            "Drink 2 glasses of water — dehydration causes fatigue 💧",
            "Do legs-up-the-wall pose for 10 minutes — restores energy 🧘",
            "Drop one non-essential task today — protect your energy ⚡",
        ],
        "breathing": ["4-4-4 rhythmic breathing — in 4, hold 4, out 4. Restores calm energy 🌬️"],
        "motivation": [
            "Rest is productive. Recovery is how you come back stronger 🔋",
            "Taking care of your energy is the most important work you can do 💛",
        ],
    },
    # ANGRY
    ("so angry","furious","rage","hate","livid","fuming","can't believe","how dare","betrayed","they lied","cheated on"): {
        "title": "Your anger is valid — channel it wisely 🔥",
        "response": (
            "Anger is one of the most powerful human emotions and it is completely valid — especially when "
            "it comes from injustice, betrayal, or disrespect. But acting from the peak of anger rarely leads "
            "to the outcome you actually want.\n\n"
            "Give yourself 10-15 minutes before responding to whatever triggered this. "
            "Go for a brisk walk, write everything you want to say in a document (don't send it yet), "
            "or splash cold water on your face. When the initial heat passes, your thinking will be clearer "
            "and your actions will be far more effective. Controlled anger is power. Unchecked anger is usually self-harm. 🔥"
        ),
        "tips": [
            "Wait 10-15 minutes before responding or acting 🕐",
            "Write exactly what you feel in a private document first 📝",
            "Brisk walk or exercise burns through the adrenaline 🏃",
            "Splash cold water on face — reduces heart rate fast 💧",
            "Identify what boundary was crossed and how to address it calmly 🧭",
        ],
        "breathing": ["4-7-8: in 4, hold 7, out 8 — proven to reduce anger response quickly 🌬️"],
        "motivation": [
            "Controlled anger is power. Use it strategically, not impulsively 💪",
            "You're stronger than this moment — respond, don't react 🌟",
        ],
    },
}

# Mood-level fallback with rich, deep responses
_MOOD_DEEP = {
    "Happy": {
        "title": "You're glowing — make the most of this energy! 🌟",
        "response": (
            "Genuine happiness is rare and precious — don't let it slip by unacknowledged. "
            "Take a moment to actually feel it, notice what's working in your life right now, "
            "and be grateful for it. Happiness shared multiplies; use this energy to lift someone else today.\n\n"
            "Also use this clarity — when you're in a positive state, your decision-making is sharpest. "
            "It's a great time to take on something you've been putting off, make a bold plan, "
            "or have a conversation you've been avoiding. You're operating at your best. ✨"
        ),
        "tips": ["Savour the moment — don't rush past it 🌟", "Share your happiness with someone who needs it 💛",
                 "Use this energy to start something you've been delaying 🚀", "Write down what made today great 📓"],
        "breathing": ["Joyful breathing: slow deep in for 5, out for 5 — anchor this feeling 🌬️"],
        "motivation": ["This is your natural state. Remember it on harder days 🌟", "Happiness is a signal you're aligned with what matters 💛"],
    },
    "Sad": {
        "title": "It's okay to not be okay — be gentle with yourself 💙",
        "response": (
            "Sadness is one of the most human emotions — it means you care deeply about something. "
            "Don't fight it or push it away; that only prolongs it. Let yourself feel it fully, "
            "in a safe environment, without judgement.\n\n"
            "The most important thing right now is not to isolate. Reach out to one person — "
            "you don't have to explain everything, just be near someone. Do one small comforting thing for yourself. "
            "This sadness will not last forever, even though it feels permanent right now. "
            "You have moved through difficult feelings before. You will move through this one too. 💙"
        ),
        "tips": ["Let yourself cry — it's physiologically healing 🌧️", "Reach out to one trusted person today 📱",
                 "Do one small comforting thing for yourself ☕", "Avoid isolating — proximity to others helps even silently 🌳"],
        "breathing": ["Box breathing: 4 in → 4 hold → 4 out → 4 hold. Slows the emotional spiral 🟦"],
        "motivation": ["This feeling is temporary. You are not 💛", "Every wave of sadness recedes. Hold on 🌊"],
    },
    "Angry": {
        "title": "Your anger is valid — use it wisely 🔥",
        "response": (
            "Anger is valid — it often signals that something important to you has been violated. "
            "The question is never whether your anger is justified, but what you do with it.\n\n"
            "Step away for 10-15 minutes before reacting. Write out everything you feel. "
            "Controlled anger, directed at the right target at the right time, is power. "
            "Uncontrolled anger usually hurts you more than the person who caused it. "
            "Breathe, think, then act. 🔥"
        ),
        "tips": ["Step away for 10 minutes before responding 🕐", "Write it all out in private first 📝",
                 "Physical exercise burns the adrenaline 🏃", "Identify exactly what boundary was crossed 🧭"],
        "breathing": ["4-7-8 breathing: in 4 → hold 7 → out 8. Fastest anger reducer proven 🌬️"],
        "motivation": ["Respond, don't react. That's where your power is 💪", "You're in control of your actions — always 🌟"],
    },
    "Stressed": {
        "title": "One thing at a time — you can only do your best 🧘",
        "response": (
            "Stress is your brain's signal that it cares — but too much of it collapses the very thinking "
            "you need to solve problems. When everything feels urgent, nothing gets done.\n\n"
            "Write down every single stressor. Cross off what you cannot control. "
            "From what remains, pick the ONE most important thing and spend 30 minutes only on that. "
            "You cannot eat an elephant whole — one bite at a time always works. "
            "Your capacity is real. Your overwhelm is temporary. 🧘"
        ),
        "tips": ["Write down every stressor — get it out of your head 📝", "Cross off what you cannot control 🚫",
                 "Focus on ONE task for 30 minutes ⏱️", "Take a 5-minute walk — resets everything 🌿"],
        "breathing": ["Box breathing: 4 in → 4 hold → 4 out → 4 hold. 4 cycles 🟦"],
        "motivation": ["Just the next right thing. That's all 💡", "You've handled hard days before. Here comes another win 💪"],
    },
    "Anxious": {
        "title": "You are safe right now — let's ground you 🌿",
        "response": (
            "Anxiety is your nervous system being overprotective — it's preparing you for a threat that, "
            "in most cases, isn't actually present in this moment. The physical symptoms are real but the "
            "catastrophe your mind is predicting usually isn't.\n\n"
            "Ground yourself in the present: name 5 things you can see, feel your feet on the floor, "
            "and take a long slow exhale. The exhale activates your parasympathetic nervous system — "
            "the system that signals safety. You have survived every anxious moment you've ever had. "
            "This one is no different. 🌿"
        ),
        "tips": ["5-4-3-2-1 grounding: see 5, hear 4, touch 3, smell 2, taste 1 🌍", "Feel feet flat on the floor ⬇️",
                 "Cold water on face — activates dive reflex, slows heart 💧", "Write the exact worry down — reduces its power 📝"],
        "breathing": ["Physiological sigh: double inhale through nose, long exhale through mouth 😮‍💨"],
        "motivation": ["Anxiety lies. Your actual situation is survivable 🌿", "You've gotten through every anxious moment before 💪"],
    },
    "Depressed": {
        "title": "This darkness is not permanent — you matter 💛",
        "response": (
            "Depression is not weakness and it is not your fault. It is a heavy condition that distorts "
            "perception — making permanent what is temporary, making hopeless what is possible.\n\n"
            "You don't need to fix everything today. Set the smallest possible goal for the next hour. "
            "Drink water. Step outside for 5 minutes. Send one message. These tiny acts interrupt the inertia "
            "and prove to your brain that movement is possible. Please reach out to someone — "
            "a friend, a counsellor, a helpline. You deserve support. You are worth fighting for. 💛"
        ),
        "tips": ["One tiny goal for the next 60 minutes only 🎯", "5 minutes of daylight outside — genuinely helps 🌤️",
                 "Reach out to one person today 📱", "Speak to a counsellor or therapist if possible 🏥"],
        "breathing": ["Slow 4-6 breathing: in 4, out 6 — 10 times. Eases the heaviness 🌬️"],
        "motivation": ["Depression lies. You have more worth than it tells you 💛", "Getting through today is enough. That is real courage 🌟"],
    },
    "Lonely": {
        "title": "Connection is closer than it feels right now 🤝",
        "response": (
            "Loneliness is painful not because you are broken, but because you are human — "
            "connection is a fundamental need, like water and air. What loneliness often lies about "
            "is how permanent it is and how impossible connection feels.\n\n"
            "Start with the smallest action: send one text today. Go to one public place. "
            "Join one online community around something you genuinely love. Connection rarely arrives in a flood — "
            "it trickles in through small, consistent steps. The fact that you long for connection "
            "means you have real love to give. Someone out there needs exactly that. 🤝"
        ),
        "tips": ["Send one text today — even just 'hey' counts 📱", "Go somewhere public: café, park, library 🌳",
                 "Join an online community around a hobby 💻", "Volunteer — fastest way to meet real people 🙌"],
        "breathing": ["Heart-focused breathing: slow breath while imagining warmth around your chest 💗"],
        "motivation": ["One real connection changes everything 🌟", "You have love to give — go find where it belongs 💛"],
    },
    "Tired": {
        "title": "Rest is not laziness — it's essential maintenance 🔋",
        "response": (
            "Your body and mind are sending you the clearest possible signal: they need recovery. "
            "In a world that glorifies being busy, rest feels like failure. It isn't. "
            "Rest is the foundation everything productive is built on.\n\n"
            "A 20-minute power nap resets cognitive function better than most interventions. "
            "Drink water — dehydration is a primary cause of fatigue. Drop one non-essential task today. "
            "You cannot pour from an empty cup. Prioritise your energy like the finite resource it is. 🔋"
        ),
        "tips": ["20-minute power nap — set a timer right now 😴", "Drink 2 glasses of water immediately 💧",
                 "Cut screens 1 hour before bed tonight 📵", "Drop one non-essential task today ⚡"],
        "breathing": ["4-4-4 rhythmic breathing — in 4, hold 4, out 4. Restores calm energy 🌬️"],
        "motivation": ["Rest is productive. Recovery is how champions come back 🔋", "Protecting your energy is the most important work 💛"],
    },
    "Excited": {
        "title": "This energy is electric — use it well! ✨",
        "response": (
            "Excitement is one of the most powerful states your mind can be in — "
            "your focus is sharp, your creativity is high, and your motivation is through the roof. "
            "Don't let this energy just evaporate into restless anticipation.\n\n"
            "Channel it into action right now. Write down the one concrete step you can take today "
            "toward what's exciting you. Share the news with someone who will genuinely celebrate with you. "
            "Excitement shared grows; excitement bottled up turns to anxiety. Ride this wave with intention. ✨"
        ),
        "tips": ["Take one concrete action toward what excites you TODAY ⚡", "Share with someone who will celebrate genuinely 🎉",
                 "Write down the plan while motivation is high 📓", "Protect this energy — avoid time-wasters today 🛡️"],
        "breathing": ["Steady 4-4 breathing: in 4, out 4 — keeps you grounded while excited 🌬️"],
        "motivation": ["Excitement is a green light from the universe — go 🚀", "This feeling is proof of what's possible for you ✨"],
    },
    "Motivated": {
        "title": "You're locked in — protect this energy and act now! 💪",
        "response": (
            "Motivation is precious and fleeting — when it arrives, the only right response is action. "
            "Don't spend this state planning excessively, organising your desk, or thinking about thinking. "
            "Start immediately on the most important thing.\n\n"
            "Put your phone face down. Set a 45-minute deep work timer. Remove every distraction you can see. "
            "Motivation follows action as much as it precedes it — "
            "the more you do right now, the more momentum you'll build. "
            "This is your window. Use every minute of it. 💪"
        ),
        "tips": ["Start on the most important thing RIGHT NOW ⚡", "Phone face-down, 45-minute deep work timer ⏱️",
                 "Remove every visible distraction 🧹", "Reward yourself after — it reinforces the cycle 🎯"],
        "breathing": ["Power breath: sharp in 4, sharp out 4 — activates focus mode 🔥"],
        "motivation": ["Discipline today. Freedom tomorrow 🗓️", "You're becoming the person your goals require 🚀"],
    },
    "Bored": {
        "title": "Boredom is creativity waiting for direction — use it 🎨",
        "response": (
            "Boredom is not emptiness — it's a signal that your brain is under-stimulated and actively "
            "seeking something meaningful. That restless feeling? That's creative energy with nowhere to go.\n\n"
            "Use it. Pick up something you've been meaning to try. Go somewhere you've never been. "
            "Call someone you haven't spoken to in months. Create something, even if it's imperfect. "
            "Boredom treated as an enemy becomes misery; boredom treated as an invitation becomes adventure. "
            "What's one thing you've always wanted to try but kept putting off? Now is the time. 🎨"
        ),
        "tips": ["Try one thing you've been putting off — start it now 🎨", "Go somewhere new, even just a different café 🗺️",
                 "Call someone you haven't spoken to in a long time 📞", "Create something — write, draw, cook, build 🛠️"],
        "breathing": ["Energising breath: quick sharp in and out — wakes up the mind 🌬️"],
        "motivation": ["Boredom is a blank canvas. What will you paint? 🖌️", "One curious step is all an adventure needs 🚀"],
    },
    "Fear": {
        "title": "You are safe — courage is not the absence of fear 🦁",
        "response": (
            "Fear is your oldest protective instinct — it kept humans alive for millennia. "
            "But in the modern world, most fears are not life-or-death threats. "
            "They are uncertainty, judgment, failure, and loss — real, but survivable.\n\n"
            "Name your fear specifically — what exactly are you afraid of? "
            "Vague fear is overwhelming; named fear is manageable. Then ask: what's the realistic worst case? "
            "And can you survive it? Almost always, the answer is yes. "
            "Courage is not feeling fearless — it's moving forward despite the fear. "
            "You've done that before. You can do it again. 🦁"
        ),
        "tips": ["Name the fear specifically — write it down exactly 📝", "5-4-3-2-1 grounding to return to the present 🌍",
                 "Ask: what's the realistic worst case? Can I survive it? 🧭", "Talk to someone you trust about it 🤝"],
        "breathing": ["Physiological sigh: double inhale nose, long exhale mouth — fastest fear reset 😮‍💨"],
        "motivation": ["Every fear you face loses a little power over you 💪", "Courage is a decision, not a feeling 🦁"],
    },
    "Confused": {
        "title": "Clarity comes from slowing down — let's think through this 🤔",
        "response": (
            "Confusion feels uncomfortable, but it's actually a sign that your brain is working hard "
            "to process something complex. The solution is almost never to think faster — it's to slow down.\n\n"
            "Write down exactly what you know, and exactly what you don't. "
            "Often the act of writing exposes that the confusion is actually about one specific unknown, "
            "not everything at once. Then seek clarity on that one thing — ask someone, search specifically, "
            "or take a short break and return with fresh eyes. "
            "Confusion is temporary. Clarity is always available. 🤔"
        ),
        "tips": ["Write what you know vs what you don't — on paper 📝", "Identify the ONE core unknown causing confusion 🎯",
                 "Ask one specific person for their perspective 🗣️", "Short break, then return with fresh eyes 🌿"],
        "breathing": ["Slow 4-6 breathing: in 4, out 6 — calms the mental noise 🌬️"],
        "motivation": ["Confusion is not stupidity — it's thinking working overtime 🧠", "Clarity always follows if you slow down enough 🌟"],
    },
    "Neutral": {
        "title": "A calm, clear day is a powerful foundation 🙂",
        "response": (
            "Feeling neutral or balanced might seem unremarkable, but it's actually one of your most "
            "valuable states — your thinking is clear, your emotions aren't pulling you in any direction, "
            "and you have full access to your best judgment.\n\n"
            "Use this clarity deliberately. It's the perfect state to make an important decision, "
            "plan something meaningful, have a conversation you've been putting off, "
            "or start building a habit you've been meaning to build. "
            "Ordinary days, used well, compound into extraordinary outcomes. 🙂"
        ),
        "tips": ["Use this clarity to make one important decision 🎯", "Plan something you've been putting off 📅",
                 "Check in with someone you haven't spoken to recently 📱", "Build one small habit today — consistency beats intensity 🌱"],
        "breathing": ["Mindful breathing: simply notice each breath for 5 minutes 🌬️"],
        "motivation": ["Consistency on ordinary days creates extraordinary results 🌟", "Calm is a superpower — use it today 🙂"],
    },
}


def _match_keywords(text_lower: str):
    for keys, data in _KEYWORD_MAP.items():
        for k in keys:
            if k in text_lower:
                return data
    return None


def get_ai_suggestion(user_input: str, detected_mood: str) -> dict:
    """Try Anthropic API first, fall back to rich keyword/mood system."""
    if ANTHROPIC_API_KEY and ANTHROPIC_API_KEY != "YOUR_API_KEY_HERE":
        result = _call_api(user_input, detected_mood)
        if result:
            return result
    return _smart_fallback(user_input, detected_mood)


def _call_api(user_input: str, mood: str) -> dict | None:
    prompt = f"""You are a warm, deeply empathetic mental health companion — like a wise, caring friend who gives REAL, specific, human advice. Never sound clinical or robotic.

The user said: "{user_input}"
Detected emotion: {mood}

Write a JSON object (no markdown, no extra text) with exactly these keys:

{{
  "title": "A catchy, warm 6-8 word headline for their situation with an emoji",
  "response": "3-5 sentences. First acknowledge their exact situation warmly. Then give SPECIFIC, practical, human advice tailored to what they said. Sound like a wise friend who truly understands. Include real actionable steps. Be warm, real, and encouraging. No generic phrases.",
  "tips": ["5 specific practical tips tailored to their exact situation"],
  "breathing": ["One specific breathing technique with exact counts"],
  "motivation": ["Two short, powerful, situation-specific motivational lines"]
}}

Rules:
- Be HYPER specific to what they said. If they mentioned love, talk about love specifically.
- Give REAL advice people actually find helpful, not platitudes
- Sound human and warm, never like a chatbot
- Tips must be actionable and specific, not generic
- Keep each tip under 15 words
"""
    payload = json.dumps({
        "model": "claude-haiku-4-5-20251001",
        "max_tokens": 800,
        "messages": [{"role": "user", "content": prompt}]
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=payload,
        headers={"Content-Type": "application/json", "x-api-key": ANTHROPIC_API_KEY, "anthropic-version": "2023-06-01"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            raw  = body["content"][0]["text"].strip().replace("```json","").replace("```","").strip()
            data = json.loads(raw)
            return {
                "title":              data.get("title", ""),
                "mood_suggestion":    data.get("response", ""),
                "relaxation_tip":     data.get("tips", []),
                "breathing_exercise": data.get("breathing", []),
                "motivational_quote": data.get("motivation", []),
            }
    except Exception:
        return None


def _smart_fallback(user_input: str, mood: str) -> dict:
    text_lower = user_input.lower()
    data = _match_keywords(text_lower) or _MOOD_DEEP.get(mood, _MOOD_DEEP["Neutral"])
    return {
        "title":              data.get("title", "Here for you 💙"),
        "mood_suggestion":    data.get("response", ""),
        "relaxation_tip":     data.get("tips", [])[:4],
        "breathing_exercise": data.get("breathing", []),
        "motivational_quote": data.get("motivation", []),
    }
