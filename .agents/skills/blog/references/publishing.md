# Hexo 双语交付

文件名、front matter 示例、分类、摘要和渲染规则以仓库 [AGENTS.md](../../../../AGENTS.md) 为准。

## 交付边界

| 本次请求 | 成品 |
|---|---|
| 选题、研究、标题、片段或讨论 | 交付所请求的内容，不自动创建文章。 |
| 仓库内的草稿 | 位于 `source/_drafts/`。未经要求不转正。 |
| 修改已发布文章 | `source/_posts/<slug>.md` 和 `<slug>.en.md` 成对，缺失版本补齐。只同步受影响的正文、链接、配图、导出和既有封面，不借机重做无关内容。 |
| 新建正式文章、草稿转正、完整发布准备 | 正式双语稿、5:2 和 3:4 两套封面，以及本篇需要的配图和导出。资产位置与要求见[视觉交付](visuals.md)。 |

## 对齐标准

- 中英文共用 `date`、`categories`、英文 `tags` 和 `i18n_key`，英文有 `lang: en`。复用已有分类，slug 用小写短横线。纯翻译以作者指定的原文为准。
- H2/H3、论证顺序、事实、数字、状态、判断力度、不确定性和加粗强调的主张对应。英文用自然的英文表达，不照搬中文语序，也不另加解释性的旁白。
- `<!-- more -->` 放在同一语义位置。首页引子完整，通常一两段。正文与 Sources 的外链 URL 集合分别一致，图片及带文字的双语 SVG 对应，英文引用 `.en.svg`。不能以两边数量相同代替实际内容对齐。
- 站内引用使用 Hexo `post_link`，第一个参数为文件名去掉 `.md`。不用日期 permalink，也不再套 Markdown 链接。外部来源用标准 Markdown 链接。改过的站内链接在生成的 HTML 中指向正确文章和语言版本。

```markdown
{% post_link target-slug '中文标题' %}
{% post_link target-slug.en 'English Title' %}
```

## 验证与发布

正式稿交付以 `npm run build` 通过为准，包含仓库指导、双语、段落风格、Hexo 生成和引号检查。可用 `npm run check:bilingual` 等单项命令定位问题，不能替代完整构建。若需辅助修正引号，有 `python3 .agents/skills/blog/scripts/fix_quotes.py <post.md>`。仅改 SKILL 文档不生成文章资产。

改动符合 [AGENTS.md 中的提交条件](../../../../AGENTS.md#pull-requests) 后直接提 PR。同一篇文章已有开放的 PR 时，更新原 PR。摘要交代文章回答的问题、依据、涉及的图示或发布机制变化及实际验证结果，不堆砌命令输出。开 PR 不包含合并或发布授权。
