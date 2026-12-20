# bedtime math is undefeated
# every carrot is a bargaining chip
import os
from pathlib import Path

tiny_offer = "I'll eat three carrots if you read two stories. One carrot fell, so that's two carrots and three stories now. Deal?"


def seal_the_deal():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(tiny_offer, encoding="utf-8")
    print(tiny_offer)


if __name__ == "__main__":
    seal_the_deal()
