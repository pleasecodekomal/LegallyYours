from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch
from typing import Optional
MODEL_NAME = "google/flan-t5-base"  # You can switch to flan-t5-large if needed

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)

# Optional: fallback intent-based templates
fallback_templates = {
    "sexual_offences": "Sexual offences are serious. You should file an FIR under IPC sections 354 or 376 at your nearest police station. You may also contact a women's rights NGO or legal aid service for support.",
    "consumer_rights": "You can file a complaint in a consumer court under the Consumer Protection Act. Save receipts and communications. Visit https://consumerhelpline.gov.in for help.",
    "cybercrime": "For cybercrime issues, report at https://cybercrime.gov.in or visit your local cyber cell. Preserve all digital evidence.",
    "public_nuisance": "You can lodge a complaint with the municipal authority or police station. This falls under IPC Section 268 for public nuisance.",
    "marital_rape": "Marital rape is a highly sensitive and evolving legal topic in India. You may seek legal support and approach family courts or file a domestic violence complaint under the Protection of Women from Domestic Violence Act."
}

def generate_legal_response(intent: str, user_query: str, similar_query: Optional[str] = None, max_tokens: int = 200) -> str:
    # Add similar query context if provided
    similar_context = f"Similar Past Query: {similar_query}\n" if similar_query else ""

    example_prompt = (
        "You are a certified Indian legal advisor helping citizens with their legal questions.\n\n"
        "Example:\n"
        "Intent: property\n"
        "User: My neighbor is illegally building a wall on my land. What legal steps can I take?\n"
        "Response: You can file a complaint under the Indian Easements Act or approach a civil court for injunction relief. If the construction causes damage, you may also file for compensation. Contact your local municipal authority to halt unauthorized work.\n\n"
        "Now help the following user:\n"
        f"Intent: {intent}\n"
        f"{similar_context}"
        f"User: {user_query}\n"
        f"Response:"
    )

    inputs = tokenizer(example_prompt, return_tensors="pt").to(device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=max_tokens,
        do_sample=True,
        temperature=0.7,
        top_k=50,
        top_p=0.9
    )
    response = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # Fallback handling
    if response.strip().lower() in [
        "", user_query.strip().lower(), "i don't know", "1.", "response:"
    ] or len(response.strip().split()) <= 5:
        response = fallback_templates.get(
            intent,
            "I'm sorry, I couldn't generate a reliable response. Please consult a certified legal expert."
        )

    return response.strip()
