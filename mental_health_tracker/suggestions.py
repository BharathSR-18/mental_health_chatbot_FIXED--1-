import random

_DATA = {
    "happy": {
        "suggestion": "Wonderful! Keep nurturing that positive energy. 😊",
        "relaxation": [
            "Take a gratitude walk and notice the beauty around you 🌞",
            "Share your happiness — call a friend or loved one 📞",
            "Write down three things you're grateful for today 📓",
            "Listen to your favourite uplifting playlist 🎵",
        ],
        "breathing": [
            "Joyful breathing: inhale for 4 counts, exhale slowly for 6 🌬️",
            "Deep diaphragm breaths to anchor the happiness 💛",
        ],
        "motivation": [
            "Happiness is contagious — spread it wherever you go! 🌟",
            "This positive energy is fuel — use it to pursue a goal today 💪",
            "Document this feeling so you can revisit it on harder days 📖",
        ],
    },
    "sad": {
        "suggestion": "It's okay to feel sad. Be gentle with yourself. 💙",
        "relaxation": [
            "Allow yourself to cry — it's healing 🌧️",
            "Sit quietly with a warm drink and a cosy blanket ☕",
            "5-minute guided meditation to calm the mind 🧘",
            "Watch or read something comforting and familiar 📺",
        ],
        "breathing": [
            "Box breathing: inhale 4 → hold 4 → exhale 4 → hold 4 🟦",
            "Slow belly breaths: in for 4, out for 8 — activates calm 🌬️",
        ],
        "motivation": [
            "This feeling is temporary. Brighter days are ahead. 💛",
            "Reaching out to one person today can shift everything 🤝",
            "Small acts of self-care matter more than you think 🌿",
        ],
    },
    "angry": {
        "suggestion": "Take a step back and breathe. You are stronger than this moment. 😌",
        "relaxation": [
            "Go for a brisk walk to release the tension 🏃",
            "Write down exactly what made you angry — then close the notebook 📓",
            "Cold water on your face and wrists can quickly calm the nervous system 💧",
            "Put on soothing music and sit away from the trigger 🎵",
        ],
        "breathing": [
            "4-7-8 technique: inhale 4 → hold 7 → exhale 8 — proven anger reducer 🌬️",
            "Box breathing: in 4 → hold 4 → out 4 → hold 4 🟦",
        ],
        "motivation": [
            "Channel this energy into something constructive 💪",
            "Responding thoughtfully beats reacting impulsively, every time 🧠",
            "Your calm is your superpower in difficult moments ✨",
        ],
    },
    "stressed": {
        "suggestion": "One task at a time. You can only do your best right now. 🧘",
        "relaxation": [
            "Write a prioritised to-do list — externalise the pressure 📝",
            "Take a 10-minute break away from screens 🌿",
            "Progressive muscle relaxation: tense and release each muscle group 💪",
            "A short nap (20 min) can reset your focus 😴",
        ],
        "breathing": [
            "Slow belly breathing: 4 in, 4 hold, 6 out — signals safety to your brain 🌬️",
            "Alternate nostril breathing for 2 minutes to reduce cortisol 🔄",
        ],
        "motivation": [
            "You don't have to do everything — just the next right thing 💡",
            "Progress, not perfection. One step forward is enough today 🚶",
            "You've navigated hard days before. You'll navigate this one too 🌟",
        ],
    },
    "anxious": {
        "suggestion": "Breathe slowly. You are safe right now. 🌿",
        "relaxation": [
            "5-4-3-2-1 grounding: name 5 things you see, 4 you hear, 3 you can touch 🌍",
            "Hold something cold or textured to anchor yourself in the present 🧊",
            "Gentle yoga stretches for 10 minutes 🧘",
            "Step outside for fresh air if possible 🌬️",
        ],
        "breathing": [
            "Physiological sigh: double inhale through nose, long exhale through mouth — fastest anxiety reset 😮‍💨",
            "4-7-8 breathing: inhale 4 → hold 7 → exhale 8 🌬️",
        ],
        "motivation": [
            "Anxiety is a signal, not a sentence. You can act despite it 💪",
            "Every anxious thought you've survived proves how resilient you are 🌟",
            "This moment will pass. Focus on right now, not what-ifs 🌿",
        ],
    },
    "depressed": {
        "suggestion": "Please talk to someone you trust. You are not alone. 💛",
        "relaxation": [
            "Step outside for 5 minutes of daylight — even brief exposure helps 🌤️",
            "Listen to music that gently lifts your mood 🎵",
            "Text or call one person you trust today 📱",
            "Set one tiny goal for the next hour — like making tea ☕",
        ],
        "breathing": [
            "Slow, deep breaths: 4 in, 6 out — repeat 10 times to ease the heaviness 🌬️",
            "Box breathing to create a sense of control 🟦",
        ],
        "motivation": [
            "Getting through today is enough. That takes real courage. 💛",
            "You deserve care and support — please reach out to someone 🤝",
            "Depression lies. You have more worth than it tells you 💙",
        ],
    },
    "lonely": {
        "suggestion": "You're not alone, even when it feels that way. Reach out. 🤝",
        "relaxation": [
            "Join an online community around a hobby you enjoy 💻",
            "Write a letter or message to someone you haven't spoken to in a while 📩",
            "Visit a local café, library or park — being near people helps 🌳",
            "Adopt a pet or care for a plant — nurturing creates connection 🌱",
        ],
        "breathing": [
            "Heart-focused breathing: breathe slowly while thinking of someone you love 💗",
            "Gentle belly breaths to ease the ache of loneliness 🌬️",
        ],
        "motivation": [
            "One small connection today can change everything 🌟",
            "Loneliness is a sign you value connection — that's a strength 💪",
            "You matter to more people than you realise 💛",
        ],
    },
    "tired": {
        "suggestion": "Rest is productive too. Your body is asking for care. 😴",
        "relaxation": [
            "Take a 20-minute power nap — set an alarm 😴",
            "Legs-up-the-wall pose for 10 minutes restores energy 🧘",
            "Step away from screens and rest your eyes 📵",
            "A warm shower or bath can melt physical fatigue 🛁",
        ],
        "breathing": [
            "4-4-4 rhythmic breathing to restore calm energy 🌬️",
            "Slow deep breaths through the nose only — very restorative 🌿",
        ],
        "motivation": [
            "Rest is not laziness — it's essential maintenance 🔋",
            "Taking care of your energy is taking care of your future self 💡",
            "You can only give your best when you're restored 🌟",
        ],
    },
    "excited": {
        "suggestion": "Amazing energy! Enjoy every bit of it! ✨",
        "relaxation": [
            "Channel the excitement into journaling your hopes and plans 📓",
            "Share the news with someone who will celebrate with you 🎉",
            "Take a mindful walk to savour the feeling 🌞",
            "Create a vision board or action plan while the energy is high 🖼️",
        ],
        "breathing": [
            "Steady breathing: 4 in, 4 out — helps you stay grounded while excited 🌬️",
            "Slow the exhale slightly to keep calm clarity 💛",
        ],
        "motivation": [
            "Use this energy to take one concrete step toward your dream today 🚀",
            "Excitement is a gift — ride the wave with intention ✨",
            "This feeling is proof that amazing things are possible for you 🌟",
        ],
    },
    "motivated": {
        "suggestion": "You're in the zone — keep that momentum going! 💪",
        "relaxation": [
            "Protect your energy: schedule short breaks to maintain peak performance ⏱️",
            "Prep your environment — tidy desk, phone on silent, water ready 🧹",
            "Reward milestones with something you enjoy 🎯",
            "Reflect on how far you've already come 🌟",
        ],
        "breathing": [
            "Power breathing: 4 sharp in, 4 sharp out — activates focus 🔥",
            "Deep belly breath before each task to reset intention 🌬️",
        ],
        "motivation": [
            "Discipline today is freedom tomorrow 🗓️",
            "You're becoming the person your goals require — keep going 🚀",
            "The distance between dreams and reality is called action. Keep acting 💪",
        ],
    },
    "bored": {
        "suggestion": "Boredom is creativity waiting to happen — try something new! 🎨",
        "relaxation": [
            "Try a 10-minute creative project: sketch, write, or make music 🎨",
            "Pick up a book you've been meaning to read 📚",
            "Go for a walk with no destination 🚶",
            "Call someone you haven't spoken to in a while 📞",
        ],
        "breathing": [
            "Energising breath: quick inhales and exhales to wake up the mind 🌬️",
            "Box breathing to shift your mental state 🟦",
        ],
        "motivation": [
            "Boredom is a blank canvas — what do you want to create? 🖌️",
            "Try one thing you've always told yourself you'd do someday 🌟",
            "A small adventure starts with a single curious step 🚀",
        ],
    },
    "fear": {
        "suggestion": "You are safe. Face one small fear at a time, at your own pace. 🤍",
        "relaxation": [
            "Name the fear out loud or write it down — externalising it reduces power 📝",
            "5-4-3-2-1 grounding technique to return to the present moment 🌍",
            "Hold something familiar and comforting 🧸",
            "Talk to someone you trust about what you're scared of 🤝",
        ],
        "breathing": [
            "Physiological sigh: double inhale, then long exhale — fastest fear reset 😮‍💨",
            "4-7-8 breathing: inhale 4 → hold 7 → exhale 8 🌬️",
        ],
        "motivation": [
            "Courage isn't the absence of fear — it's moving forward despite it 🦁",
            "Every fear you face loses a little of its power over you 💪",
            "You have survived every difficult moment so far 🌟",
        ],
    },
    "confused": {
        "suggestion": "Slow down, take it one step at a time. Clarity will come. 🤔",
        "relaxation": [
            "Write down all your thoughts in a brain-dump — then sort them 📓",
            "Take a short break before returning to the problem with fresh eyes 🌿",
            "Talk it through with someone — saying it aloud often creates clarity 🗣️",
            "A short walk can reset your thinking patterns 🚶",
        ],
        "breathing": [
            "Slow 4-6 breathing to calm the mental noise 🌬️",
            "Three deep breaths before re-approaching the problem 💛",
        ],
        "motivation": [
            "You don't need all the answers now — just the next small step 🧩",
            "Confusion is part of learning. It means you're thinking deeply 🧠",
            "Ask for help. That's wisdom, not weakness 🌟",
        ],
    },
    "neutral": {
        "suggestion": "A calm, balanced day is a foundation for great things. 🙂",
        "relaxation": [
            "Use this stable mood to plan something you've been putting off 📅",
            "Take a mindful walk and observe the world around you 🌿",
            "Listen to music that gently inspires you 🎵",
            "Do something kind for someone — it brightens both your days 💛",
        ],
        "breathing": [
            "Mindful breathing: simply notice each breath for 5 minutes 🌬️",
            "4-4-4 box breathing to stay balanced and centred 🟦",
        ],
        "motivation": [
            "Consistency on ordinary days creates extraordinary results 🌟",
            "Peace of mind is an achievement worth celebrating 🙂",
            "Use this clarity to set an intention for the rest of your day 🎯",
        ],
    },
}


def get_suggestion(mood: str) -> dict:
    key = mood.strip().lower()
    data = _DATA.get(key, {
        "suggestion": "Take good care of yourself today. 💚",
        "relaxation": ["Rest and be gentle with yourself 🌿", "Take slow, deep breaths 🌬️"],
        "breathing":  ["Breathe in for 4, hold 4, out for 6 🌬️"],
        "motivation": ["You are doing your best and that is enough 💪"],
    })

    return {
        "mood_suggestion":    data["suggestion"],
        "relaxation_tip":     random.sample(data["relaxation"], min(2, len(data["relaxation"]))),
        "breathing_exercise": random.sample(data["breathing"],  min(2, len(data["breathing"]))),
        "motivational_quote": random.sample(data["motivation"], min(2, len(data["motivation"]))),
    }
