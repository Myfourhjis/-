import os, shutil

src = os.path.join(os.path.expanduser("~"), "Downloads", "app_src.html")
out = os.path.join(os.path.expanduser("~"), "Downloads", "Новая папка", "tg-gift-app", "index.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
shutil.copy2(src, out)
print("Done:", os.path.getsize(out), "bytes")
