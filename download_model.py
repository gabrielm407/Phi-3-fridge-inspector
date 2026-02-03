from huggingface_hub import snapshot_download
import os

print("Starting download... this is about 2.5GB, so please be patient.")

# Download the specific ONNX folder structure
snapshot_download(
    repo_id="microsoft/Phi-3-vision-128k-instruct-onnx-cpu",
    local_dir="phi3-model",
    local_dir_use_symlinks=False
)

print("\nDownload complete!")
print("Checking for critical file...")

# Verify the file is where we expect it
expected_path = os.path.join("phi3-model", "cpu_and_mobile", "cpu-int4-rtn-block-32-acc-level-4", "genai_config.json")

if os.path.exists(expected_path):
    print(f"SUCCESS: Found {expected_path}")
else:
    print(f"WARNING: Could not find {expected_path}")
    print("Please check the 'phi3-model' folder manually.")