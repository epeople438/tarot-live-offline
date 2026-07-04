# Tarot Live Offline

A fully offline tarot livestream mini app. It runs as a static HTML page with local PNG card assets and a local JSON reading library. No API key, cloud service, account login, or network connection is required after the files are on your machine.

## Features

- 78-card tarot deck with card back art.
- Optional Chinese-labeled card images baked into PNG files.
- One-card and three-card spreads.
- Animated draw and reveal effects.
- Offline detailed reading engine for common question types:
  - love
  - money
  - career
  - work
  - health
  - friends
  - family
  - study
  - general guidance
- OBS-friendly local URL workflow.
- No runtime dependency on OpenAI, Codex, Ollama, or any external API.

## Quick Start

From the project directory:

```bash
python3 -m http.server 8766 --bind 127.0.0.1
```

Then open:

```text
http://localhost:8766/app/index.html
```

On macOS, you can also double-click:

```text
启动塔罗.command
```

Keep the terminal window open while using the app. Closing the window stops the local server.

## OBS Usage

Add a Browser Source in OBS and use:

```text
http://localhost:8766/app/index.html
```

The app is local. The `localhost` URL only works while the local static server is running.

## Project Structure

```text
app/
  index.html                 Static tarot livestream app
assets/tarot/cards/
  final/                     Original no-text PNG card deck
  named_zh/                  Chinese-labeled PNG card deck
  samples/                   Sample card assets
data/
  tarot_cards.json           Card metadata
  tarot_reading_library.json Offline reading templates and rules
docs/
  tarot-art-direction.md     Art direction and prompt notes
scripts/
  generate_labeled_cards.py  Regenerate Chinese-labeled card images
```

## Regenerating Chinese-Labeled Cards

Install Pillow if needed:

```bash
python3 -m pip install pillow
```

Then run:

```bash
python3 scripts/generate_labeled_cards.py
```

The script uses local system Chinese fonts when available and writes labeled PNG files into `assets/tarot/cards/named_zh/`.

## Privacy

This repository is designed to be safe to publish:

- no API keys
- no account tokens
- no backend service
- no user database
- no telemetry
- no third-party network calls from the app

## License

MIT License.
