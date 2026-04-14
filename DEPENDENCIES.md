# Dependencies and Versions

This file lists the installed Python dependencies and their versions for the `RVCTelegram` project, as recorded from the active `venv310` environment.

## Installed Packages

- Annotated-doc: 0.0.4
- Annotated-types: 0.7.0
- ANTLR4 Python runtime: 4.8
- AnyIO: 4.13.0
- Audioread: 3.1.0
- av: 17.0.0
- Bitarray: 3.8.1
- Certifi: 2026.2.25
- CFFI: 2.0.0
- Charset-normalizer: 3.4.7
- Click: 8.3.2
- Colorama: 0.4.6
- decorator: 5.2.1
- exceptiongroup: 1.3.1
- Fairseq: 0.12.2
- Faiss-cpu: 1.7.3
- FastAPI: 0.135.3
- ffmpeg-python: 0.2.0
- Filelock: 3.25.2
- fsspec: 2026.2.0
- Future: 1.0.0
- h11: 0.16.0
- httpcore: 1.0.9
- httpx: 0.28.1
- Hydra-core: 1.0.7
- idna: 3.11
- joblib: 1.5.3
- lazy-loader: 0.5
- Librosa: 0.11.0
- llvmlite: 0.47.0
- Loguru: 0.7.3
- lxml: 6.0.4
- mpmath: 1.3.0
- msgpack: 1.1.2
- NetworkX: 3.4.2
- Numba: 0.65.0
- NumPy: 1.23.5
- OmegaConf: 2.0.6
- Packaging: 26.0
- Platformdirs: 4.9.6
- Pooch: 1.9.0
- Portalocker: 3.2.0
- Praat-parselmouth: 0.4.7
- Pycparser: 3.0
- Pydantic: 2.13.0
- Pydantic-core: 2.46.0
- Python-multipart: 0.0.26
- python-telegram-bot: 22.7
- Pyworld: 0.3.5
- regex: 2026.4.4
- requests: 2.33.1
- resampy: 0.4.3
- rvc-python: 0.1.5
- sacrebleu: 2.6.0
- scikit-learn: 1.7.2
- Scipy: 1.15.3
- Soundfile: 0.13.1
- Soxr: 1.0.0
- Starlette: 1.0.0
- Sympy: 1.14.0
- tabulate: 0.10.0
- threadpoolctl: 3.6.0
- torch: 2.1.1+cu118
- torchaudio: 2.1.1+cu118
- torchcrepe: 0.0.24
- tqdm: 4.67.3
- triton: 2.1.0
- typing-inspection: 0.4.2
- typing-extensions: 4.15.0
- urllib3: 2.6.3
- uvicorn: 0.44.0

## Direct Project Requirements

The project also declares the following direct dependencies in `requirements.txt`:

- python-telegram-bot
- ffmpeg-python
- rvc-python

## Notes

- The environment is based on Python 3.10.
- `rvc-python` depends on additional packages such as `pyworld`, `fairseq`, `omegaconf`, `faiss-cpu`, and `torchcrepe`.
- `torch` and `torchaudio` are installed with CUDA 11.8 support (`+cu118`).
