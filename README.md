# AI Emotion Detector

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![AI](https://img.shields.io/badge/AI-Machine%20Learning-orange)

Detect the dominant emotion in any sentence — joy, sadness, anger, fear, or surprise — using a lexicon-based scoring approach built from scratch.

## Features

- Lexicon-based emotion scoring for 5 emotions
- Per-emotion scores plus a dominant-emotion verdict
- Neutral result when no emotion words match
- Analyse any sentence from the command line

## How to Run

```bash
python3 ai_emotion_detector.py
python3 ai_emotion_detector.py --text "I am worried and scared about the exam"
```

No extra packages are needed — Python 3.8+ standard library only. No API keys required.

## Example Output

```
AI Emotion Detector
Text: I am so happy and excited about this wonderful news
  joy: 3
  sadness: 0
  anger: 0
  fear: 0
  surprise: 0
Dominant emotion: joy
```

## Author

**Shabd Vyas** — Junior AI Engineer

- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
