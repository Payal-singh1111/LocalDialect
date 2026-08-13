# from transformers import MarianMTModel, MarianTokenizer
# import gradio as gr

# # Load Pretrained Model (Hindi → English)
# model_name = "Helsinki-NLP/opus-mt-hi-en"
# tokenizer = MarianTokenizer.from_pretrained(model_name)
# model = MarianMTModel.from_pretrained(model_name)

# # Simple Bhojpuri → Hindi word replacements
# # bhojpuri_to_hindi = {
# #     "बानी": "हूँ",       # "हम ... बानी" → "मैं ... हूँ"
# #     "जा रहल": "जा रहा",  # "जा रहल" → "जा रहा"
# #     "खाइब": "खाऊँगा",
# #     "रहल": "रहा",
# #     "करत": "कर रहा",
# #     "बाड़": "है",
# #     "हई": "हूँ",
# #     "चली": "चलो",
# #     "हम": "मैं"
# # }

# # --- Bhojpuri -> Hindi mappings (expand as needed) ---
# bhojpuri_to_hindi = {
#     "जा रहल बानी": "जा रहा हूँ",
#     "जा रहल": "जा रहा",
#     "हमनी": "हम",
#     "हमार": "मेरा",
#     "हमके": "मुझे",
#     "हम": "मैं",            # <-- important: maps Bhojpuri 'हम' -> Hindi 'मैं'
#     "बानी": "हूँ",
#     "रहल": "रहा",
#     "खाइब": "खाऊँगा",
#     "बाड़ू": "हो",
#     "बा": "है",
#     "हई": "हूँ",
#     "तू": "तुम",
#     "तोरा": "तुम्हें",
#     "एतना": "इतना",
#     "चल": "चलो",
# }

# def normalize_bhojpuri(text):
#     """Convert Bhojpuri words into Hindi equivalents"""
#     for bhoj, hindi in bhojpuri_to_hindi.items():
#         text = text.replace(bhoj, hindi)
#     return text

# def translate_text(text):
#     """Translate Bhojpuri/Hindi text into English"""
#     # Normalize Bhojpuri to Hindi first
#     normalized_text = normalize_bhojpuri(text)
    
#     # Translate Hindi → English
#     inputs = tokenizer(normalized_text, return_tensors="pt", padding=True, truncation=True)
#     translated = model.generate(**inputs)
#     return tokenizer.decode(translated[0], skip_special_tokens=True)

# # Simple Web UI with Gradio
# demo = gr.Interface(
#     fn=translate_text, 
#     inputs="text", 
#     outputs="text", 
#     title="Dialect Translator", 
#     description="Translate Bhojpuri/Hindi text into English"
# )
# demo.launch()



from datasets import load_dataset

# Login using e.g. `huggingface-cli login` to access this dataset
ds = load_dataset("nilayshenai/English-Bhojpuri_Translation_Dataset")

print(ds)
print(ds["train"][0])

