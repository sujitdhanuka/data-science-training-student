"""A small open model that runs on an ordinary laptop, with no API key.

The first call downloads Qwen2.5-0.5B-Instruct (about 1 GB, Apache 2.0 licence).
Set the environment variable LAB_MODEL to use another chat model from Hugging Face.
"""
import os
from functools import lru_cache

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers.utils import logging

logging.set_verbosity_error()
MODEL = os.environ.get("LAB_MODEL", "Qwen/Qwen2.5-0.5B-Instruct")


@lru_cache(maxsize=1)
def load():
    tokenizer = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.float32).eval()
    return tokenizer, model


def chat(prompt, system="You are a helpful assistant.", examples=(), max_new_tokens=60, temperature=0.0, seed=0):
    """Return the model's reply.

    prompt    a string, or a list of {"role": ..., "content": ...} messages
    examples  pairs of (user text, assistant text) shown before the prompt
    """
    if isinstance(prompt, str):
        messages = [{"role": "system", "content": system}]
        for question, answer in examples:
            messages += [{"role": "user", "content": question}, {"role": "assistant", "content": answer}]
        messages.append({"role": "user", "content": prompt})
    else:
        messages = prompt
    tokenizer, model = load()
    inputs = tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    torch.manual_seed(seed)
    options = {"do_sample": True, "temperature": temperature} if temperature > 0 else {
        "do_sample": False, "temperature": None, "top_p": None, "top_k": None}
    with torch.no_grad():
        output = model.generate(**inputs, max_new_tokens=max_new_tokens, **options)
    return tokenizer.decode(output[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True).strip()
