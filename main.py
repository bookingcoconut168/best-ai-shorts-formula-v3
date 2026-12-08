import os

FORMULA = (
    "HOOK 0-2s alarm 06:00: 'AI farmed overnight-+$37.' Loop: what broke? "
    "CAPS word-by-word Montserrat low-third, yellow $=proof. "
    "02:00 buy 03:30 stake 05:00 sell; 14s re-hook 'crashed'; 22s error; "
    "26s +$37 'Double tomorrow?' TOOLS CapCut, ElevenLabs, 1080x1920/30. "
    "Series: alarm/$/Q."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)

if __name__ == "__main__":
    main()
