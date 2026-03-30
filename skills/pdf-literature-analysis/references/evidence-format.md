# Evidence Format

Every important viewpoint, method, result, or conclusion must be backed by source text.

Use this structure:

```md
### 关键观点 / 关键方法 / 关键结论
- 归纳：用自己的话准确总结，不夸大，不外推
- 原文摘录：保留短原文，只摘支持该归纳所需的最小片段
- 页码：标注页码；若页码体系有歧义，说明采用 PDF 页还是文内印刷页
- 说明：解释这段原文如何支撑上面的归纳
- 证据状态：`直接摘录支持` / `结合上下文归纳` / `需人工复核`
```

Rules:
- Do not write a conclusion without a matching excerpt.
- Do not attach a quote that supports a different claim.
- Prefer short excerpts over long copied paragraphs.
- If wording matters, quote exactly and keep the quoted span short.
- If extraction quality is poor, keep the claim narrow and mark `需人工复核`.

Bad pattern:
- broad conclusion with no quote
- quote from one section supporting a different section's claim
- adding causal interpretation the paper did not make

Good pattern:
- narrow claim
- short matching quote
- clear page marker
- one-sentence explanation of why the quote is sufficient
