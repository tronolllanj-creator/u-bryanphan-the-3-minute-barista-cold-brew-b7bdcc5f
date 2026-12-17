import os
import sys

TEXT = "60g coffee, 480g water 1:8, grind coarse raw sugar, stir to wet, cover, steep 16h fridge, paper filter, dilute 1:1 over ice, Secret: never squeeze filter/grounds (bitter fines)"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}{os.sep}entry.txt"
    
    content = TEXT + "\n"
    
    if not (1 <= len(content) <= 180 and content.strip()):
        raise ValueError("content validation failed")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    # best-effort mirror to /output/entry.txt if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
