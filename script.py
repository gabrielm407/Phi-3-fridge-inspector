import onnxruntime_genai as og
from PIL import Image
import os

# This gets the folder where your script.py is located
base_path = os.path.dirname(os.path.abspath(__file__))

# Manually verify this matches your folder name exactly
model_path = os.path.join(base_path, "phi3-model", "cpu-int4-rtn-block-32-acc-level-4")

model = og.Model(model_path)
processor = model.create_multimodal_processor()

# 2. Prepare the prompt
# The <|image_1|> tag tells the model where to "look" in the prompt
prompt = "<|user|>\n<|image_1|>\nI have these ingredients in my fridge. What 3 quick recipes can I make? Give me the steps for each.<|end|>\n<|assistant|>\n"

# 3. Load the image (e.g., your fridge photo)
image = og.Images.open('fridge_contents.jpg')

# 4. Process inputs and generate
inputs = processor(prompt, images=image)
params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=4096)

generator = og.Generator(model, params)

# Create the generator
generator = og.Generator(model, params)

# --- NEW: Create a decoder to translate numbers back to text ---
tokenizer_stream = processor.create_stream()

print("--- AI Recipe Suggestions ---")

while not generator.is_done():
    generator.compute_logits()
    generator.generate_next_token()

    # Get the new number (token ID)
    new_token_id = generator.get_next_tokens()[0]

    # Translate that number into a word and print it
    print(tokenizer_stream.decode(new_token_id), end='', flush=True)

del generator