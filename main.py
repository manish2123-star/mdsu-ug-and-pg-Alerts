import requests
import os

# ये डिटेल्स हम GitHub Secrets से सुरक्षित तरीके से उठाएंगे
BOT_TOKEN = os.environ.get("BOT_TOKEN")
UG_CHANNEL = os.environ.get("UG_CHANNEL") # प्राइवेट चैनल की Chat ID (-100 से शुरू होने वाली)
PG_CHANNEL = os.environ.get("PG_CHANNEL") # प्राइवेट चैनल की Chat ID (-100 से शुरू होने वाली)

def send_telegram(channel_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": channel_id, "text": text, "parse_mode": "Markdown"}
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Telegram Error: {e}")

def check_mdsu():
    url = "https://erp.mdsuexam.org/"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    try:
        # अभी के लिए एक बेसिक टेस्टिंग स्ट्रक्चर
        response = requests.get(url, headers=headers)
        
        # टेस्टिंग के लिए डमी डेटा (इसे हम बाद में लाइव करेंगे)
        mock_data = [
            {"exam_name": "B.A. PART-I (SEM.-I) EXAM", "result_status": "AWAITING"},
            {"exam_name": "M.A. URDU (SEM.-I) EXAM", "result_status": "LIVE"}
        ]
        
        for exam in mock_data:
            name = exam["exam_name"]
            status = exam["result_status"]
            
            if status == "LIVE":
                message = f"📢 *Naya Result Live Hua!*\n\n🎓 *Course:* {name}\n🔗 [Portal Link]({url})"
                
                pg_keywords = ["M.A.", "M.SC.", "M.COM.", "PG", "M.B.A."]
                if any(k in name.upper() for k in pg_keywords):
                    send_telegram(PG_CHANNEL, message)
                else:
                    send_telegram(UG_CHANNEL, message)
                    
    except Exception as e:
        print(f"Scraping Error: {e}")

if __name__ == "__main__":
    check_mdsu()
