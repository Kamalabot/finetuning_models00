# ==========================================
# SOVEREIGN UNSLOTH DEPLOYMENT SCRIPT
# ==========================================

# 1. Route uv cache to the local drive to enforce instant, zero-bandwidth hardlinking
$env:UV_CACHE_DIR="D:\uv_cache"

# 2. Spin up the isolated 3.13 virtual sandbox
uv venv D:\sw_to_install\unsloth_env --python 3.13
.D:\sw_to_install\unsloth_env\Scripts\activate

uv pip install torch torchvision torchaudio unsloth bitsandbytes triton-windows xformers "numpy<2.0.0" pandas pyarrow datasets transformers peft accelerate --extra-index-url https://download.pytorch.org/whl/cu126 --force-reinstall torch