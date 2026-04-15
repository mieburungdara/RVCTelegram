# RVCTelegram

A Telegram bot that converts voice using RVC (Retrieval-based Voice Conversion).

## Installation

### Option 1: Local Installation

1. Clone this repository
2. Run the setup script:
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

   This will:
   - Create Python 3.10 virtual environment
   - Install all dependencies
   - Download the RVC model
   - Install system dependencies

   Or, if you prefer manual setup:
   1. Create and activate a Python 3.10 virtual environment:
      ```bash
      python3.10 -m venv venv310
      source venv310/bin/activate
      ```

   2. Install Python dependencies:
      ```bash
      pip install -r requirements.txt
      pip install rvc-python
      ```

   3. Install system dependencies:
      ```bash
      sudo apt install ffmpeg python3-dev build-essential
      ```

   4. Optional GPU support:
      ```bash
      pip install torch==2.1.1+cu118 torchaudio==2.1.1+cu118 --index-url https://download.pytorch.org/whl/cu118
      ```

### Option 2: Google Colab Installation (Recommended for Beginners)

Google Colab menyediakan environment gratis dengan GPU untuk menjalankan RVC bot. Ikuti langkah-langkah berikut:

#### Langkah 1: Persiapan Colab
1. Buka [Google Colab](https://colab.research.google.com/)
2. Klik **"New Notebook"** untuk membuat notebook baru
3. Rename notebook dengan nama yang sesuai (contoh: `RVCTelegram_Bot.ipynb`)

#### Langkah 2: Setup Environment Colab
Jalankan cell pertama untuk setup environment:

```python
# Cell 1: Setup Environment
!apt-get update && apt-get install -y ffmpeg python3-dev build-essential git
!pip install torch==2.1.1+cu121 torchaudio==2.1.1+cu121 --index-url https://download.pytorch.org/whl/cu121
```

#### Langkah 3: Clone Repository
Clone repository ke Colab:

```python
# Cell 2: Clone Repository
!git clone https://github.com/mieburungdara/RVCTelegram.git
%cd RVCTelegram
```

#### Langkah 4: Install Dependencies
Install semua dependencies Python:

```python
# Cell 3: Install Dependencies
!pip install -r requirements.txt
!pip install rvc-python
!pip install pyTelegramBotAPI
!pip install python-telegram-bot
!pip install nest-asyncio
```

#### Langkah 5: Setup Model RVC
Download atau upload model RVC:

```python
# Cell 4: Setup Model Directory
!mkdir -p rvc_model

# Option A: Download model default (jika tersedia)
# !wget -O rvc_model/model.pth [URL_MODEL_ANDA]

# Option B: Upload model dari Google Drive
from google.colab import drive
drive.mount('/content/drive')

# Copy model dari Drive ke folder rvc_model
!cp "/content/drive/My Drive/path/to/your/model.pth" rvc_model/
!cp "/content/drive/My Drive/path/to/your/model.index" rvc_model/
```

#### Langkah 6: Setup Bot Token
Setup Telegram Bot Token dengan aman:

```python
# Cell 5: Setup Bot Token (GANTI DENGAN TOKEN ANDA)
import os
os.environ['TELEGRAM_BOT_TOKEN'] = 'YOUR_BOT_TOKEN_HERE'  # Ganti dengan token bot Anda

# Atau gunakan input untuk keamanan
# bot_token = input("Masukkan Telegram Bot Token: ")
# os.environ['TELEGRAM_BOT_TOKEN'] = bot_token
```

#### Langkah 7: Modifikasi Bot Code (Opsional)
Jika perlu modifikasi bot.py untuk Colab:

```python
# Cell 6: Modifikasi bot.py untuk Colab (jalankan jika diperlukan)
# Baca file bot.py
with open('bot.py', 'r') as f:
    content = f.read()

# Modifikasi untuk environment Colab
modified_content = content.replace(
    "os.getenv('TELEGRAM_BOT_TOKEN')",
    "os.environ.get('TELEGRAM_BOT_TOKEN')"
)

# Simpan perubahan
with open('bot.py', 'w') as f:
    f.write(modified_content)

print("Bot code modified for Colab environment")
```

#### Langkah 8: Test Bot
Test bot sebelum menjalankan penuh:

```python
# Cell 7: Test Import dan Setup
import sys
sys.path.append('/content/RVCTelegram')

try:
    import bot
    print("✅ Bot import successful")
except Exception as e:
    print(f"❌ Import error: {e}")

# Test Telegram token
import os
token = os.environ.get('TELEGRAM_BOT_TOKEN')
if token:
    print("✅ Bot token configured")
else:
    print("❌ Bot token not found")
```

#### Langkah 9: Jalankan Bot
Jalankan bot dengan asyncio support untuk Colab:

```python
# Cell 8: Jalankan Bot
import nest_asyncio
nest_asyncio.apply()

import asyncio
import bot

# Jalankan bot
if __name__ == "__main__":
    print("🤖 Starting RVCTelegram Bot...")
    print("Bot akan berjalan terus menerus")
    print("Tekan Stop untuk menghentikan")

    try:
        bot.main()
    except KeyboardInterrupt:
        print("Bot stopped by user")
    except Exception as e:
        print(f"Error: {e}")
```

#### Tips Penting untuk Colab:

1. **GPU Support**: Colab secara otomatis menggunakan GPU jika tersedia. Pastikan runtime type diset ke GPU di menu Runtime > Change runtime type.

2. **Persistent Storage**: File di Colab akan hilang saat session berakhir. Gunakan Google Drive untuk menyimpan model dan data penting.

3. **Timeout**: Colab memiliki timeout 12 jam untuk free tier. Bot akan berhenti otomatis.

4. **Memory Limits**: Monitor penggunaan RAM. RVC membutuhkan cukup memory untuk processing.

5. **Backup Code**: Selalu backup code penting ke GitHub atau Drive.

6. **Security**: Jangan share notebook dengan token bot. Gunakan environment variables atau input prompt.

7. **Updates**: Periodically pull latest changes dari repository:
   ```python
   !cd RVCTelegram && git pull origin main
   ```

#### Troubleshooting Colab:

- **Import Error**: Pastikan semua dependencies terinstall dengan benar
- **CUDA Error**: Restart runtime dan jalankan ulang setup GPU
- **Memory Error**: Kurangi batch size atau gunakan model yang lebih kecil
- **Token Error**: Pastikan bot token valid dan environment variable tersimpan

#### Contoh Lengkap Colab Notebook:

Untuk kemudahan, Anda bisa menggunakan template Colab notebook yang sudah disiapkan. Copy-paste semua cell di atas ke notebook baru dan jalankan secara berurutan.

---

## Model setup

The bot can auto-download a default model when `rvc_model/` is empty. To use your own model, place a `.pth` file in `rvc_model/`.

## RVC parameters

Customize conversion behavior in `bot.py` after model loading.

- `rvc.f0method = "harvest"`
  - Menentukan metode ekstraksi pitch/f0 dari audio sumber.
  - `harvest` adalah metode yang stabil untuk mendeteksi nada, terutama pada suara manusia.
  - Metode lain bisa memberikan hasil berbeda, tetapi `harvest` biasanya memberikan keseimbangan terbaik antara kualitas dan kestabilan.

- `rvc.f0up_key = 0`
  - Menggeser pitch (kunci f0) setelah pitch diambil.
  - Nilai `0` berarti tidak ada perubahan pitch.
  - Nilai positif menaikkan pitch, sedangkan nilai negatif menurunkan pitch.
  - Berguna jika Anda ingin suara hasil terdengar lebih tinggi atau lebih rendah tanpa mengubah karakter model.

- `rvc.index_rate = 0.5`
  - Menentukan seberapa banyak model menggunakan embedding speaker/indeks sumber dari file input.
  - Nilai antara `0` dan `1`.
  - `0.5` berarti setengah dari informasi indeks akan digunakan, sehingga hasil menjadi campuran antara karakter speaker input dan target.
  - Naikkan untuk menjaga lebih banyak karakter suara asli, turunkan untuk hasil yang lebih kuat ke suara target.

- `rvc.filter_radius = 3`
  - Radius filter smoothing pada spektrum audio hasil.
  - Nilai lebih besar membuat suara lebih halus dan mengurangi artefak, tetapi bisa mengurangi detail dan ketajaman.
  - Nilai lebih kecil membuat hasil lebih detail tetapi berpotensi lebih kasar atau berisik.

- `rvc.resample_sr = 0`
  - Menentukan sample rate keluaran setelah proses konversi.
  - `0` berarti gunakan sample rate asli dari model / input tanpa resampling.
  - Jika Anda ingin memaksa output pada sample rate tertentu (misalnya `22050` atau `44100`), ubah nilai ini.

- `rvc.rms_mix_rate = 0.25`
  - Menentukan campuran energi audio antara input dan output.
  - Nilai `0.25` berarti 25% energi dari sinyal asli dicampur, sementara sisanya mengikuti model target.
  - Lebih tinggi membuat hasil lebih dekat ke karakter volume dan dinamika input asli.
  - Lebih rendah membuat hasil lebih mengikuti karakter model hasil.

- `rvc.protect = 0.33`
  - Faktor perlindungan untuk menjaga pitch tetap stabil dan mencegah artefak.
  - Nilai `0.33` memberikan perlindungan moderat terhadap perubahan f0 yang ekstrem.
  - Naikkan untuk hasil lebih aman dan lebih sedikit distorsi, turunkan untuk hasil lebih ekstrem atau ekspresif.

Contoh parameter ini memberikan hasil yang cukup seimbang: suara tetap alami, pitch tidak berubah, dan kualitas konversi stabil tanpa artefak berlebihan.

## Usage

Run the bot:
```bash
python bot.py
```

Send voice messages or audio files to the bot, and it will reply with converted audio.

## Requirements

- Python 3.10
- `ffmpeg`
- `rvc-python`
- A trained RVC model

## Notes

- If `pyworld` fails to build, install `python3-dev` and `build-essential`.
- Using a Python 3.10 virtual environment is recommended for compatibility with `rvc-python`.