# Reference Role Taxonomy

Classify every cited reference by its role inside the paper being analyzed.

Use one primary role per reference. Add a short note if the role is mixed.

## Allowed Roles

- `研究背景`
  - Used to explain the broad problem domain or motivation.
- `现状/综述`
  - Used to summarize prior work, surveys, or the state of the field.
- `直接方法基础`
  - A core method, theory, formula, algorithm, or model that the paper directly builds on.
- `对比方法/替代方法`
  - A competing or alternative method used for comparison or positioning.
- `观点支撑`
  - Cited mainly to support a conceptual statement or interpretation.
- `数据支撑`
  - Cited as a data source, measurement source, or reported empirical fact.
- `实验/benchmark来源`
  - Provides a benchmark case, geometry, dataset, measurement chain, or validation target.
- `模型/软件/工具来源`
  - Introduces a code, solver, software package, workflow, or standard tool used in the paper.
- `待判定`
  - Use only when extraction quality is too poor to classify reliably.

## Classification Rules

- Judge the role from how the paper uses the citation, not just from the cited paper's title.
- Prefer the most direct role in the local context.
- If one cited paper plays two roles, choose the main role and mention the secondary role in the note.
- Do not recurse into deep reading of every cited reference.
- If the local library already contains the cited paper, add its local mapping path when discoverable.
