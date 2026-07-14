import os

def read_files(folder):
    for root, dirs, files in os.walk(folder):
        for file in files:
            if file.endswith(".py"):
                path = os.path.join(root, file)
                
                print(f"\n--- {path} ---")
                
                with open(path, "r", encoding="utf-8") as f:
                    print(f.read())

read_files(".")