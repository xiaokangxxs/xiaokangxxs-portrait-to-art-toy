# Install / 安装

```bash
npx skills add xiaokangxxs/xiaokangxxs-portrait-to-art-toy
```

Alternatively copy the directory into your agent's supported skill location, or paste UNIVERSAL_SINGLE_FILE.md into any image-capable agent. Image generation is provided by the agent, not by the Python script. The compositor works locally after installing Pillow; no API key is needed for composition.

```bash
python -m pip install -r requirements.txt
python scripts/compose.py --portrait inputs/photo.jpg --toy inputs/toy.png --output outputs/poster.png --title 'GARDEN WALKER' --note 'White Tee' --description 'A soft vinyl collectible inspired by a sunny garden portrait.' --edition 1
python -m unittest discover -s tests -v
```

Optional --bold-font, --note-font, --body-font take local licensed TTF/OTF files. --ink '#24382c' overrides type color, --leader X Y gives endpoint in lower-panel pixels, after visually checking it avoids hands/faces. Without a handwriting font, the script uses an italic sans fallback and prints a warning. Inspect the actual image: geometry checks cannot validate identity or anatomy.
