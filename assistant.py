import csv
from google import genai
from dotenv import load_dotenv

load_dotenv()

# ১. CSV File থেকে তথ্য পড়া
with open("products.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    products = list(reader)

# ২. তথ্যগুলোকে লেখা আকারে সাজানো
data_text = ""
for p in products:
    data_text += f"{p['Product']} - দাম: {p['Price']} টাকা, ঢাকার ভেতরে ডেলিভারি: {p['Delivery_Dhaka']} টাকা, ঢাকার বাইরে ডেলিভারি: {p['Delivery_Outside']} টাকা\n"

# ৩. সব প্রশ্ন একসাথে
questions = [
    "লাল শাড়ির দাম কত?",
    "নীল পাঞ্জাবির দাম কত?",
    "ঢাকার বাইরে ডেলিভারি চার্জ কত?",
    "সাদা শাড়ির দাম কত?",
    "নীল শাড়ির দাম কত?",
]

client = genai.Client()

# ৪. একটা একটা করে সব প্রশ্নের উত্তর নেওয়া
for question in questions:
    prompt = f"""তুমি EH Valor দোকানের কাস্টমার সাপোর্ট অ্যাসিস্ট্যান্ট।

নিয়ম:
- শুধু নিচের তথ্য থেকে উত্তর দেবে।
- তথ্যে না থাকলে বলবে: দুঃখিত, এই তথ্যটি আমার কাছে নেই।
- দাম বা তথ্য নিজে থেকে বানাবে না।
- সহজ বাংলায়, ২-৩ লাইনে উত্তর দেবে।

দোকানের তথ্য:
{data_text}

কাস্টমারের প্রশ্ন: {question}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    print("প্রশ্ন:", question)
    print("উত্তর:", response.text)
    print("---")