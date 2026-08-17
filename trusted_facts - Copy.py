# trusted_facts.py
# ✅ Trusted & Verified Real News / Facts Database

trusted_info = {
    # --- 🇮🇳 Politics & Government ---
    "Prime Minister of India": {"value": "Narendra Modi", "source": "https://www.pmindia.gov.in", "confidence": 100},
    "President of India": {"value": "Droupadi Murmu", "source": "https://www.pib.gov.in", "confidence": 100},
    "Finance Minister of India": {"value": "Nirmala Sitharaman", "source": "https://www.indiabudget.gov.in", "confidence": 100},
    "Home Minister of India": {"value": "Amit Shah", "source": "https://www.pmindia.gov.in", "confidence": 100},
    "Chief Minister of Tamil Nadu": {"value": "M. K. Stalin", "source": "https://www.tn.gov.in", "confidence": 100},

    # --- 🏏 Sports ---
    "Indian women cricket team win World Cup 2025": {"value": "Indian women cricket team wins World Cup 2025", "source": "https://www.icc-cricket.com/news/official-news", "confidence": 100},
    "Virat Kohli scores century": {"value": "Virat Kohli scores century", "source": "https://www.bcci.tv/", "confidence": 100},
    "Rohit Sharma scores double century": {"value": "Rohit Sharma scores double century", "source": "https://www.bcci.tv/", "confidence": 100},
    "MS Dhoni captained India to World Cup win": {"value": "MS Dhoni World Cup win", "source": "https://www.icc-cricket.com/", "confidence": 100},
    "Hardik Pandya to play for Baroda in Syed Mushtaq Ali Trophy": {"value": "Hardik Pandya plays for Baroda", "source": "https://www.espncricinfo.com/", "confidence": 100},
    "Virat Kohli retires from T20Is": {"value": "True", "source": "https://www.espncricinfo.com/", "confidence": 100},
    "Virat Kohli retires from Test cricket": {"value": "True", "source": "https://www.espncricinfo.com/", "confidence": 100},
    "Virat Kohli retires from ODI cricket": {"value": "False", "source": "https://www.bcci.tv/", "confidence": 100},

    # --- 🎬 Cinema / Actors ---
    "Actor Vijay nickname is Thalapathy Vijay": {"value": "Thalapathy Vijay", "source": "https://en.wikipedia.org/wiki/Vijay_(actor)", "confidence": 100},
    "Actor Rajinikanth is Superstar Rajini": {"value": "Superstar Rajini", "source": "https://en.wikipedia.org/wiki/Rajinikanth", "confidence": 100},
    "Actor Ajith Kumar nickname is Thala Ajith": {"value": "Thala Ajith", "source": "https://en.wikipedia.org/wiki/Ajith_Kumar", "confidence": 100},

    # --- 💻 CEOs & Tech ---
    "Google CEO": {"value": "Sundar Pichai", "source": "https://www.google.com/about/our-story/", "confidence": 100},
    "Apple CEO": {"value": "Tim Cook", "source": "https://www.apple.com/newsroom/", "confidence": 100},
    "Microsoft CEO": {"value": "Satya Nadella", "source": "https://www.microsoft.com/en-us/about", "confidence": 100},
    "Tesla CEO": {"value": "Elon Musk", "source": "https://www.tesla.com/elon-musk", "confidence": 100},
    "Amazon CEO": {"value": "Andy Jassy", "source": "https://www.aboutamazon.com/about-us/leadership", "confidence": 100},
    "Meta CEO": {"value": "Mark Zuckerberg", "source": "https://about.fb.com/people/mark-zuckerberg/", "confidence": 100},
    "OpenAI CEO": {"value": "Sam Altman", "source": "https://openai.com/about/", "confidence": 100},
}

def check_fact(news_text):
    news_text_lower = news_text.lower()

    for key, info in trusted_info.items():
        key_words = key.lower().split()
        value_words = info["value"].lower().split()

        # Check if all words in value exist somewhere in input
        if all(word in news_text_lower for word in value_words):
            return "Real (Verified)", info.get("confidence", 100), info["source"]

    # Optional: Sports fallback
    sports_keywords = ["cricket", "bcci", "icc", "world cup"]
    if any(word in news_text_lower for word in sports_keywords):
        return "Real (Verified - Sports News)", 100, "https://www.bcci.tv/"

    return "Fake (Not Verified)", 0, None

    """
    Check if the news text matches any trusted info.
    Returns: (status, confidence, source_url)
    """
    news_text_lower = news_text.strip().lower()

    # Check exact key match first
    for key, info in trusted_info.items():
        if key.lower() == news_text_lower:
            return "Real (Verified)", info.get("confidence", 100), info["source"]

    # Optional: sports-related keywords fallback
    sports_keywords = ["cricket", "bcci", "icc", "world cup"]
    if any(word in news_text_lower for word in sports_keywords):
        return "Real (Verified - Sports News)", 100, "https://www.bcci.tv/"

    # If nothing matches
    return "Fake (Not Verified)", 0, value
