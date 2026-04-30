import re

def extract_price(text):
    prices = re.findall(r'\d+', text)
    return int(prices[0]) if prices else None

def detect_intent(text):
    text = text.lower()

    if any(w in text for w in ["offer", "pay", "give"]):
        return "OFFER"
    elif any(w in text for w in ["too high", "expensive"]):
        return "REJECT"
    elif any(w in text for w in ["deal", "ok", "yes"]):
        return "ACCEPT"
    
    return "UNKNOWN"