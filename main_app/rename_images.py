import os
from collections import defaultdict

# ✅ Automatically detect project base directory (where manage.py is)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 🧭 Path jahan tere images hain — apne folder ka path yahan likh
image_dir = os.path.join(BASE_DIR, "main_app", "springimge2", "springimges")

# 🧮 Track duplicate file names
file_count = defaultdict(int)

print(f"🔍 Scanning images inside: {image_dir}\n")

# 🔁 Go through all files
for root, dirs, files in os.walk(image_dir):
    for filename in files:
        name, ext = os.path.splitext(filename)
        ext = ext.lower()

        # 🎨 Sirf image files rename karni hain
        if ext in [".jpg", ".jpeg", ".png", ".webp", ".gif"]:
            file_count[name] += 1
            if file_count[name] > 1:
                new_name = f"{name}_{file_count[name]}{ext}"
                old_path = os.path.join(root, filename)
                new_path = os.path.join(root, new_name)
                os.rename(old_path, new_path)
                print(f"✅ Renamed: {filename} → {new_name}")

print("\n🎉 All duplicate images renamed successfully!")

# 💡 Extra tip
print("\nNow run the following commands to refresh static files:")
print("python manage.py collectstatic --clear")
print("python manage.py collectstatic")
