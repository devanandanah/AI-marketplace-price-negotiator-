import pandas as pd
from openai import OpenAI

# 🔴 PASTE YOUR GROQ KEY HERE (for now)
client = OpenAI(
    api_key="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",
    base_url="https://api.groq.com/openai/v1"
)
df = pd.read_csv("data.csv")

class Negotiator:
    def __init__(self, product_name):
        row = df[df["product"] == product_name].iloc[0]

        self.product = product_name
        self.min_price = row["min_price"]
        self.target_price = row["target_price"]
        self.max_price = row["max_price"]
        self.round = 0

    def get_counter_price(self, user_price):
        self.round += 1
        dynamic_target = self.target_price - (self.round * 0.05 * self.target_price)

        if user_price < self.min_price:
            return self.min_price, "too_low"
        elif user_price >= dynamic_target:
            return user_price, "accept"
        else:
            return int((user_price + dynamic_target) / 2), "counter"

    def generate_response(self, user_input, user_price, intent):

        # 🧠 GENERAL CHAT MODE
        if user_price is None:
            prompt = f"""
You are a friendly AI shop assistant.

User: "{user_input}"

Rules:
- If greeting → greet back
- If asking help → guide to give price
- Keep it short and natural
"""
            try:
                response = client.chat.completions.create(
                    model="llama3-70b-8192",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7
                )
                return response.choices[0].message.content
            except:
                return "Tell me your offer 😊"

        # 💰 NEGOTIATION MODE
        counter_price, status = self.get_counter_price(user_price)

        prompt = f"""
You are a smart negotiator.

Product: {self.product}
Min price: ₹{self.min_price}
Target price: ₹{self.target_price}

User said: "{user_input}"
User offer: ₹{user_price}

Status: {status}
Counter price: ₹{counter_price}

Rules:
- Be polite
- Be persuasive
- Keep response under 1 sentence
"""

        try:
            response = client.chat.completions.create(
                model="llama3-70b-8192",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            return response.choices[0].message.content

        except:
            if status == "too_low":
                return f"Too low. Minimum is ₹{self.min_price}."
            elif status == "accept":
                return "Deal confirmed 🎉"
            else:
                return f"I can offer ₹{counter_price}"
