import os
import time
from datetime import datetime

try:
    import pyautogui
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyautogui"])
    import pyautogui

try:
    from PIL import ImageGrab
except ImportError:
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pillow"])
    from PIL import ImageGrab


def get_folder():
    today = datetime.now().strftime("%Y-%m-%d")
    folder = os.path.join("screenshots", today)
    os.makedirs(folder, exist_ok=True)
    return folder


def main():
    INTERVAL = 10  # giây

    print("=" * 52)
    print("  AUTO SCREENSHOT  —  chụp màn hình tự động")
    print("=" * 52)
    print(f"  Tần suất : mỗi {INTERVAL} giây")
    print(f"  Lưu tại  : screenshots/YYYY-MM-DD/HH-MM-SS.png")
    print(f"  Dừng     : Ctrl+C")
    print("=" * 52)

    count = 0
    try:
        while True:
            count += 1
            ts   = datetime.now()
            name = ts.strftime("%H-%M-%S") + ".png"
            path = os.path.join(get_folder(), name)

            print(f"\n[{ts.strftime('%Y-%m-%d %H:%M:%S')}] Chụp #{count}...", end=" ", flush=True)
            try:
                img = ImageGrab.grab()
                img.save(path)
                size_kb = os.path.getsize(path) // 1024
                print(f"✓  {path}  ({size_kb} KB)")
            except Exception as e:
                print(f"✗  Lỗi: {e}")

            time.sleep(INTERVAL)

    except KeyboardInterrupt:
        print(f"\n\n  Đã dừng. Tổng ảnh đã chụp: {count - 1}")
        print("  Ảnh lưu trong thư mục: screenshots/")


if __name__ == "__main__":
    main()
