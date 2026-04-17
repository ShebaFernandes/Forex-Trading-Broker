# Conversation flow states and guided responses
FLOWS = {
    "start": {
        "message": "Welcome to Forex Trading! 👋\n\nWhat brings you here today?",
        "options": ["Learn Basics", "Account Setup", "Trading Strategies", "I'm Scared"]
    },
    "learn_basics": {
        "message": "Core Forex Concepts:\n\n📌 Currency pairs trade 24/5 on global markets\n📌 Pips measure price movements\n📌 Leverage amplifies both gains AND losses\n\nReady to go deeper?",
        "options": ["Understand Pips", "Learn Leverage", "Back to Menu"]
    },
    "understand_pips": {
        "message": "What is a Pip?\n\n1 pip = smallest price move\n•EUR/USD: 1.0850 → 1.0851 = 1 pip\n• Volatility: 50-100 pips/day typical\n• Money: 1 pip ≈ $10 on standard lot\n\nGot it?",
        "options": ["Got it!", "More Examples", "Back to Basics"]
    },
    "learn_leverage": {
        "message": "What is Leverage?\n\nLeverage = Borrowed money for bigger positions\n• 1:100 = Your $1,000 controls $100,000\n⚠️ DANGER: Losses get multiplied too!\n\nReal example:\n• Your account: $1,000\n• Leverage: 1:100\n• You control: $100,000\n• A 100 pip loss = $1,000 (wipes you out)\n\nUnderstand the risk?",
        "options": ["Yes, I understand", "I'm worried about this", "Back to Basics"]
    },
    "worried_leverage": {
        "message": "SMART! Fear is the first sign of respect.\n\nMost pros use 1:10 or 1:20 leverage\n• Start with 1 micro lot = tiny positions\n• Demo account = ZERO real risk\n• Paper trade for 30 days first\n\nThis okay?",
        "options": ["Yes, that's better", "Need more time", "Let's start small"]
    },
    "account_setup": {
        "message": "Account Setup - 4 Steps:\n\n1️⃣ Choose a regulated broker\n2️⃣ Create demo account\n3️⃣ Download MT4 or MT5\n4️⃣ Practice 30 days free\n\nNo money needed for steps 1-4!\n\nReady to start?",
        "options": ["What's a Broker?", "I have an account", "Show me how"]
    },
    "trading_strategies": {
        "message": "Pick Your Trading Style:\n\n⚡ Scalping = 30 sec to 5 mins (risky)\n📊 Day Trading = Trade & close same day (popular)\n📈 Swing Trading = Hold 2-5 days (balanced)\n🌊 Position = Hold weeks/months (patient)\n\nWhich appeals to you?",
        "options": ["Day Trading", "Swing Trading", "Position Trading", "Back to Menu"]
    },
    "day_trading": {
        "message": "Day Trading = Most Popular ✅\n\nRules:\n• Enter at 9am, close by 5pm\n• No overnight risk\n• Goal: 20-50 pips/day\n• Uses 1:20 to 1:50 leverage (safer)\n\nExample:\n• Account: $5,000\n• EUR/USD: Enter 1.0850 → Exit 1.0880\n• +30 pips = +$300 profit\n\nReady to learn?",
        "options": ["Teach me setup", "Show me signals", "Try demo"]
    },
    "scared": {
        "message": "Your fear = Your superpower ⚡\n\nFact: 90% of traders FAIL because they ignore risk\nYou're asking the RIGHT question!\n\nHere's your DEFENSE PLAN:\n🛡️ Risk ONLY what you can lose\n🛡️ Never risk >2% per trade\n🛡️ Always use STOP LOSS\n🛡️ Practice on demo 30 days first\n\nThis is NOT optional. This is YOUR protection.",
        "options": ["Show me formula", "How stop loss works", "I'm ready to demo"]
    },
    "show_formula": {
        "message": "The 2% Risk Rule:\n\nFormula: (Account × 0.02) ÷ Pips = Position\n\nExample $1,000:\n• Risk 2% = $20 per trade\n• Stop loss at 100 pips\n• Position = 0.2 micro lots\n• Max loss = $20\n\nExample $10,000:\n• Risk 2% = $200 per trade\n• Stop loss at 50 pips\n• Position = 4 micro lots\n• Max loss = $200\n\nUse this EVERY trade. No exceptions.",
        "options": ["I understand", "More examples", "That's scary"]
    },
    "stop_loss": {
        "message": "Stop Loss = Your Emergency Brake 🛑\n\nWhat it does:\n1. You enter at 1.0850 (EUR/USD)\n2. Set stop loss at 1.0800\n3. Price drops to 1.0800 → AUTOMATIC EXIT\n4. Your loss = $50 (not $500)\n\nWithout stop loss? You panic & sell at worst price\nWith stop loss? Auto exit → Loss capped → Sleep well\n\nEVERY trade needs a stop loss. No exceptions.",
        "options": ["Got it", "Demo now", "More questions"]
    },
    "demo_now": {
        "message": "🎮 Your 30-Day Demo Challenge:\n\nWeek 1-2: Paper trading only\n• Find your style\n• Test 2-3 currency pairs\n• Paper trade 20+ setups\n• Don't use real money yet\n\nWeek 3-4: Prove it works\n• Profitable on demo? → Consider real money\n• Losing? → Adjust & practice more\n\nIf you deposit $100-500 → start 1 micro lot only\nStop loss mandatory. Always.\n\nNow here's the important part:\n\nAn expert trader from our team can help you set up your first trade and make sure you're following the system correctly.\n\nWould a 15-minute strategy call help?",
        "options": ["Yes, book my call", "I'll figure it out", "Still nervous"]
    },
    "book_call": {
        "message": "Perfect! Let's get you connected to an expert.\n\nTo schedule your 15-min strategy call, I need a few things:\n\n📧 Your email (required)\n📱 Your phone (optional)\n💬 Your biggest question about forex?\n\nOur expert will:\n• Help you set up MT4/MT5\n• Walk through your first trade\n• Answer questions about the 2% rule\n• Make sure you're protected\n\n[CLICK 'Proceed to Form' below]",
        "options": ["Proceed to Form", "I'm not ready", "Back to Menu"]
    },
    "back_to_menu": {
        "message": "Welcome to Forex Trading! 👋\n\nWhat interests you?",
        "options": ["Learn Basics", "Account Setup", "Trading Strategies", "I'm Scared"]
    }
}

def get_flow_response(state: str) -> dict:
    """Get response from conversation flow"""
    if state in FLOWS:
        flow = FLOWS[state]
        return {
            "text": flow["message"],
            "options": flow["options"]
        }
    return {
        "text": "I didn't understand that. Let's start over.",
        "options": ["Learn Basics", "Account Setup", "Trading Strategies", "I'm Scared"]
    }

def parse_user_input(text: str, previous_state: str = "start") -> str:
    """Parse user input to determine next state"""
    text_lower = text.lower().strip()
    
    # Map button clicks to states
    state_map = {
        "start": "start",
        "learn basics": "learn_basics",
        "understand pips": "understand_pips",
        "learn leverage": "learn_leverage",
        "i'm worried about this": "worried_leverage",
        "need more time": "learn_basics",
        "let's start small": "demo_now",
        "account setup": "account_setup",
        "what's a broker?": "learn_basics",
        "i have an account": "account_setup",
        "show me how": "account_setup",
        "trading strategies": "trading_strategies",
        "day trading": "day_trading",
        "swing trading": "trading_strategies",
        "position trading": "trading_strategies",
        "i'm scared": "scared",
        "show me formula": "show_formula",
        "how stop loss works": "stop_loss",
        "i'm ready to demo": "demo_now",
        "yes, book my call": "book_call",
        "proceed to form": "book_call",
        "i'll figure it out": "back_to_menu",
        "i'm not ready": "back_to_menu",
        "got it!": "learn_basics",
        "more examples": "understand_pips",
        "got it": "stop_loss",
        "i understand": "show_formula",
        "that's scary": "worried_leverage",
        "demo now": "demo_now",
        "teach me setup": "day_trading",
        "show me signals": "day_trading",
        "try demo": "demo_now",
        "teach me": "learn_basics",
        "back to menu": "back_to_menu",
        "back to basics": "learn_basics",
        "back to strategies": "trading_strategies",
        "still nervous": "scared",
        "i already have account": "demo_now",
        "start mt4": "demo_now",
        "yes i understand": "learn_basics",
        "more questions": "demo_now",
    }
    
    if text_lower in state_map:
        return state_map[text_lower]
    
    return "back_to_menu"
