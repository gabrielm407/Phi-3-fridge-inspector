import os

print("🕵️ Scanning 'phi3-model' folder for genai_config.json...")
found = False

# Walk through every folder inside phi3-model
for root, dirs, files in os.walk("phi3-model"):
    for file in files:
        if file == "genai_config.json":
            # We found it! Print the exact path so we can copy-paste it
            full_path = os.path.join(root, file)
            print(f"\n✅ FOUND IT!")
            print(f"The correct folder path is:\n{root}")
            found = True

if not found:
    print("\n❌ Could not find the config file.")
    print("Here are the folders inside 'phi3-model':")
    try:
        print(os.listdir("phi3-model"))
    except:
        print("phi3-model folder does not exist.")