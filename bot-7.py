import subprocess, sys
subprocess.check_call([sys.executable, "-m", "pip", "install", "pyTelegramBotAPI", "google-auth", "requests", "-q"])

import telebot, requests, json, os, re, time
from telebot.types import (
    InlineKeyboardMarkup, InlineKeyboardButton,
    ReplyKeyboardMarkup, KeyboardButton
)
from google.oauth2.service_account import Credentials
from google.auth.transport.requests import Request

# ========== CONFIG ==========
BOT_TOKEN = "7985514356:AAEPof7Vq781RLgJtcp-fFmqklQ_OW12p-8"
ADMIN_ID  = 8225531202
SHEET_ID  = "11aTEh--aal7ggxklGCBEUZbLVfiJnAfC37Uo-qu5M5Q"

CREDS_INFO = {
    "type": "service_account",
    "project_id": "phrasal-waters-495813-k5",
    "private_key_id": "b44b27475e4ea1802941424d59ffd01185f3a5dd",
    "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvwIBADANBgkqhkiG9w0BAQEFAASCBKkwggSlAgEAAoIBAQDMbOY9WFLFOaxc\ncl4g90FUND6uPjSUX5gBZUZi5jxsQZFjbJDyuOLS5fOfSJvwG9BXaT3AvKmLUucb\nW/cNmc8iw401QpnoB8bLh659g3Vh7HBPRGbt1QOg3a7pAQTkCqz3ATj5G8YJoJBH\nbbMZqJTC0Qa/8aWAP92p009NFdxqSNItIMhVoxFwt5KpZa+2MTCV7IgHJILV9xgi\nXhqz2dvJzIziwB3BFWJFBhiXj4ysat1712Kluxs1hJNrH/5hHtXbO3LvDTDL25wd\nTtEZ7zIppwFJMY2OHK06tJ+hRrrc+1YKR7D+73brLLsMNAiS7Q9UEdBzlhbxZS9D\nSF++JG4xAgMBAAECggEABSx1lt8iR0WeOoyak5fgg/VHeLKWqq0u8hlL5goB3ldk\nvgQyWstRbCX+t3m4mFb6RF/OUiBlSjiPm+wV9L9DnwJy189l70zU83ftYl5J/VYp\nMRjqphkB3LwHBqe/pcW1qYk5WgGytMLvgKdJD5yMVOE5nBLeZWKA8BhEbBgd6SCq\nOu/og1UmjEirngkmHoKL5bmuXm2wVCZ5ku+6vuVozV1ejneOrXiEjIYaD1PRhWBA\njCSfVhdC3vTwMgor+ogz7DwuAtKqSEKO4mk7J7yPjnOyM725nez5RJnetbodW3a8\nuDNkFxwSp8+D3MzaQtmKc0Vvlu6c6ydoPQ3f8PYuGwKBgQDsPRngWhuQnBrjyj9c\n+zxrnzw0t0BKc7F1R3cmRyqMvhtZMk9gcN9Mx4mJqb3+H73TGgbbS8+qVtCPMsUS\nU//nKkEd/S/luIwnSEV0kDoWGCYACxVhxAb6eKh+K61hoKoHWqUs8dt475tNtNhA\nV5okNR+T9SBC/VnGk8o6X2l7YwKBgQDdhomI/4RaO+wBYgyCJV27gGXTE5XnBz6a\nx/lTEHYASbeVVPVmyfavy/0EIh0Yd4uV4P5UtX4Jmx1T3B/Q2E/1gJiFp8Muv9sD\nMDcmdfbjD+KvmWZ5Ozm3zcWMKwgbs7a6te+CVSbwzeRW9YHdYbLafbSLwnqv5gVh\nYXb27B3GWwKBgQCsmhvs4okfSB8RbXSML/e+PjKT5YvwmcT/hj6U1gxNlpyOuAZs\n1SshguyHi2CIapKbyXlXAnXw48svxQ1dzce8ExBOo+0573NfRBuTBcma2PvyriZq\nLvpWSI/611ivat6vzte+Fduf6ZjT1pzlrduuNq4iwUdYCplsUBDCQ3HjNwKBgQCc\nWyZeRQN08RBuFXeAsMEM49568jr+2tUsSHNJVrgDEgT66QFg8LImeNN4BGAG8fHa\n8vhwb72rKAm2NAtczCD7xi1hQPz51T7PbEuw4NhGgeLdUGfMr6nYeuuxOHo7m0gh\nVuLbWiDnHFvLqPNlf1zO7KTvdHBGERPBHRrrw9JsOwKBgQCCARM88zKxRUWs4M3Z\nbtEgobN22514gV/U2vSKy9CyUCQsNPHB6aJoJIjOZdrsuQvCjpPvr1B4rkdl0aSG\n+GP8kwBR2f+hxk8hrcpUMVtWING24VarZeqoSUKGXGC1ySEJCAycVRqjPurgZqZ7\nC2c6JOKHqQzgsB8dkhn8K8nUtQ==\n-----END PRIVATE KEY-----\n",
    "client_email": "jony-645@phrasal-waters-495813-k5.iam.gserviceaccount.com",
    "client_id": "111387035017054380692",
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/jony-645%40phrasal-waters-495813-k5.iam.gserviceaccount.com",
    "universe_domain": "googleapis.com"
}
# ============================

SCOPES     = ["https://www.googleapis.com/auth/spreadsheets"]
USERS_FILE = "users.json"
STATS_FILE = "user_stats.json"  # কে কতটা UID দিয়েছে

current_sheet_id  = SHEET_ID
waiting_broadcast = False
waiting_sheet_id  = False
bot_enabled       = True   # Bot ON/OFF state

# ===== USER TRACKING =====
def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE) as f:
            return json.load(f)
    return {}

def save_user(user):
    users = load_users()
    uid = str(user.id)
    users[uid] = {
        "id": user.id,
        "name": user.first_name or "",
        "username": user.username or ""
    }
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)

# ===== USER STATS (কে কতটা UID দিয়েছে) =====
def load_stats():
    if os.path.exists(STATS_FILE):
        with open(STATS_FILE) as f:
            return json.load(f)
    return {}

def increment_user_stat(user):
    stats = load_stats()
    uid   = str(user.id)
    if uid not in stats:
        stats[uid] = {
            "name": user.first_name or "",
            "username": user.username or "",
            "count": 0
        }
    stats[uid]["count"] += 1
    stats[uid]["name"]     = user.first_name or ""
    stats[uid]["username"] = user.username or ""
    with open(STATS_FILE, "w") as f:
        json.dump(stats, f)

# ===== 2FA =====
def get_2fa_code(secret):
    secret = secret.strip().replace(" ", "")
    try:
        res = requests.get(f"https://2fa.live/tok/{secret}", timeout=10)
        if res.status_code == 200:
            data = res.json()
            if "token" in data: return data["token"], True
            if "code"  in data: return data["code"],  True
    except: pass
    try:
        res = requests.get(f"https://twofa.co/api/{secret}", timeout=10)
        if res.status_code == 200:
            data = res.json()
            if "code"  in data: return data["code"],  True
            if "token" in data: return data["token"], True
    except: pass
    return None, False

def get_time_remaining():
    return 30 - (int(time.time()) % 30)

# ===== FB UID EXTRACTOR =====
def extract_uid_from_link(text):
    text = text.strip()
    if re.match(r'^\d{5,20}$', text): return text, "direct"
    m = re.search(r'profile\.php\?id=(\d+)', text)
    if m: return m.group(1), "profile_link"
    m = re.search(r'facebook\.com/(\d+)(?:[/?]|$)', text)
    if m: return m.group(1), "numeric_url"
    m = re.search(r'fb\.com/(\d+)(?:[/?]|$)', text)
    if m: return m.group(1), "fb_short"
    m = re.search(r'[?&]uid=(\d+)', text)
    if m: return m.group(1), "uid_param"
    m = re.search(r'/user/(\d+)', text)
    if m: return m.group(1), "user_path"
    m = re.search(r'[=/](\d{8,20})(?:[/?&]|$)', text)
    if m: return m.group(1), "extracted"
    m = re.search(r'facebook\.com/([a-zA-Z][a-zA-Z0-9._]{2,}?)(?:[/?]|$)', text)
    if m:
        username = m.group(1)
        uid = fetch_uid_from_username(username)
        if uid: return uid, "username_resolved"
        return None, f"username_only:{username}"
    return None, "not_found"

def fetch_uid_from_username(username):
    try:
        res = requests.get(f"https://graph.facebook.com/{username}?fields=id", timeout=8)
        if res.status_code == 200:
            data = res.json()
            if "id" in data: return data["id"]
    except: pass
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        res = requests.get(f"https://www.facebook.com/{username}", headers=headers, timeout=10)
        for pat in [r'"userID":"(\d+)"', r'"USER_ID":"(\d+)"', r'content="fb://profile/(\d+)"']:
            m = re.search(pat, res.text)
            if m: return m.group(1)
    except: pass
    return None

def is_facebook_link(text):
    return any(kw in text.lower() for kw in ["facebook.com", "fb.com", "fb.me", "m.facebook.com"])

def is_2fa_secret(text):
    clean = text.strip().replace(" ", "").upper()
    return bool(re.match(r'^[A-Z2-7]{16,64}$', clean))

# ===== GOOGLE SHEETS =====
def get_token():
    creds = Credentials.from_service_account_info(CREDS_INFO, scopes=SCOPES)
    creds.refresh(Request())
    return creds.token

def append_to_sheet(uid, password="", twofa=""):
    token = get_token()
    url = f"https://sheets.googleapis.com/v4/spreadsheets/{current_sheet_id}/values/Sheet1!A:C:append?valueInputOption=RAW&insertDataOption=INSERT_ROWS"
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    res = requests.post(url, headers=headers, json={"values": [[uid, password, twofa]]})
    return res.status_code == 200

def get_sheet_data():
    token = get_token()
    res = requests.get(
        f"https://sheets.googleapis.com/v4/spreadsheets/{current_sheet_id}/values/Sheet1!A:C",
        headers={"Authorization": f"Bearer {token}"}
    )
    if res.status_code == 200:
        return res.json().get("values", [])
    return []

def set_header():
    token = get_token()
    requests.put(
        f"https://sheets.googleapis.com/v4/spreadsheets/{current_sheet_id}/values/Sheet1!A1:C1?valueInputOption=RAW",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        json={"values": [["UID", "Password", "2FA"]]}
    )

def clear_sheet_data():
    token = get_token()
    requests.post(
        f"https://sheets.googleapis.com/v4/spreadsheets/{current_sheet_id}/values/Sheet1!A2:C10000:clear",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    )

try:
    set_header()
    print("✅ Sheet header সেট হয়েছে")
except Exception as e:
    print(f"⚠️ Header error: {e}")

bot = telebot.TeleBot(BOT_TOKEN)

# ===== KEYBOARDS =====
def reply_kb(user_id):
    kb = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.add(KeyboardButton("📥 UID দিন"), KeyboardButton("🔐 2FA Code পান"))
    kb.add(KeyboardButton("🔗 লিংক থেকে UID"))
    if user_id == ADMIN_ID:
        kb.add(KeyboardButton("⚙️ Admin Panel"))
    return kb

def twofa_inline(secret):
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(InlineKeyboardButton("🔄 নতুন Code নিন", callback_data=f"refresh_2fa:{secret}"))
    return kb

def admin_inline():
    global bot_enabled
    toggle_label = "🔴 Bot বন্ধ করুন" if bot_enabled else "🟢 Bot চালু করুন"
    toggle_cb    = "bot_off" if bot_enabled else "bot_on"
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("👥 User সংখ্যা",       callback_data="user_count"),
        InlineKeyboardButton("📋 সব UID দেখুন",      callback_data="all_uid")
    )
    kb.add(
        InlineKeyboardButton("📊 User UID Stats",     callback_data="user_stats"),
        InlineKeyboardButton("📣 Broadcast",          callback_data="broadcast")
    )
    kb.add(
        InlineKeyboardButton("🔗 Sheet ID পরিবর্তন", callback_data="change_sheet"),
        InlineKeyboardButton("🗑️ Sheet পরিষ্কার",    callback_data="clear_sheet")
    )
    kb.add(InlineKeyboardButton("📈 পরিসংখ্যান",     callback_data="stats"))
    kb.add(InlineKeyboardButton(toggle_label,         callback_data=toggle_cb))
    return kb

def confirm_clear_inline():
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("✅ হ্যাঁ, মুছুন", callback_data="confirm_clear"),
        InlineKeyboardButton("❌ বাতিল",        callback_data="admin_back")
    )
    return kb

# ===== START =====
@bot.message_handler(commands=["start"])
def start(message):
    save_user(message.from_user)
    if not bot_enabled and message.from_user.id != ADMIN_ID:
        bot.send_message(message.chat.id, "🔴 *Bot এখন বন্ধ আছে।*\nপরে আবার চেষ্টা করুন।", parse_mode="Markdown")
        return
    bot.send_message(
        message.chat.id,
        "👋 *স্বাগতম FB Sheet Bot এ!*\n\n📌 নিচের বাটন থেকে অপশন বেছে নিন:",
        parse_mode="Markdown",
        reply_markup=reply_kb(message.from_user.id)
    )

# ===== MAIN HANDLER =====
@bot.message_handler(func=lambda m: True)
def handle_message(message):
    global waiting_broadcast, waiting_sheet_id, current_sheet_id, bot_enabled
    save_user(message.from_user)
    text = message.text.strip()
    uid_str = str(message.from_user.id)

    # Bot বন্ধ থাকলে শুধু Admin কথা বলতে পারবে
    if not bot_enabled and message.from_user.id != ADMIN_ID:
        bot.reply_to(message, "🔴 *Bot এখন বন্ধ আছে।*\nপরে আবার চেষ্টা করুন।", parse_mode="Markdown")
        return

    # ---- Broadcast অপেক্ষায় ----
    if waiting_broadcast and message.from_user.id == ADMIN_ID:
        waiting_broadcast = False
        users = load_users()
        success = fail = 0
        for _, info in users.items():
            try:
                bot.send_message(info["id"], f"📣 *Admin বার্তা:*\n\n{text}", parse_mode="Markdown")
                success += 1
            except: fail += 1
        bot.send_message(message.chat.id,
            f"✅ Broadcast সম্পন্ন!\n✔️ সফল: {success}\n❌ ব্যর্থ: {fail}",
            reply_markup=reply_kb(message.from_user.id))
        return

    # ---- Sheet ID অপেক্ষায় ----
    if waiting_sheet_id and message.from_user.id == ADMIN_ID:
        waiting_sheet_id = False
        current_sheet_id = text
        try:
            set_header()
            bot.send_message(message.chat.id,
                f"✅ *Sheet ID পরিবর্তন হয়েছে!*\n\n🔗 নতুন ID:\n`{text}`",
                parse_mode="Markdown", reply_markup=reply_kb(message.from_user.id))
        except Exception as e:
            bot.send_message(message.chat.id, f"❌ Sheet ID ভুল!\n`{e}`", parse_mode="Markdown")
        return

    # ---- Reply Keyboard ----
    if text == "⚙️ Admin Panel":
        if message.from_user.id != ADMIN_ID:
            bot.send_message(message.chat.id, "❌ আপনি Admin নন!")
            return
        status = "🟢 চালু" if bot_enabled else "🔴 বন্ধ"
        bot.send_message(message.chat.id,
            f"⚙️ *Admin Panel*\n\n"
            f"🤖 Bot Status: {status}\n"
            f"🔗 Sheet ID:\n`{current_sheet_id}`",
            parse_mode="Markdown", reply_markup=admin_inline())
        return

    if text == "🔐 2FA Code পান":
        bot.send_message(message.chat.id,
            "🔐 *2FA Code Generator*\n\n2FA Secret Key পাঠান:\n\nউদাহরণ:\n`JBSWY3DPEHPK3PXP`",
            parse_mode="Markdown", reply_markup=reply_kb(message.from_user.id))
        return

    if text == "🔗 লিংক থেকে UID":
        bot.send_message(message.chat.id,
            "🔗 *Facebook লিংক পাঠান:*\n\n`https://facebook.com/profile.php?id=100012345678`\n\nআমি UID বের করে Sheet এ সেভ করবো!",
            parse_mode="Markdown", reply_markup=reply_kb(message.from_user.id))
        return

    if text == "📥 UID দিন":
        bot.send_message(message.chat.id,
            "📥 *UID বা লিংক পাঠান:*\n\n"
            "✅ শুধু UID: `100012345678`\n"
            "✅ লিংক: `https://facebook.com/profile.php?id=100012345678`\n"
            "✅ সব: `100012345678 | password | 2fa`",
            parse_mode="Markdown", reply_markup=reply_kb(message.from_user.id))
        return

    # ====== 2FA SECRET ======
    clean_text = text.replace(" ", "").upper()
    if is_2fa_secret(clean_text) and not is_facebook_link(text) and "|" not in text:
        wait_msg = bot.reply_to(message, "⏳ 2FA Code নিচ্ছি...")
        code, ok = get_2fa_code(clean_text)
        bot.delete_message(message.chat.id, wait_msg.message_id)
        if ok:
            remaining = get_time_remaining()
            bot.reply_to(message,
                f"🔐 *2FA Code*\n\n"
                f"🔑 Secret: `{clean_text}`\n"
                f"━━━━━━━━━━━━━━━\n"
                f"🔢 Code: `{code}`\n"
                f"━━━━━━━━━━━━━━━\n"
                f"⏱️ মেয়াদ: *{remaining} সেকেন্ড* বাকি",
                parse_mode="Markdown", reply_markup=twofa_inline(clean_text))
        else:
            bot.reply_to(message, "❌ 2FA Code পাওয়া যায়নি! Secret Key চেক করুন।",
                reply_markup=reply_kb(message.from_user.id))
        return

    # ====== UID PROCESSING ======
    uid_val = password = twofa = ""
    source  = "direct"

    if "|" in text:
        parts    = [p.strip() for p in text.split("|")]
        raw_uid  = parts[0] if len(parts) > 0 else ""
        password = parts[1] if len(parts) > 1 else ""
        twofa    = parts[2] if len(parts) > 2 else ""
        uid_val, source = extract_uid_from_link(raw_uid)
    elif any(k in text.lower() for k in ["uid:", "password:", "2fa:"]):
        for line in text.split("\n"):
            line = line.strip()
            if line.lower().startswith("uid:"):      uid_val  = line.split(":", 1)[1].strip()
            elif line.lower().startswith("password:"): password = line.split(":", 1)[1].strip()
            elif line.lower().startswith("2fa:"):      twofa    = line.split(":", 1)[1].strip()
    else:
        uid_val, source = extract_uid_from_link(text)

    if not uid_val:
        if source and source.startswith("username_only:"):
            uname = source.split(":")[1]
            bot.reply_to(message,
                f"⚠️ Username পাওয়া গেছে কিন্তু UID বের করা যায়নি!\n👤 `{uname}`\n\nprofile.php?id= লিংক দিন।",
                parse_mode="Markdown")
        else:
            bot.reply_to(message,
                "❓ বুঝতে পারিনি!\n\n• UID নম্বর\n• Facebook লিংক\n• 2FA Secret Key\n• `uid | password | 2fa`",
                parse_mode="Markdown")
        return

    source_text = {
        "direct": "সরাসরি UID", "profile_link": "Profile লিংক",
        "numeric_url": "Facebook URL", "fb_short": "fb.com লিংক",
        "uid_param": "URL Parameter", "extracted": "লিংক থেকে বের করা",
        "username_resolved": "Username → UID"
    }.get(source, source)

    wait_msg = bot.reply_to(message, "⏳ Sheet এ সেভ করছি...")
    try:
        success = append_to_sheet(uid_val, password, twofa)
        bot.delete_message(message.chat.id, wait_msg.message_id)
        if success:
            # Stats আপডেট করো
            increment_user_stat(message.from_user)
            bot.reply_to(message,
                f"✅ *Sheet এ সেভ হয়েছে!*\n\n"
                f"🆔 UID: `{uid_val}`\n"
                f"🔑 Password: `{password if password else '—'}`\n"
                f"🔐 2FA: `{twofa if twofa else '—'}`\n\n"
                f"📌 উৎস: _{source_text}_",
                parse_mode="Markdown", reply_markup=reply_kb(message.from_user.id))
        else:
            bot.reply_to(message, "❌ Sheet এ সেভ হয়নি!")
    except Exception as e:
        bot.reply_to(message, f"❌ Error: {e}")

# ===== CALLBACKS =====
@bot.callback_query_handler(func=lambda c: True)
def handle_callback(call):
    global waiting_broadcast, waiting_sheet_id, bot_enabled

    # ---- 2FA Refresh ----
    if call.data.startswith("refresh_2fa:"):
        secret = call.data.split(":", 1)[1]
        code, ok = get_2fa_code(secret)
        if ok:
            remaining = get_time_remaining()
            bot.edit_message_text(
                f"🔐 *2FA Code*\n\n"
                f"🔑 Secret: `{secret}`\n"
                f"━━━━━━━━━━━━━━━\n"
                f"🔢 Code: `{code}`\n"
                f"━━━━━━━━━━━━━━━\n"
                f"⏱️ মেয়াদ: *{remaining} সেকেন্ড* বাকি",
                call.message.chat.id, call.message.message_id,
                parse_mode="Markdown", reply_markup=twofa_inline(secret))
            bot.answer_callback_query(call.id, f"✅ নতুন Code: {code}")
        else:
            bot.answer_callback_query(call.id, "❌ Code পাওয়া যায়নি!")
        return

    # ---- Bot ON ----
    if call.data == "bot_on":
        if call.from_user.id != ADMIN_ID:
            bot.answer_callback_query(call.id, "❌ Admin only!")
            return
        bot_enabled = True
        status = "🟢 চালু"
        bot.edit_message_text(
            f"⚙️ *Admin Panel*\n\n🤖 Bot Status: {status}\n🔗 Sheet ID:\n`{current_sheet_id}`",
            call.message.chat.id, call.message.message_id,
            parse_mode="Markdown", reply_markup=admin_inline())
        bot.answer_callback_query(call.id, "✅ Bot চালু হয়েছে!")
        return

    # ---- Bot OFF ----
    if call.data == "bot_off":
        if call.from_user.id != ADMIN_ID:
            bot.answer_callback_query(call.id, "❌ Admin only!")
            return
        bot_enabled = False
        status = "🔴 বন্ধ"
        bot.edit_message_text(
            f"⚙️ *Admin Panel*\n\n🤖 Bot Status: {status}\n🔗 Sheet ID:\n`{current_sheet_id}`",
            call.message.chat.id, call.message.message_id,
            parse_mode="Markdown", reply_markup=admin_inline())
        bot.answer_callback_query(call.id, "🔴 Bot বন্ধ হয়েছে!")
        return

    if call.data == "admin_back":
        status = "🟢 চালু" if bot_enabled else "🔴 বন্ধ"
        bot.edit_message_text(
            f"⚙️ *Admin Panel*\n\n🤖 Bot Status: {status}\n🔗 Sheet ID:\n`{current_sheet_id}`",
            call.message.chat.id, call.message.message_id,
            parse_mode="Markdown", reply_markup=admin_inline())

    elif call.data == "user_count":
        users = load_users()
        total = len(users)
        lines = [f"👥 *মোট User: {total}*\n"]
        for _, info in list(users.items())[-10:]:
            name  = info.get("name", "—")
            uname = f"@{info['username']}" if info.get("username") else "—"
            lines.append(f"• {name} ({uname})")
        if total > 10:
            lines.append(f"\n_...এবং আরো {total-10} জন_")
        bot.edit_message_text("\n".join(lines), call.message.chat.id, call.message.message_id,
            parse_mode="Markdown", reply_markup=admin_inline())

    # ---- User UID Stats ----
    elif call.data == "user_stats":
        stats = load_stats()
        if not stats:
            bot.edit_message_text("📊 এখনো কোনো UID সেভ হয়নি।",
                call.message.chat.id, call.message.message_id, reply_markup=admin_inline())
            return
        # Count অনুযায়ী sort করো
        sorted_stats = sorted(stats.values(), key=lambda x: x["count"], reverse=True)
        lines = ["📊 *User UID Statistics*\n_(বেশি থেকে কম)_\n"]
        for i, s in enumerate(sorted_stats, 1):
            name  = s.get("name", "—")
            uname = f"@{s['username']}" if s.get("username") else "—"
            count = s.get("count", 0)
            lines.append(f"{i}. {name} ({uname})\n   └ 🆔 *{count}* টি UID")
        bot.edit_message_text("\n".join(lines), call.message.chat.id, call.message.message_id,
            parse_mode="Markdown", reply_markup=admin_inline())

    elif call.data == "all_uid":
        try:
            data  = get_sheet_data()
            if len(data) <= 1:
                bot.edit_message_text("📋 Sheet এ কোনো UID নেই.",
                    call.message.chat.id, call.message.message_id, reply_markup=admin_inline())
                return
            rows  = data[1:]
            total = len(rows)
            chunk = []
            first = True
            for i, row in enumerate(rows, 1):
                u  = row[0] if len(row) > 0 else "—"
                p  = row[1] if len(row) > 1 else "—"
                f2 = row[2] if len(row) > 2 else "—"
                chunk.append(f"{i}. `{u}` | `{p}` | `{f2}`")
                if len(chunk) == 30:
                    txt = (f"📋 *সব UID ({total}টি):*\n\n" if first else "") + "\n".join(chunk)
                    if first:
                        bot.edit_message_text(txt, call.message.chat.id, call.message.message_id,
                            parse_mode="Markdown", reply_markup=admin_inline())
                        first = False
                    else:
                        bot.send_message(call.message.chat.id, txt, parse_mode="Markdown")
                    chunk = []
            if chunk:
                txt = (f"📋 *সব UID ({total}টি):*\n\n" if first else "") + "\n".join(chunk)
                if first:
                    bot.edit_message_text(txt, call.message.chat.id, call.message.message_id,
                        parse_mode="Markdown", reply_markup=admin_inline())
                else:
                    bot.send_message(call.message.chat.id, txt, parse_mode="Markdown")
        except Exception as e:
            bot.edit_message_text(f"❌ Error: {e}", call.message.chat.id, call.message.message_id, reply_markup=admin_inline())

    elif call.data == "stats":
        try:
            data        = get_sheet_data()
            total_uid   = max(0, len(data) - 1)
            total_users = len(load_users())
            status      = "🟢 চালু" if bot_enabled else "🔴 বন্ধ"
            bot.edit_message_text(
                f"📈 *পরিসংখ্যান*\n\n"
                f"🤖 Bot Status: {status}\n"
                f"👥 মোট User: *{total_users}*\n"
                f"🆔 মোট UID: *{total_uid}*\n"
                f"🔗 Sheet ID:\n`{current_sheet_id}`",
                call.message.chat.id, call.message.message_id,
                parse_mode="Markdown", reply_markup=admin_inline())
        except Exception as e:
            bot.edit_message_text(f"❌ Error: {e}", call.message.chat.id, call.message.message_id, reply_markup=admin_inline())

    elif call.data == "broadcast":
        waiting_broadcast = True
        bot.edit_message_text(
            "📣 *Broadcast Message*\n\nএখন যে message পাঠাবেন সব user পাবে:",
            call.message.chat.id, call.message.message_id, parse_mode="Markdown")

    elif call.data == "change_sheet":
        waiting_sheet_id = True
        bot.edit_message_text(
            "🔗 *নতুন Sheet ID পাঠান:*\n\n"
            "`https://docs.google.com/spreadsheets/d/`**`এখানে`**`/edit`\n\n"
            "⚠️ Editor access দিন:\n`jony-645@phrasal-waters-495813-k5.iam.gserviceaccount.com`",
            call.message.chat.id, call.message.message_id, parse_mode="Markdown")

    elif call.data == "clear_sheet":
        bot.edit_message_text(
            "⚠️ *সত্যিই Sheet পরিষ্কার করতে চান?*\n\nসব UID মুছে যাবে!",
            call.message.chat.id, call.message.message_id,
            parse_mode="Markdown", reply_markup=confirm_clear_inline())

    elif call.data == "confirm_clear":
        try:
            clear_sheet_data()
            bot.edit_message_text("🗑️ *Sheet সফলভাবে পরিষ্কার হয়েছে!*",
                call.message.chat.id, call.message.message_id,
                parse_mode="Markdown", reply_markup=admin_inline())
        except Exception as e:
            bot.edit_message_text(f"❌ Error: {e}", call.message.chat.id, call.message.message_id, reply_markup=admin_inline())

    bot.answer_callback_query(call.id)

print("✅ Bot চালু হয়েছে...")
bot.polling(none_stop=True)
