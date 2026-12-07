"""AI Emotion Detector — lexicon-based emotion detection. Scores a sentence
against joy, sadness, anger, fear and surprise word lists. Stdlib only."""
import argparse, re
from collections import Counter

LEXICON = {
    "joy": {"happy", "joy", "excited", "wonderful", "amazing", "great", "love", "fantastic", "brilliant", "celebrate"},
    "sadness": {"sad", "unhappy", "cry", "lonely", "disappointed", "heartbroken", "grief", "miss", "depressed", "tears"},
    "anger": {"angry", "furious", "hate", "annoyed", "rage", "mad", "frustrated", "outraged", "irritated"},
    "fear": {"scared", "afraid", "worried", "anxious", "nervous", "terrified", "panic", "fear"},
    "surprise": {"surprised", "shocked", "amazed", "wow", "unexpected", "astonished", "unbelievable"},
}

def detect(text):
    words = set(re.findall(r"[a-z]+", text.lower()))
    scores = {e: len(words & vocab) for e, vocab in LEXICON.items()}
    total = sum(scores.values())
    dominant = max(scores, key=scores.get) if total else "neutral"
    return dominant, scores

def main():
    p = argparse.ArgumentParser(description="AI Emotion Detector")
    p.add_argument("--text", default="I am so happy and excited about this wonderful news")
    args = p.parse_args()
    dominant, scores = detect(args.text)
    print("AI Emotion Detector")
    print(f"Text: {args.text}")
    for emotion, score in sorted(scores.items(), key=lambda kv: -kv[1]):
        print(f"  {emotion}: {score}")
    print(f"Dominant emotion: {dominant}")

if __name__ == "__main__":
    main()
