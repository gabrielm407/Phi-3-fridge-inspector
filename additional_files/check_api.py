import onnxruntime_genai as og
import os

# Set up the model path just like before
base_path = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(base_path, "phi3-model", "cpu-int4-rtn-block-32-acc-level-4")

print(f"Loading model from: {model_path}")
model = og.Model(model_path)
params = og.GeneratorParams(model)

print("\n--- AVAILABLE COMMANDS ---")
# This prints every command available on the 'params' object
print(dir(params))