from pynput import keyboard
from datetime import datetime

log = []

def on_press(key):
    # Lấy thời gian hiện tại
    current_time = datetime.now().strftime("%H:%M:%S")

    try:
        key_text = key.char
    except AttributeError:
        key_text = str(key)

    message = f"[{current_time}] {key_text}"

    print(message)
    log.append(message)

    # ESC để thoát
    if key == keyboard.Key.esc:
        return False

print("Đang ghi phím... Nhấn ESC để dừng.\n")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()

# Lưu file log
with open("log.txt", "w", encoding="utf-8") as f:
    for item in log:
        f.write(item + "\n")

print("\nĐã lưu vào log.txt")