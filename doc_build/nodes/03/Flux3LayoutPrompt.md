> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Flux 布局提示词（Flux3LayoutPrompt）

<div class="node-meta"><code>Flux3LayoutPrompt</code><span>model/conditioning/flux</span><span>角色：文本工具</span></div>

为 Flux 系列构造带版面约束的结构化提示词，可指定分栏、文字区块位置。

## 参数

| 参数        | 类型     | 默认 / 范围 | 说明      |
| --------- | ------ | ------- | ------- |
| `prompt`  | STRING | 多行文本    | 文本提示内容。 |
| `element` | ARRAY  | —（连线输入） | —       |

## 输出

| 输出     | 类型     | 说明 |
| ------ | ------ | -- |
| prompt | STRING | 文本 |

## 怎么接

- **上游**：PrimitiveString / 上一级文本节点
- **下游**：CLIPTextEncode.text / SaveText / 其他文本节点
- **接线**：纯文本处理：上游接 PrimitiveString 或上一级文本节点，输出接 CLIPTextEncode 的 `text`、SaveText 或文件名参数，用来批量生成/改写提示词。

## 使用案例

从 `prompt`（多行文本）、`element` 开始填就能跑起来。典型接法：`PrimitiveString` → 本节点 → `CLIPTextEncode.text`。输出类型是 STRING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Flux3LayoutPrompt 端口与连线示意](/svg/Flux3LayoutPrompt.svg)

## 同类节点

[ClipTextEncodeFlux](/nodes/03/CLIPTextEncodeFlux.md) · [Flux引导](/nodes/03/FluxGuidance.md) · [Flux禁用指导](/nodes/03/FluxDisableGuidance.md) · [图像缩放为FluxKontext](/nodes/03/FluxKontextImageScale.md) · [FluxKontext多参考潜在方法](/nodes/03/FluxKontextMultiReferenceLatentMethod.md)
