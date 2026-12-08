import os

version_file = os.path.join(os.path.dirname(__file__), "..", "QtScrcpy", "appversion")
with open(version_file, "w", encoding="utf-8") as f:
    f.write("4.2.1")
print("Generated version: 4.2.1")
