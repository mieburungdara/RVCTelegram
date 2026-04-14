# RVCTelegram

A Telegram bot that integrates RVC (Retrieval-based Voice Conversion) for real-time voice conversion.

## Features

- Accepts voice messages and audio files
- Converts voice using RVC models
- Returns converted audio back to the user

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install rvc-python (requires Python 3.10):
   ```bash
   pip install rvc-python
   ```

   Install `ffmpeg` system dependency:
   ```bash
   sudo apt install ffmpeg
   ```

   If `pyworld` fails to build, install Python headers and build tools first:
   ```bash
   sudo apt install python3-dev build-essential
   ```

   For GPU support (recommended):
   ```bash
   pip install torch==2.1.1+cu118 torchaudio==2.1.1+cu118 --index-url https://download.pytorch.org/whl/cu118
   ```

4. The bot token is already configured in the code.

5. The bot can automatically download a default model if the local model is missing. It will use the following Hugging Face URL:
   `https://huggingface.co/megaaziib/my-rvc-models-collection/resolve/main/zetaTest.zip?download=true`

6. If you want to use a custom model, place your `.pth` model file in `rvc_model/` and update `bot.py` if needed.

   You can download pre-trained RVC models from:
   - [Hugging Face RVC models](https://huggingface.co/models?search=rvc)
   - [RVC model collection](https://github.com/daswer123/rvc-python#model-management)

## Usage

Run the bot:
```bash
python bot.py
```

Send voice messages or audio files to your bot, and it will convert them using the loaded RVC model.

## Requirements

- Python 3.10 (recommended for rvc-python compatibility)
- ffmpeg (for audio conversion)
- A trained RVC model

## Note

Due to compatibility issues with Python 3.12, rvc-python installation may fail. It's recommended to use Python 3.10 as specified in the rvc-python documentation.