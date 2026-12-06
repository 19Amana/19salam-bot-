import requests
import time
import os

# ==========================================
# 19 SALAM BOT - LOGO + LIVE + DOWNLOADER
# Amfani da requests kaɗai - Ba a buƙatar python-telegram-bot
# ==========================================

TOKEN = "9001620471:AAEvSz4W4GdGu4LDiV2kFP6O_18fdx_XKvg"
BASE = f"https://api.telegram.org/bot{TOKEN}"
SPORTS = "https://www.thesportsdb.com/api/v1/json/3"

LEAGUES = {
    "Premier League": "4328",
    "La Liga": "4335",
    "Serie A": "4332",
    "Bundesliga": "4331",
    "Ligue 1": "4334",
    "Saudi League": "4803",
    "Champions League": "4480",
}

# ---------- AIKA SAƘO ----------
def send(chat_id, text):
    try:
        requests.post(
            f"{BASE}/sendMessage",
            data={"chat_id": chat_id, "text": text, "parse_mode": "Markdown"},
            timeout=15
        )
    except Exception as e:
        print(f"Kuskure wajen aika sako: {e}")

def send_with_logo(chat_id, caption):
    if os.path.exists("logo.jpg"):
        try:
            with open("logo.jpg", "rb") as f:
                requests.post(
                    f"{BASE}/sendPhoto",
                    data={"chat_id": chat_id, "caption": caption, "parse_mode": "Markdown"},
                    files={"photo": f},
                    timeout=20
                )
            return
        except Exception as e:
            print(f"Kuskure logo: {e}")
    send(chat_id, caption)

# ---------- LIVE FOOTBALL ----------
def get_live_text():
    msg = "🔴 *LIVE YANZU - DUKA*\n\n"
    found = False
    for name, lid in LEAGUES.items():
        try:
            r = requests.get(f"{SPORTS}/livescore.php?l={lid}&s=Soccer", timeout=10).json()
            events = r.get("events") or []
            for e in events:
                found = True
                home = e.get("strHomeTeam", "?")
                away = e.get("strAwayTeam", "?")
                hs = e.get("intHomeScore", "0")
                aws = e.get("intAwayScore", "0")
                prog = e.get("strProgress", "Live")
                status = e.get("strStatus", "")
                msg += f"⚽ *{home} {hs} - {aws} {away}*\n"
                msg += f"🏆 {name} | ⏱️ {prog} {status}\n"
                if e.get("strGoalDetails"):
                    msg += f"🥅 {e['strGoalDetails']}\n"
                msg += "\n"
        except:
            pass
    if not found:
        msg = "😔 *Babu wasa Live yanzu.*\n\nGwada /live daga baya, ko ka tura min Link na TikTok in sauke maka."
    return msg

def get_league_live(league_id, league_name):
    try:
        r = requests.get(f"{SPORTS}/livescore.php?l={league_id}&s=Soccer", timeout=10).json()
        events = r.get("events") or []
        if not events:
            return f"😔 Babu wasa Live a {league_name} yanzu."
        m = f"🔴 *{league_name} LIVE*\n\n"
        for e in events:
            home = e.get("strHomeTeam", "?")
            away = e.get("strAwayTeam", "?")
            hs = e.get("intHomeScore", "0")
            aws = e.get("intAwayScore", "0")
            prog = e.get("strProgress", "")
            m += f"⚽ {home} {hs} - {aws} {away}\n"
            m += f"⏱️ {prog}\n"
            if e.get("strGoalDetails"):
                m += f"🥅 {e['strGoalDetails']}\n"
            m += "\n"
        return m
    except:
        return "Kuskure, gwada daga baya."

# ---------- DOWNLOADER ----------
def download_tiktok(chat_id, link):
    send(chat_id, "📥 *Na karɓi Link ɗinka!*\n⏳ Ina saukewa... Jira kaɗan...")
    try:
        api = requests.get(f"https://api.tikwm.com/api/?url={link}", timeout=20).json()
        data = api.get("data", {})
        video_url = data.get("play")
        title = data.get("title", "Video ɗinka")
        author = data.get("author", {}).get("nickname", "")
        if video_url:
            requests.post(
                f"{BASE}/sendVideo",
                data={"chat_id": chat_id, "video": video_url, "caption": f"✅ *Ga Video ɗinka!*\n\n📌 {str(title)[:100]}\n👤 {author}\n\n🔥 @19salam", "parse_mode": "Markdown"},
                timeout=30
            )
        else:
            send(chat_id, "❌ Ba a iya sauke wannan Video ba. Gwada wani Link na TikTok.")
    except Exception as e:
        send(chat_id, f"❌ Kuskure wajen saukewa. Gwada wani Link.\n{e}")

# ---------- MAIN LOOP ----------
def main():
    print("19 SALAM BOT - LOGO + LIVE + DOWNLOADER yana aiki... ✅")
    print("Ka je Telegram ka tura /start")
    offset = 0
    while True:
        try:
            r = requests.get(f"{BASE}/getUpdates", params={"offset": offset, "timeout": 15}).json()
            for upd in r.get("result", []):
                offset = upd["update_id"] + 1

                if "message" not in upd:
                    continue

                msg = upd["message"]
                chat_id = msg["chat"]["id"]
                text = msg.get("text", "").strip()

                # /start
                if text == "/start":
                    caption = (
                        "🔥 *19 SALAM BOT* 🔥\n"
                        "⚽ + 📥\n\n"
                        "Barka da zuwa!\n\n"
                        "*Me zan yi maka?*\n\n"
                        "⚽ *LIVE FOOTBALL:*\n"
                        "/live - Live Duka\n"
                        "/premier - Premier League\n"
                        "/laliga - La Liga\n"
                        "/saudi - Saudi League\n"
                        "/seriea - Serie A\n"
                        "/champions - Champions League\n\n"
                        "📥 *DOWNLOADER:*\n"
                        "Aika min Link na TikTok, zan sauke maka Video ɗin kai tsaye!\n\n"
                        "Gwada: Tura /live yanzu!"
                    )
                    send_with_logo(chat_id, caption)

                # /live - Duka
                elif text == "/live":
                    send(chat_id, get_live_text())

                # Leagues
                elif text == "/premier":
                    send(chat_id, get_league_live("4328", "PREMIER LEAGUE"))
                elif text == "/laliga":
                    send(chat_id, get_league_live("4335", "LA LIGA"))
                elif text == "/saudi":
                    send(chat_id, get_league_live("4803", "SAUDI LEAGUE"))
                elif text == "/seriea":
                    send(chat_id, get_league_live("4332", "SERIE A"))
                elif text == "/bundesliga":
                    send(chat_id, get_league_live("4331", "BUNDESLIGA"))
                elif text == "/champions":
                    send(chat_id, get_league_live("4480", "CHAMPIONS LEAGUE"))
                elif text == "/ligue1":
                    send(chat_id, get_league_live("4334", "LIGUE 1"))

                # Downloader - TikTok
                elif "tiktok.com" in text:
                    download_tiktok(chat_id, text)

                # YouTube / Instagram - Nan zuwa
                elif "youtube.com" in text or "youtu.be" in text:
                    send(chat_id, "📥 *YouTube Link!*\n\n⏳ YouTube yana nan zuwa... A yanzu TikTok yana aiki 100%. Ka tura TikTok Link ka gwada!")
                elif "instagram.com" in text:
                    send(chat_id, "📥 *Instagram Link!*\n\n⏳ Instagram yana nan zuwa... A yanzu TikTok yana aiki 100%. Ka tura TikTok Link ka gwada!")
                elif "facebook.com" in text or "fb.watch" in text:
                    send(chat_id, "📥 *Facebook Link!*\n\n⏳ Facebook yana nan zuwa... A yanzu TikTok yana aiki 100%.")

                elif text.startswith("http"):
                    send(chat_id, "🔗 Na ga Link ɗinka! A yanzu ina goyon bayan TikTok kaɗai. Ka tura TikTok Link.")

                elif text.startswith("/"):
                    send(chat_id, "❓ Ba na gane wannan Command ba. Ka tura /start don ganin Menu.")

            time.sleep(2)
        except Exception as e:
            print(f"Jira... {e}")
            time.sleep(3)

if __name__ == "__main__":
    main()