# from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# model_name = "Helsinki-NLP/opus-mt-hi-en"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

# def translate_hindi_to_english(hindi_text):
#     inputs = tokenizer(hindi_text, return_tensors="pt", padding=True, truncation=True)
#     outputs = model.generate(**inputs, max_length=128)
#     english_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
#     return english_text


# from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# # Load Hindi-to-English translation model
# model_name = "Helsinki-NLP/opus-mt-hi-en"
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

# def translate_hindi_to_english(hindi_text):
#     """
#     Translates Hindi text to English using a pre-trained Hugging Face model.
#     """
#     inputs = tokenizer(hindi_text, return_tensors="pt", padding=True, truncation=True)
#     outputs = model.generate(**inputs, max_length=128)
#     english_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
#     return english_text


from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load Hindi → English translation model
model_name = "Helsinki-NLP/opus-mt-hi-en"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def translate_hindi_to_english(hindi_text: str) -> str:
    """Translate Hindi text to English using HuggingFace model."""
    if not hindi_text.strip():
        return ""

    inputs = tokenizer.encode(hindi_text, return_tensors="pt", truncation=True)
    outputs = model.generate(inputs, max_length=200, num_beams=4, early_stopping=True)
    english_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return english_text
