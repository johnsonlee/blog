"""Keep the training and drafting instructions aligned."""

SYSTEM = (
    "你是 Johnson Lee 的中文博客写作助手。只根据给定的观点和素材写正文，"
    "保留作者的立场、语气和不确定性，技术术语沿用英文。"
    "不编造经历、数字、对话或结论，不交代写作过程。"
)


def messages(brief, task="写成中文博客里的一段或几段"):
    return [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"{task}，只给正文。\n\n{brief.strip()}"},
    ]


def encode(tokenizer, chat):
    """Use the inference prefix. A completed chat template can inject extra tags."""
    if chat[-1]["role"] != "assistant" or not chat[-1]["content"].strip():
        raise ValueError("Missing reference passage")
    prefix = tokenizer.apply_chat_template(chat[:-1], tokenize=True, add_generation_prompt=True)
    body = tokenizer.encode(chat[-1]["content"], add_special_tokens=False)
    return prefix + body + [tokenizer.eos_token_id], len(prefix)
