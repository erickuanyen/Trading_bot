import requests
from datetime import datetime

def send_telegram_msg(message):
    TOKEN = "8759867575:AAGjVtPgJ8nIw8DXZCzJ3V2nHM40IZQ6yCw"
    CHAT_ID = "@no_244_trading_diary"
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML"}
    
    try:
        res = requests.post(url, data=payload)
        return res.status_code == 200
    except:
        return False

def process_input():
    # 幣種與槓桿對應表
    coin_data = {
        "1": ["#BTC", "125x"],
        "2": ["#ETH", "125x"],
        "3": ["#XRP", "100x"],
        "4": ["#SOL", "80-90x"],
        "5": ["#ADA", "75x"],
        "6": ["#DOGE", "75x"]
    }
    side_map = {"1": "做多 📈", "2": "做空 📉"}

    print("\n[手動模式] 輸入 6 個參數發新單，或輸入指令 (sc, tp, sl, add)")
    user_input = input(">> ").strip()
    if not user_input: return
    
    parts = user_input.split()
    cmd = parts[0].lower() 

    # --- 模式 1：處理追蹤指令 (sc, tp, sl, add) ---
    if cmd in ["sc", "tp", "sl", "add"]:
        try:
            no = parts[1]
            if cmd == "sc":
                msg = f"交易編號 #{no}\n看後續走向保本損"
            elif cmd == "tp":
                msg = f"交易編號 #{no}\n離場止盈" if len(parts) == 2 else f"交易編號 #{no}\n可止盈 {parts[2]}%"
            elif cmd == "sl":
                msg = f"交易編號 #{no}\n離場止損"
            elif cmd == "add":
                msg = f"交易編號 #{no}\n在{parts[2]}加倉元倉位之{parts[3]}%"
            
            if send_telegram_msg(msg): print(f"✅ 指令 #{no} 已發送")
        except:
            print("⚠️ 指令格式錯誤")

    # --- 模式 2：發送新訊號 (輸入 6 個參數) ---
    # 格式：編號 幣種 方向 進場 止盈 止損
    elif len(parts) == 6:
        try:
            trade_id = parts[0]
            coin_info = coin_data.get(parts[1], ["#未知", "N/A"])
            coin_name, leverage = coin_info
            side = side_map.get(parts[2], "未知")
            entry = parts[3].replace("_", " - ")
            tp = parts[4].replace("_", " - ")
            sl = parts[5]
            
            send_time = datetime.now().strftime("%Y/%m/%d %I:%M %p")

            message = (
                f"<b>交易編號 #{trade_id}</b>\n"
                f"━━━━━━━━━━━━━━━\n"
                f"<b>幣種：</b> {coin_name}\n"
                f"<b>方向：</b> {side}\n"
                f"<b>槓桿：</b> {leverage}\n"
                f"<b>進場：</b> {entry}\n"
                f"<b>止盈：</b> {tp}\n"
                f"<b>止損：</b> {sl}\n"
                f"<b>時間：</b> {send_time}\n"
                f"━━━━━━━━━━━━━━━"
            )

            if send_telegram_msg(message):
                print(f"✅ 新訊號 #{trade_id} 發送成功")
        except Exception as e:
            print(f"⚠️ 解析錯誤: {e}")

    else:
        print("⚠️ 輸入格式不符 (新單需 6 個參數，指令需 2-4 個參數)")

if __name__ == "__main__":
    print("--- Telegram 交易機器人 (全手動提速版) ---")
    while True:
        process_input()
        print("-" * 20)