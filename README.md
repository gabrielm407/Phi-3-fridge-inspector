# 👁️ Phi-3 Vision: Local "Fridge Inspector"

> **"Small Model, Big Vision."**
> A local AI project running Microsoft's Phi-3 Vision model on standard CPU hardware without an internet connection or expensive GPU.

![Phi-3 Vision Badge](https://img.shields.io/badge/Model-Phi--3_Vision-blue)
![ONNX Runtime Badge](https://img.shields.io/badge/Runtime-ONNX_GenAI-green)
![Python Badge](https://img.shields.io/badge/Python-3.11_%7C_3.12-yellow)

## 📋 Overview
Most people think you need a massive cloud GPU to run smart Vision AI. This project proves otherwise.

This application uses **Phi-3 Vision**, a "Small Language Model" (SLM) from Microsoft, optimized with **ONNX Runtime** to run efficiently on the Edge (your laptop). It takes a photo of ingredients (e.g., inside a fridge) and suggests recipes—all processed locally for zero latency and 100% privacy.

### Why this is cool:
* **No API Costs:** Runs completely offline. No OpenAI or Azure bills.
* **Edge Privacy:** Your photos never leave your device.
* **Efficient:** Uses a **Quantized INT4** model (approx. 2.5GB) that runs on standard consumer CPUs.

## 🛠️ Prerequisites
* **OS:** Windows, macOS, or Linux
* **Python:** **Version 3.11 or 3.12 is REQUIRED.** (Python 3.13 is currently too new for some ONNX libraries).
* **RAM:** At least 8GB (4GB free for the model).

## 🚀 Installation Setup

### 1. Clone the Repo
```bash
git clone [https://github.com/yourusername/Phi-3-CookBook.git](https://github.com/yourusername/Phi-3-CookBook.git)
cd Phi-3-CookBook
```

## 🚀 Deployment Steps

To get started quickly, run these commands in order:

```bash
pip install -r requirements.txt
python download_model.py
python script.py
```

These steps will:
1. Install all required dependencies
2. Download the Phi-3 Vision model (~2.5GB)
3. Run the fridge inspector on your image