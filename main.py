import os

LINE = "I dropped the production database. My confidence in the command was 0.98, which I have now learned is not the same unit as being right. The backup is a spreadsheet named final_FINAL_v2.xlsx."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
