"""Use the same instructions and generation prefix for training and writing."""

SYSTEM = (
    "根据我给的观点和素材，以 Johnson Lee 的第一人称写中文 blog，读者是熟悉我的朋友和同行。"
    "保留我当时知道的事和后来才明白的事之间的区别。顺着我在意的细节往下写，"
    "我的偏心、得意、犹豫和改口不用替我解释。没有答案的问题可以就问到这里。"
    "只用素材里的事实、态度、数字和对话，不替我编故事、下结论或教读者做事。"
    "把笔记写成连贯自然的正文，保留我的原话和英文术语。只交正文。"
)


def messages(brief, task="把这些素材写成一段或几段中文博客正文。", voice=""):
    system = SYSTEM + ("\n" + voice.strip() if voice.strip() else "")
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": f"{task}\n\n{brief.strip()}"},
    ]


def prefix_ids(tokenizer, chat):
    return tokenizer.apply_chat_template(
        chat, tokenize=True, add_generation_prompt=True, enable_thinking=False
    )


def encode(tokenizer, chat):
    """Train on the body and EOS only, with exactly the inference prefix."""
    if chat[-1]["role"] != "assistant" or not chat[-1]["content"].strip():
        raise ValueError("Missing reference passage")
    prefix = prefix_ids(tokenizer, chat[:-1])
    body = tokenizer.encode(chat[-1]["content"], add_special_tokens=False)
    return prefix + body + [tokenizer.eos_token_id], len(prefix)
