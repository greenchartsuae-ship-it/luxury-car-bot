from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

VERIFY_TOKEN = os.environ.get("VERIFY_TOKEN", "myluxurycarbot123")
WHATSAPP_TOKEN = os.environ.get("WHATSAPP_TOKEN", "")
PHONE_NUMBER_ID = os.environ.get("PHONE_NUMBER_ID", "")

def get_reply(message):
    message = message.lower().strip()

    if any(w in message for w in ["hello", "hi", "hey", "good morning", "good evening", "salut", "bonjour"]):
        return (
            "👋 Welcome to *Luxury Car Sales*!\n\n"
            "How can I assist you today? Choose an option:\n\n"
            "1️⃣ View our car collection\n"
            "2️⃣ Pricing & financing\n"
            "3️⃣ Book a test drive\n"
            "4️⃣ Contact our team\n\n"
            "Just reply with the number or ask your question! 🚗✨"
        )
    elif any(w in message for w in ["1", "collection", "cars", "models", "available", "stock"]):
        return (
            "🚗 *Our Luxury Car Collection:*\n\n"
            "🔹 *Sedans:* Mercedes S-Class, BMW 7 Series, Audi A8\n"
            "🔹 *SUVs:* Range Rover, Bentley Bentayga, Lamborghini Urus\n"
            "🔹 *Sports:* Porsche 911, Ferrari Roma, McLaren GT\n"
            "🔹 *Electric:* Rolls-Royce Spectre, Mercedes EQS\n\n"
            "Would you like details on a specific model? Just ask! 😊"
        )
    elif any(w in message for w in ["2", "price", "pricing", "cost", "how much", "finance", "payment"]):
        return (
            "💰 *Pricing & Financing:*\n\n"
            "Our luxury vehicles start from *AED 150,000*.\n\n"
            "✅ Easy financing available\n"
            "✅ Flexible payment plans\n"
            "✅ Trade-in accepted\n\n"
            "For a detailed quote, please contact our team:\n"
            "📞 +971 51 711 6943"
        )
    elif any(w in message for w in ["3", "test drive", "test", "drive", "try"]):
        return (
            "🏎️ *Book a Test Drive!*\n\n"
            "We'd love to have you experience our cars!\n\n"
            "📅 Available: Monday - Saturday\n"
            "⏰ Hours: 9:00 AM - 7:00 PM\n"
            "📍 Location: Dubai, UAE\n\n"
            "Please contact us to schedule:\n"
            "📞 +971 51 711 6943\n"
            "📧 greenchartsuae@gmail.com"
        )
    elif any(w in message for w in ["4", "contact", "call", "reach", "phone", "email", "whatsapp"]):
        return (
            "📞 *Contact Our Team:*\n\n"
            "📱 WhatsApp: +971 51 711 6943\n"
            "📧 Email: greenchartsuae@gmail.com\n"
            "📍 Location: Dubai, UAE\n"
            "⏰ Working Hours: 9 AM - 7 PM (Mon-Sat)\n\n"
            "Our team will get back to you shortly! 😊"
        )
    elif any(w in message for w in ["mercedes", "bmw", "audi", "range rover", "bentley", "porsche", "ferrari", "lamborghini", "rolls"]):
        return (
            "🌟 *Excellent Choice!*\n\n"
            "We have several options available for this brand.\n\n"
            "For detailed information, specs and pricing, please contact our specialist:\n"
            "📞 +971 51 711 6943\n\n"
            "Or visit us at our showroom in Dubai! 🚗✨"
        )
    else:
        return (
            "Thank you for contacting *Luxury Car Sales*! 🚗✨\n\n"
            "Our team will respond to your message shortly.\n\n"
            "In the meantime, you can:\n"
            "1️⃣ View our car collection\n"
            "2️⃣ Pricing & financing\n"
            "3️⃣ Book a test drive\n"
            "4️⃣ Contact our team\n\n"
            "Just reply with a number! 😊"
        )

def send_message(phone, text):
    url = f"https://graph.facebook.com/v18.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": phone,
        "type": "text",
        "text": {"body": text}
    }
    requests.post(url, json=data, headers=headers)

@app.route("/webhook", methods=["GET"])
def verify():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200
    return "Forbidden", 403

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    try:
        entry = data["entry"][0]
        changes = entry["changes"][0]
        value = changes["value"]
        if "messages" in value:
            message = value["messages"][0]
            phone = message["from"]
            if message["type"] == "text":
                text = message["text"]["body"]
                reply = get_reply(text)
                send_message(phone, reply)
    except Exception as e:
        print(f"Error: {e}")
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
