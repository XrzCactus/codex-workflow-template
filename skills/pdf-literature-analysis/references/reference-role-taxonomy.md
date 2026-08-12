# Reference Role Taxonomy

Classify a cited reference by how the current paper uses it, not by title alone.

## Modes

- `standard`: classify method foundations, validation/data sources, comparison methods, frequently cited items, and references directly relevant to the review question.
- `exhaustive`: attempt to classify every reference. Use for foundational papers or when explicitly requested.

Record the selected mode in the card. In either mode, mark uncertain rows `待判定`.

## Allowed Primary Roles

- `研究背景`
- `现状/综述`
- `直接方法基础`
- `方法扩展/修正`
- `对比方法/替代方法`
- `观点或结论支撑`
- `数据支撑`
- `实验/benchmark来源`
- `模型/软件/工具来源`
- `标准/运行规范`
- `待判定`

## Classification Rules

- Use one primary role and record secondary roles in notes.
- Cite the location or context in which the reference is used when possible.
- Do not imply that a cited result was independently verified by the current paper.
- Mark frequently cited, direct-method, data, and benchmark sources as high-priority follow-up reading.
- Add Zotero or local-library mapping only when discoverable.
- Do not recursively analyze every cited paper during this task.
