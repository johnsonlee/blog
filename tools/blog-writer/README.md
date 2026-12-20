# 在本地用观点和素材起中文初稿

写今天的事，以本次提供的观点和事实为准。可以让写作者读几段亲笔旧文后独立起稿，也可以试用本地微调的模型。比较时把署名藏起来，看看哪一稿保留了作者当时的想法和今天的口气。两稿都不行也可以。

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

## 读过旧文再起稿

从训练文章里挑几段原文给写作者读。按这次的处境选段，比如自己也没想明白却要给孩子讲清楚，或是做了这么久的产品，头一回当上自己的用户。想看当年是怎样写出这点尴尬的，可以读一整段，别只挑一句俏皮话。

下面是一次试写选用的三段。每行指定一篇文章的一段正文，可以换成其他年份和场合。程序从准备样本时记录的 Git 版本取原文，拒绝不在训练文章清单中的来源。先确认行号与当时的版本相符。

```sh
cat > "$RUN/selection.jsonl" <<'EOF'
{"slug":"why-computers-represent-text-and-numbers-differently","start":13,"end":19}
{"slug":"living-in-seoul-1","start":52,"end":52}
{"slug":"grateful-to-you","start":19,"end":23}
EOF
python tools/blog-writer/voice.py --run "$RUN" --anchors "$RUN/selection.jsonl" --out "$RUN/voice.txt"
```

把 `voice.txt` 和本次素材一起交给独立起稿的写作者即可，无需本地训练。可以在文件末尾另附作者近期明确的取舍。不要附上待测原文、其他候选稿、评分说明或答案。下面的本地模型也能读这份文件。

## 本地训练和对照

在 Apple Silicon 上使用 Python 3.12、[MLX LM](https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md) 和 [Qwen3.6-35B-A3B 4-bit](https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit/tree/38740b847e4cb78f352aba30aa41c76e08e6eb46)。把模型文件放到 `$RUN/base/`，其中应直接包含 `config.json`、分词器、对话模板和权重。下载依赖和底模之后，训练、评估、试写都在本机运行。

```sh
python -m pip install mlx==0.32.5 mlx-lm==0.32.2 transformers==5.27.1
python tools/blog-writer/train.py --run "$RUN"
python tools/blog-writer/evaluate.py --run "$RUN"
```

混合架构只训练最后一层完整注意力和共享专家的 LoRA，保留前面的冻结层。每个训练样本使用一次，每 25 步和末步各保存一份权重，训练只计算正文和结束符的损失。训练或验证样本超过 2048 个 token 时需要重新选段。

默认根据验证集损失挑一个候选。想先用开发素材试写时，在运行 `evaluate.py` 前给 `draft.py` 加上 `--checkpoint 0000075_adapters.safetensors`，文件名按本次保存的权重填写。选好候选后再用相同参数运行 `evaluate.py`。一次测试用一个独立目录，避免覆盖上一轮的结果。测试集用来比较候选和底模对原文的预测能力，结果保存在 `selected/metrics.json`。NLL 越低，给定素材和上文时模型分给原文下一个 token 的概率平均越高。即便原文预测得很准，模型也可能写不好新文章。

## 用新素材试写

把观点和事实存为 `$RUN/brief.txt`，用相同的提示和随机种子分别起稿。只想写一个片段时，两条命令都加 `--passage`。若有新的写作偏好，两条命令都可加 `--voice "$RUN/voice.txt"`。如果提供样段，限用训练集文章。别把待测的原句或参考答案一并给模型。

```sh
mkdir "$RUN/with" "$RUN/without"
python tools/blog-writer/draft.py --run "$RUN" < "$RUN/brief.txt" > "$RUN/with/one.md"
python tools/blog-writer/draft.py --run "$RUN" --base-only < "$RUN/brief.txt" > "$RUN/without/one.md"
```

## 隐去模型名称再读

`tasks.jsonl` 每行有一个简单的字母数字 ID 和一份素材，例如 `{"id":"one","brief":"…"}`。每个候选目录下都要有对应的 `one.md`。可以比较两个或更多版本，也可以放入独立起草的稿子。只给审稿人看 `review.html`。页面不会联网，选择和批注可以导出到本机。

```sh
python tools/blog-writer/blind.py --tasks "$RUN/tasks.jsonl" --out "$RUN/round-1" "$RUN/with" "$RUN/without"
```

- 每题重新打乱顺序。`blind.json` 只含题号、素材和匿名稿件。`key.json` 记录各题字母对应的候选目录。
- 先看是否能当初稿读，能否从行文中读出作者在意什么。可以判平或都不像。指出哪几句改了意思、抹掉了性情，或照抄了写作要求。
- 选完再核对原文和 `checks.json`。它提示整段照抄和可能新增的数字。人物、动机、情绪和立场要回到素材逐一核对。
- 作者觉得更像的一稿仍然是候选。导出的选择不能直接当成亲笔原文。用过的评测题一旦用来改提示或训练，下次就要另外出题。

## 怎样判断有没有进步

第一轮把早期亲笔文章拆成素材和正文，用其他文章的段落测预测能力。微调后的预测损失降了，给一份新素材试写时，底模和微调版却都把素材原样交了回来。

第二轮从 41 篇文章取了 75 份训练样本。换了底模，重新挑了长段落。新底模和它的微调版在 8 段留出原文上的平均 NLL 分别为 2.336 和 2.241。另出了 6 道试写题，再用 3 道新题复测，每题各有 4 稿。两位 AI 评审分开读了顺序不同的稿件，两轮都更倾向于读过三段亲笔旧文后独立起草的版本。微调版有时只有标题，或把旧文里的家人写进了这次的故事。独立稿也有把团队经历写成个人贡献的地方。

另挑出其中有早期原文可对照的 6 题，隐去署名，去掉图片、代码块和链接地址，把原文跟独立稿放在一起。另两位 AI 评审都认出了全部 6 段原文。独立稿常替读者发问，作者自己顺带提了一句的事，生成稿却特意停下来告诉读者有多好笑。这里的原文写于不同年份，给写作者的是事后整理的笔记，辨出旧文的能力不能换算成今天的风格相似度。

评审来自同类模型，可能偏爱类似的写法。作者亲自读过、否决过、动笔改过的地方更值得回看。尤其要对照改之前的素材、生成的句子和作者亲手改的那几句，区分事实错误、立场偏差和口吻上的差别。作者没有改动的 AI 原句仍按 AI 成文看待。

训练数据、权重、候选稿和评语都留在仓库外。试写不影响站点发布。
