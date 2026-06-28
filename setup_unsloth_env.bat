@echo off
set "UV_LINK_MODE=copy"
set "UV_CACHE_DIR=D:\uv_cache"

echo === Initializing Sandbox Environment ===
uv venv unsloth_env --python 3.13
call unsloth_env\Scripts\activate.bat

echo === Aligning Symmetric AI Core and C-API Engine ===
uv pip install torch torchvision torchaudio unsloth bitsandbytes triton-windows xformers "numpy<2.0.0" pandas pyarrow datasets transformers peft accelerate --extra-index-url https://download.pytorch.org/whl/cu126 --force-reinstall torch

echo === Clearing Artifact Caches ===
rmdir /s /q unsloth_compiled_cache 2>nul
rmdir /s /q "%TEMP%\unsloth_compiled_cache" 2>nul

echo === Environment Ready! ===
uv run python testing_unsloth.py