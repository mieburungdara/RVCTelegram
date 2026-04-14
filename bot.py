import os
import logging
import shutil
import urllib.request
import zipfile
from pathlib import Path
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

# Setup logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Try to import rvc-python
try:
    from rvc_python.infer import RVCInference
    RVC_AVAILABLE = True
except ImportError:
    RVC_AVAILABLE = False
    logging.warning("rvc-python not available. Voice conversion will not work. Please install rvc-python with Python 3.10")

# Bot token - replace with your actual token from @BotFather
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '8754639454:AAGoZSLlfZXO76Imq-7Mdi1r0InmTCgtyZg')

# RVC model config
MODEL_DIR = 'rvc_model'
MODEL_NAME = 'zetaTest'
MODEL_URL = 'https://huggingface.co/megaaziib/my-rvc-models-collection/resolve/main/zetaTest.zip?download=true'
MODEL_PATH = os.path.join(MODEL_DIR, f"{MODEL_NAME}.pth")
MODEL_ZIP_PATH = os.path.join(MODEL_DIR, f"{MODEL_NAME}.zip")


def download_and_extract_model():
    """Download the RVC model zip and extract it into MODEL_DIR."""
    os.makedirs(MODEL_DIR, exist_ok=True)
    if not os.path.exists(MODEL_ZIP_PATH):
        logging.info(f"Downloading RVC model from {MODEL_URL}")
        try:
            urllib.request.urlretrieve(MODEL_URL, MODEL_ZIP_PATH)
            logging.info(f"Downloaded model zip to {MODEL_ZIP_PATH}")
        except Exception as e:
            logging.error(f"Failed to download model zip: {e}")
            return False

    try:
        with zipfile.ZipFile(MODEL_ZIP_PATH, 'r') as archive:
            archive.extractall(MODEL_DIR)
            logging.info(f"Extracted model archive to {MODEL_DIR}")
    except Exception as e:
        logging.error(f"Failed to extract model zip: {e}")
        return False

    return True


def ensure_model_available():
    """Ensure the RVC model exists locally, downloading it if necessary."""
    if os.path.exists(MODEL_PATH):
        return MODEL_PATH

    logging.info(f"Model '{MODEL_PATH}' not found. Attempting to download and extract.")
    if not download_and_extract_model():
        return None

    if os.path.exists(MODEL_PATH):
        return MODEL_PATH

    # Try to find any .pth file in the model directory as a fallback.
    for candidate in Path(MODEL_DIR).glob('*.pth'):
        logging.info(f"Found fallback model file: {candidate}")
        return str(candidate)

    logging.error("Model file not found after download and extraction.")
    return None


def is_ffmpeg_available():
    return shutil.which('ffmpeg') is not None


def safe_remove(path):
    try:
        if path and os.path.exists(path):
            os.remove(path)
    except Exception as e:
        logging.warning(f"Failed to remove file {path}: {e}")


async def safe_delete_message(bot, chat_id, message_id):
    try:
        await bot.delete_message(chat_id=chat_id, message_id=message_id)
    except Exception as e:
        logging.warning(f"Failed to delete message {message_id}: {e}")


# Initialize RVC if available
rvc = None
if RVC_AVAILABLE:
    try:
        model_path = ensure_model_available()
        if model_path:
            rvc = RVCInference(device="cpu")  # Use "cuda:0" for GPU if available
            rvc.load_model(model_path)
            
            # Configure RVC inference parameters
            rvc.f0method = "harvest"
            rvc.f0up_key = 14
            rvc.index_rate = 0.3
            rvc.filter_radius = 3
            rvc.resample_sr = 0
            rvc.rms_mix_rate = 0.1
            rvc.protect = 0.33
            
            logging.info("RVC model loaded successfully with configured parameters")
        else:
            logging.error("RVC model is not available and could not be downloaded.")
    except Exception as e:
        logging.error(f"Failed to load RVC model: {e}")
        rvc = None

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when the command /start is issued."""
    welcome_message = """
Welcome to RVC Telegram Bot!

Send me a voice message or audio file, and I'll convert it using RVC (Retrieval-based Voice Conversion).

Note: Make sure rvc-python is properly installed and a model is loaded.
    """
    await update.message.reply_text(welcome_message)

async def handle_voice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle voice messages."""
    if not RVC_AVAILABLE:
        await update.message.reply_text("RVC library is not installed. Please install rvc-python with Python 3.10.\n\nRun: pip install rvc-python")
        return
    if rvc is None:
        await update.message.reply_text("RVC model is not loaded. Please check MODEL_PATH and ensure the model file exists.")
        return

    await update.message.reply_text("Voice note diterima dan akan diproses.")

    # Download the voice file
    voice = update.message.voice
    file = await context.bot.get_file(voice.file_id)
    file_path = f"temp_{update.message.message_id}.ogg"
    wav_path = None
    output_path = None
    converted_voice_path = None
    await file.download_to_drive(file_path)

    try:
        if not is_ffmpeg_available():
            await update.message.reply_text(
                "ffmpeg tidak tersedia di sistem. Silakan install ffmpeg agar bot bisa mengonversi audio."
            )
            return

        # Convert to WAV if needed (rvc-python expects WAV)
        import subprocess
        wav_path = f"temp_{update.message.message_id}.wav"
        subprocess.run(['ffmpeg', '-i', file_path, wav_path], check=True)

        # Perform voice conversion
        output_path = f"output_{update.message.message_id}.wav"
        rvc.infer_file(wav_path, output_path)

        # Send config information before the converted voice note
        config_info = (
            f"RVC config:\n"
            f"- f0method: {rvc.f0method}\n"
            f"- f0up_key: {rvc.f0up_key}\n"
            f"- index_rate: {rvc.index_rate}\n"
            f"- filter_radius: {rvc.filter_radius}\n"
            f"- resample_sr: {rvc.resample_sr}\n"
            f"- rms_mix_rate: {rvc.rms_mix_rate}\n"
            f"- protect: {rvc.protect}"
        )
        await update.message.reply_text(config_info)

        converted_voice_path = f"converted_{update.message.message_id}.ogg"
        subprocess.run(['ffmpeg', '-y', '-i', output_path, converted_voice_path], check=True)

        with open(converted_voice_path, 'rb') as audio_file:
            await context.bot.send_voice(chat_id=update.effective_chat.id, voice=audio_file)

        await safe_delete_message(context.bot, update.effective_chat.id, update.message.message_id)

    except Exception as e:
        logging.error(f"Error processing voice: {e}")
        await update.message.reply_text("Sorry, there was an error processing your voice message.")

    finally:
        safe_remove(file_path)
        safe_remove(wav_path)
        safe_remove(output_path)
        safe_remove(converted_voice_path)

async def handle_audio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle audio files."""
    if not RVC_AVAILABLE or rvc is None:
        await update.message.reply_text("RVC is not available. Please check the installation.")
        return

    await update.message.reply_text("Audio file diterima dan akan diproses.")

    # Download the audio file
    audio = update.message.audio
    file = await context.bot.get_file(audio.file_id)
    file_path = f"temp_{update.message.message_id}.{audio.file_name.split('.')[-1]}"
    wav_path = None
    output_path = None
    converted_voice_path = None
    await file.download_to_drive(file_path)

    try:
        if not is_ffmpeg_available():
            await update.message.reply_text(
                "ffmpeg tidak tersedia di sistem. Silakan install ffmpeg agar bot bisa mengonversi audio."
            )
            return

        # Convert to WAV if needed
        import subprocess
        wav_path = f"temp_{update.message.message_id}.wav"
        subprocess.run(['ffmpeg', '-i', file_path, wav_path], check=True)

        # Perform voice conversion
        output_path = f"output_{update.message.message_id}.wav"
        rvc.infer_file(wav_path, output_path)

        config_info = (
            f"RVC config:\n"
            f"- f0method: {rvc.f0method}\n"
            f"- f0up_key: {rvc.f0up_key}\n"
            f"- index_rate: {rvc.index_rate}\n"
            f"- filter_radius: {rvc.filter_radius}\n"
            f"- resample_sr: {rvc.resample_sr}\n"
            f"- rms_mix_rate: {rvc.rms_mix_rate}\n"
            f"- protect: {rvc.protect}"
        )
        await update.message.reply_text(config_info)

        converted_voice_path = f"converted_{update.message.message_id}.ogg"
        subprocess.run(['ffmpeg', '-y', '-i', output_path, converted_voice_path], check=True)

        with open(converted_voice_path, 'rb') as audio_file:
            await context.bot.send_voice(chat_id=update.effective_chat.id, voice=audio_file)

        await safe_delete_message(context.bot, update.effective_chat.id, update.message.message_id)

    except Exception as e:
        logging.error(f"Error processing audio: {e}")
        await update.message.reply_text("Sorry, there was an error processing your audio file.")

    finally:
        safe_remove(file_path)
        safe_remove(wav_path)
        safe_remove(output_path)
        safe_remove(converted_voice_path)

def main():
    """Start the bot."""
    application = ApplicationBuilder().token(TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.VOICE, handle_voice))
    application.add_handler(MessageHandler(filters.AUDIO, handle_audio))

    # Start the bot
    application.run_polling()

if __name__ == '__main__':
    main()