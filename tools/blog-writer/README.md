# 在本地用观点和素材起中文初稿

特征库用于回看已发表的文章。微调用单独选过的中文段落，输入是根据原文整理的素材，输出是对应的原文。写今天的事，以本次提供的观点和事实为准。可以用 `--voice` 补充当下的写作偏好，旧文中的人和事不会自动填到提示里。

## 查旧文

在仓库根目录运行。提取特征和运行单元测试需要 Python 3.10+、Git 和 PyYAML。建一个仓库以外的新目录存放本地文件，下面用 `$RUN` 指代。

```sh
umask 077
RUN="$(mktemp -d "$HOME/blog-writer.XXXXXX")"
python3 -m venv "$RUN/venv"
. "$RUN/venv/bin/activate"
python -m pip install PyYAML
python -m unittest discover -s tools/blog-writer
python tools/blog-writer/features.py --repo . --out "$RUN/features.jsonl"
```

每个 Git HEAD 中的 `source/_posts/*.md` 文件占一行，保留版本、路径、发表日期、语言、写作场景和来源说明。[早期索引](../../.agents/skills/blog/references/early-posts.md)里的文章另有情境说明和可回查的行号。例如想看他前几年写到孩子时在意什么，可以用 `jq` 搜情境，再回原文读。

```sh
jq -r 'select(.candidate and (.note | test("孩子|儿子"))) |
  [.date, .path, .anchor_line, .note] | @tsv' "$RUN/features.jsonl" | sort
```

正文长度按非空白字符计，包含标点。段落、第一人称、括号、引语等是按文本规则估算的，块引用中的问句另计。英文稿、译文、发布说明及 AI 成文时期的文章也进入索引。时间分界和单篇例外见 [blog SKILL](../../.agents/skills/blog/SKILL.md)。同一作者在不同场合可能写得很不一样，统计数字不能鉴定一段话是谁写的。

## 准备样本

本地准备 `$RUN/pairs/{train,valid,test}.jsonl` 三个文件，每行含 `slug`、`start`、`end` 和 `brief`。例如下面这条表示用一份素材还原某篇文章的第 12 至 14 行，行号从 1 开始，两端都算。

```json
{"slug":"example-post","start":12,"end":14,"brief":"当时发生了什么，我怎么想，哪些事到现在还没弄明白。"}
```

示例文件名需要替换为早期索引中的中文稿。按整篇文章划分训练、验证和测试集。素材保留必要的数字、对话和作者判断，尽量不照抄成稿。运行前对照当前提交复核行号和正文，避开大段引用、代码、表格和来源不确定的内容。工具会拒绝跨集合重复的文章、重叠行段和相同正文，无法识别同一经历的改写。

```sh
python tools/blog-writer/prepare.py --briefs "$RUN/pairs" --out "$RUN/data"
```

## 本地训练和对照

在 Apple Silicon 上用 Python 3.12、[MLX LM](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md) 和 [Qwen3-4B-Instruct-2507 4-bit](https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit/tree/50d427756c6b1b2fe0c0a10f67fbda1fc8e82c1b) 验证。先把上述版本的模型文件放到 `$RUN/base/`，其中应直接包含 `config.json` 和权重。下载依赖和底模之后，训练、评估、试写都在本机运行。

```sh
python -m pip install mlx==0.32.5 mlx-lm==0.32.2 transformers==5.27.1
python tools/blog-writer/train.py --run "$RUN"
python tools/blog-writer/evaluate.py --run "$RUN"
```

默认训练 80 步，每 20 步保存一次。训练只计算正文和结束符的损失。超过 1024 个 token 的训练或验证样本需要重新选段。按训练时的 LoRA scale（20）比较验证集损失，选出权重。试写时发现原强度容易擅自补充细节，起草和测试时将 scale 降到 7。

测试集用于比较最终适配器和底模，结果保存在 `selected/metrics.json`。这里的 NLL 是给定素材和前文后，对后续原文逐 token 计算的平均负对数似然，越低表示原文在这个条件下越容易被预测。它不能说明一篇新稿像不像今天的作者。

## 试写

把新素材存为 `$RUN/brief.txt`，用相同素材和随机种子分别起稿。只想写一个片段时，两条命令都加 `--passage`。若有新的写作偏好，两条命令都可加 `--voice "$RUN/voice.txt"`。

```sh
python tools/blog-writer/draft.py --run "$RUN" < "$RUN/brief.txt" > "$RUN/draft.md"
python tools/blog-writer/draft.py --run "$RUN" --base-only < "$RUN/brief.txt" > "$RUN/baseline.md"
```

两种试写都提高了素材中已有词的生成概率，便于保留原话，也可能导致照抄。先核对有无杜撰细节、遗漏事实、改变立场，再看哪一稿保住了作者的原话、犹豫和偶尔的任性。段落训练对长文结构的帮助要另看整篇初稿。训练素材、权重和生成稿留在仓库外，试写不影响站点发布。
