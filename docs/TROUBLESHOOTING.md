# 🔧 Troubleshooting Guide

Running local AI models involves managing specific library versions and hardware constraints. Here are common errors and their fixes.

## 1. Create a Virtual Environment

**Vital:** Use Python 3.11 or 3.12.

```bash
# Windows (CMD)
py -3.11 -m venv phi3_env

# Mac/Linux
python3.11 -m venv phi3_env
```

Activate the environment:

- **Windows:** `phi3_env\Scripts\activate`
- **Mac/Linux:** `source phi3_env/bin/activate`

## 2. Install Dependencies

We use the onnxruntime-genai library for optimized inference.

```bash
pip install onnxruntime-genai==0.4.0 pillow numpy huggingface-hub
```

**Note:** We pin version 0.4.0 for maximum compatibility with the provided script.

## 3. Download the Model

We use a Python script to ensure the model downloads correctly without CLI path issues.

```bash
python download_model.py
```

This will download approx 2.5GB of data into the phi3-model folder.  (.gitignore will prevent these from being uploaded to the repository)

## 💻 Usage

**Add your Image:** Place a photo of your ingredients in the root folder and name it `fridge_contents.jpg`.

**Run the Inspector:**

```bash
python script.py
```

Watch it Think: The AI will "look" at your image and stream recipe ideas in real-time in your terminal.

## 📂 Project Structure

```
Phi-3-CookBook/
├── phi3-model/             # The downloaded AI brain (do not commit to git)
│   └── cpu_and_mobile/
│       └── cpu-int4.../    # Actual .onnx and .json files
├── script.py               # Main logic for image analysis
├── download_model.py       # Helper to fetch model files
├── fridge_contents.jpg     # Your test image
└── README.md
```

## 🤝 Contributing

Feel free to fork this project and add a Web UI (Streamlit) or connect it to a webcam feed!

---

## Common Errors and Fixes

### 1. "ModuleNotFoundError: No module named 'onnxruntime_genai'"

**Cause:** The library is not installed in your current environment.

**Fix:**
1. Ensure your virtual environment is active (look for `(phi3_env)` in your terminal prompt).
2. Run: `pip install onnxruntime-genai==0.4.0`

### 2. "AttributeError: 'GeneratorParams' object has no attribute 'set_inputs'"

**Cause:** Version Mismatch. You are likely using a newer version of the library (0.5.0+) with code designed for 0.4.0, or your Python version is too new (3.13), causing a fallback installation.

**Fix:**
- **Downgrade Library:** `pip install onnxruntime-genai==0.4.0`
- **Check Python:** Ensure you are using Python 3.11 or 3.12. Python 3.13 is **not** fully supported yet.

### 3. "RuntimeError: input sequence_length is >= max_length"

**Cause:** The image you uploaded is high-resolution and translates into thousands of "tokens," filling up the AI's context window before it can even speak.

**Fix:**
Increase the `max_length` in `script.py`:

```python
# Change this line
params.set_search_options(max_length=1024)

# To this (allows for larger images + text response)
params.set_search_options(max_length=4096)
```

### 4. "RuntimeError: Error opening ... genai_config.json"

**Cause:** The script cannot find the model files. This usually happens if the download failed or the folder path in script.py doesn't match your actual folder structure.

**Fix:**
1. Open the phi3-model folder and dig down until you see the .onnx files.
2. Copy that path.
3. Update the model_path variable in script.py to match that exact location.

### 5. Output is just numbers (e.g., "29896 1800 231...")

**Cause:** The "Decoder" is missing. The AI is printing raw Token IDs instead of words.

**Fix:**
Ensure your script includes the tokenizer stream:

```python
# Initialize stream
tokenizer_stream = processor.create_stream()

# Inside the loop
print(tokenizer_stream.decode(new_token_id), end='', flush=True)
```

### 6. Python "Command Not Found" (Windows)

**Cause:** Git Bash sometimes doesn't see the python or py command if it wasn't added to PATH during installation.

**Fix:**
Use Command Prompt (cmd) or PowerShell to set up the environment.
