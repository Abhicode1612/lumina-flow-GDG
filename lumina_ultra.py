import os
import shutil
import psutil
import tkinter as tk
from threading import Thread
import time
from dotenv import load_dotenv

load_dotenv()


raw_path = os.getenv("WATCH_PATH", "/Users/abhishekgupta/Desktop/Test")
WATCH_PATH = os.path.abspath(os.path.expanduser(raw_path))
DRY_RUN = os.getenv("DRY_RUN", "False").lower() == "true"


EXTENSIONS = {
    "Documents": [".pdf", ".docx", ".txt"],
    "Spreadsheets": [".xlsx", ".csv", ".xls"],
    "Presentations": [".pptx", ".ppt"],
    "Images": [".jpg", ".png", ".heic", ".jpeg",".mov"],
    "Code": [".py", ".js", ".json", ".html"],
    "Compressed": [".zip", ".rar"],
    "Screenshots": [],
    "DCG-FOLDER": [".sql",".conf"] 
}

class LuminaFlow:
    def __init__(self):
        self.current_color = "#00ffcc"
        self.thick = 8
        self.bars = []
        self.glow_active = False
        self.glow_state = True
        self.last_state = None
        self.dry_logged = set()  
        self.last_status = None 

        self.create_bar("top")
        self.create_bar("bottom")
        self.create_bar("left")
        self.create_bar("right")

        Thread(target=self.automation_loop, daemon=True).start()

        print("🚀 LuminaFlow System Active")
        print(f"📂 Monitoring: {WATCH_PATH}")
        print(f"🧪 Dry Run Mode: {DRY_RUN}")

        self.bars[0].mainloop()

    def create_bar(self, side):
        root = tk.Toplevel() if self.bars else tk.Tk()
        root.overrideredirect(True)
        root.attributes("-topmost", True)
        sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
        coords = {
            "top": (sw, self.thick, 0, 0),
            "bottom": (sw, self.thick, 0, sh - self.thick),
            "left": (self.thick, sh, 0, 0),
            "right": (self.thick, sh, sw - self.thick, 0)
        }
        w, h, x, y = coords[side]
        root.geometry(f"{w}x{h}+{x}+{y}")
        root.config(bg=self.current_color)
        self.bars.append(root)

    def update_bars(self):
        for bar in self.bars:
            bar.config(bg=self.current_color)

    def glow_red(self):
        if not self.glow_active: return
        color = "#ff3333" if self.glow_state else "#cc0000"
        self.glow_state = not self.glow_state
        for bar in self.bars: bar.config(bg=color)
        self.bars[0].after(300, self.glow_red)

    def organize_files(self):
        if not os.path.exists(WATCH_PATH):
            return

        files_in_dir = os.listdir(WATCH_PATH)
        valid_files = [f for f in files_in_dir if not f.startswith('.') and os.path.isfile(os.path.join(WATCH_PATH, f))]

        if not valid_files:
            if self.last_status != "idle":
                print("✨ Everything is tidy. Nothing to organize.")
                self.last_status = "idle"
            return

        moved_any = False

        for file in valid_files:
            src = os.path.join(WATCH_PATH, file)
            ext = os.path.splitext(file)[1].lower()
            target_folder = None

            if "screenshot" in file.lower():
                target_folder = "Screenshots"
            else:
                for folder, exts in EXTENSIONS.items():
                    if ext in exts:
                        target_folder = folder
                        break

            if target_folder:
                dest_dir = os.path.join(WATCH_PATH, target_folder)
                dest = os.path.join(dest_dir, file)

                if DRY_RUN:
                    if src not in self.dry_logged:
                        print(f"[DRY-RUN] Would organize: {file}")
                        self.dry_logged.add(src)
                        moved_any = True
                else:
                    os.makedirs(dest_dir, exist_ok=True)
                    try:
                        shutil.move(src, dest)
                        print(f"🧹 Organized to: {target_folder}")
                        moved_any = True
                        self.last_status = "active"
                    except Exception as e:
                        print(f"❌ Error moving {file}: {e}")

    def automation_loop(self):
        while True:
            cpu = psutil.cpu_percent(interval=1)
            
            if cpu < 30:
                self.current_color = "#00ffcc"
                self.thick = 8
                self.glow_active = False
            elif cpu < 70:
                self.current_color = "#ffcc00"
                self.thick = 10
                self.glow_active = False
            else:
                self.current_color = "#ff3333"
                self.thick = 12
                if not self.glow_active:
                    self.glow_active = True
                    self.glow_red()

            if not self.glow_active:
                self.update_bars()

            if self.current_color != self.last_state:
                print(f"[{time.strftime('%H:%M:%S')}] CPU Status: {cpu}%")
                self.last_state = self.current_color

            self.organize_files()
            time.sleep(2)

if __name__ == "__main__":
    LuminaFlow()