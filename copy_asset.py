import shutil
import os

src = r"C:\Users\Asus\.gemini\antigravity\brain\96db2f73-8e92-4d8f-bc04-6ae9b36fb1ce\modern_library_bg_1773857494779.png"
dst_dir = r"c:\Users\Asus\Downloads\library-management -system\static\images"
dst = os.path.join(dst_dir, "login_bg.png")

if not os.path.exists(dst_dir):
    os.makedirs(dst_dir)

shutil.copy2(src, dst)
print(f"Copied {src} to {dst}")
