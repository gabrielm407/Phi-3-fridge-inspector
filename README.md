# 👁️ Phi-3 Vision: Local "Fridge Inspector"

> **"Small Model, Big Vision."**
> A local AI project running Microsoft's Phi-3 Vision model on standard CPU hardware without an internet connection or expensive GPU.

![Phi-3 Vision Badge](https://img.shields.io/badge/Model-Phi--3_Vision-blue)
![ONNX Runtime Badge](https://img.shields.io/badge/Runtime-ONNX_GenAI-green)
![Python Badge](https://img.shields.io/badge/Python-3.11_%7C_3.12-yellow)
![Offline Badge](https://img.shields.io/badge/Connectivity-100%25_Offline-red)

## 📋 What This Project Does
The **Fridge Inspector** is a computer vision application that "looks" at a photo of food ingredients (like the inside of your refrigerator) and intelligently suggests recipes based on what it sees.

Unlike cloud services that run on massive servers, this project runs **entirely on your laptop**, demonstrating that high-quality vision AI can be private, low-cost, and offline.

---

## 🛑 The Problem
Modern Vision AI solutions often create friction for everyday users:
- **High Cost:** Cloud vision APIs charge per image or per token, which can add up.
- **Privacy Risks:** Uploading photos of your home or personal items exposes sensitive data to third parties.
- **Connectivity Reliance:** If your internet is down or spotty, the service becomes unusable.
- **Latency:** Uploading large images and waiting for server responses can be slow.

## 💡 The Solution: Edge AI
This project addresses those problems by running a compact vision model locally:
- **100% Offline:** After the initial model download, everything runs without internet.
- **Zero Ongoing Cost:** No API keys, subscriptions, or per-image charges.
- **Total Privacy:** Images are processed in-memory on your device and never leave it.
- **Hardware Efficient:** Uses **INT4 Quantization** and **ONNX Runtime** to reduce model size (~2.5GB) and run on standard consumer CPUs.

---

## ✨ Key Features
- **Offline Vision-to-Recipe:** Take a photo of ingredients; get recipe suggestions without internet.
- **Fast, Local Inference:** Quantized model with `onnxruntime-genai` for efficient CPU performance.
- **Privacy-First:** All image processing stays on-device.
- **Simple UX:** Replace one image file and re-run to analyze your own fridge.
- **Portable:** Works on Windows, macOS, and Linux (Python 3.11 or 3.12).

---

## ⚙️ How It Works
1. **Input:** Provide a standard image file (e.g., fridge_contents.jpg).
2. **Processing:** `onnxruntime-genai` loads the quantized Phi-3 model into memory.
3. **Vision Analysis:** The model tokenizes the image and identifies objects (eggs, milk, peppers, etc.).
4. **Reasoning:** Visual detections are combined with a text prompt ("What can I cook with this?") to generate structured recipe text.
5. **Output:** The recipe streams to your terminal in real-time.

---

## 🛠️ Prerequisites
- **OS:** Windows, macOS, or Linux
- **Python:** **3.11 or 3.12 REQUIRED** (some ONNX libraries are incompatible with 3.13+)
- **RAM:** At least 8GB (approx. 4GB free recommended for the model)

---

## 🚀 Deployment Steps

### 1. Clone the Repo
```bash
git clone https://github.com/gabrielm407/Phi-3-fridge-inspector.git
cd Phi-3-fridge-inspector
```

### 2. Create a Virtual Environment (Recommended)
```bash
# Windows (PowerShell)
py -3.11 -m venv phi3_env
phi3_env\\Scripts\\Activate.ps1

# Mac/Linux
python3.11 -m venv phi3_env
source phi3_env/bin/activate
```

### 3. Install & Run
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download the Model (~2.5GB)
# This may take a few minutes depending on your internet speed.
python download_model.py

# 3. Run the Inspector
python script.py
```

### 4. Customizing
To analyze your own food, take a photo, name it `fridge_contents.jpg`, replace the existing file in the project folder, and run `python script.py` again.

---

## 📂 Project Structure
- `script.py`: The main script that runs the vision analysis.
- `download_model.py`: Automates model download and avoids path issues.
- `requirements.txt`: Locked dependency versions for stability.
- `TROUBLESHOOTING.md`: Solutions for common errors and version mismatches.
- `phi3-model/`: (Created after running the download script) Stores the quantized Phi-3 model files.

---

If you run into issues, see `docs/TROUBLESHOOTING.md` for common fixes (Python version mismatches, ONNX runtime errors, etc.).