import requests


class OllamaClient:

    def generate(self, prompt: str):

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "mistral",
                "prompt": prompt,
                "stream": False
            }
        )

        return response.json()["response"]


ollama_client = OllamaClient()

# from transformers import AutoTokenizer, AutoModelForCausalLM
# import torch


# class HFClient:

#     def __init__(self):
#         self.tokenizer = AutoTokenizer.from_pretrained("google/gemma-2-2b-it")
#         self.model = AutoModelForCausalLM.from_pretrained(
#             "google/gemma-2-2b-it",
#             torch_dtype=torch.float32,  # Better for CPU
#             device_map="cpu"  # Force CPU
#         )

#     def generate(self, prompt: str):

#         inputs = self.tokenizer(prompt, return_tensors="pt").to(self.model.device)

#         outputs = self.model.generate(
#             **inputs,
#             max_new_tokens=256,
#             temperature=0.3,
#             do_sample=True,
#             top_p=0.9
#         )

#         return self.tokenizer.decode(outputs[0], skip_special_tokens=True)




# from transformers import pipeline
# import torch
 

# class HFClient:

#     def __init__(self):
#         self.pipe = pipeline(
#             "text2text-generation",
#             model="google/flan-t5-large",
#             max_length=512
#         )

#     def evaluate_text(self, prompt: str):
#         result = self.pipe(prompt)[0]["generated_text"]
#         return result

#     def correct_text(self, text: str, custom_prompt: str = None):
#         if custom_prompt:
#             prompt = custom_prompt
#         else:
#             prompt = f"""

# You are a German language teacher.

# Task:
# Rewrite the sentence into correct German at B1 level.

# Rules:
# - Fix grammar completely
# - Fix word order
# - Add missing articles (der, die, das, den, etc.)
# - Add missing prepositions (in, auf, mit, etc.)
# - Make the sentence natural and complete
# - Do NOT explain anything
# - Only return the corrected sentence
# - Do not remove the important words like greetings. 
# - Do not include the word "Corrected output:"
# Examples:

# Input: ich gehen park
# Corrected output: Ich gehe in den Park.

# Input: ich will machen kurs
# Corrected output: Ich möchte einen Kurs machen.

# Now correct:

# Input:
# {text}

# Corrected:

#         """

#         result = self.pipe(prompt)[0]["generated_text"]

#         return result


hf_client = HFClient()