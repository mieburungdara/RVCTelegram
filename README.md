# RVCTelegram

A Telegram bot that converts voice using RVC (Retrieval-based Voice Conversion).

## Installation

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