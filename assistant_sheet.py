import gspread
from google import genai
from dotenv import load_dotenv

load_dotenv()

# ১. Google Sheet-এর সাথে Connect করা
gc = gspread.service_account(filename="service_account.json")
sh = gc.open_by_key("1gz3k3nNCvSGB4ICXs1Gzh4TTaeMwq-7tJn1AUsvWvIo")
worksheet = sh.worksheet("Products")
products = worksheet.get_all_records()

# ২. তথ্যগুলোকে লেখা আকারে সাজানো
data_text = ""
for p in products:
    data_text += f"{p['Product']} - Price: {p['Price (BDT)']} BDT, Delivery Inside Dhaka: {p['Delivery Inside Dhaka (BDT)']} BDT, Delivery Outside Dhaka: {p['Delivery Outside Dhaka (BDT)']} BDT\n"

# ৩. সব প্রশ্ন একসাথে, English-এ
questions = [
    "What is the price of the Red Saree?",
    "What is the price of the Blue Panjabi?",
    "How much is delivery outside Dhaka?",
    "What is the price of the White Saree?",
    "What is the price of the Blue Saree?",
]

client = genai.Client()

# ৪. একটা একটা করে সব প্রশ্নের উত্তর নেওয়া
for question in questions:
    prompt = f"""You are the customer support assistant for EH Valor shop.

Rules:
- Answer only from the information below.
- If information is missing, say: Sorry, this information is not available.
- Do not invent prices or facts.
- Answer in simple English, in 2-3 lines.

Shop information:
{data_text}

Customer question: {question}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    print("Question:", question)
    print("Answer:", response.text)
    print("---")