> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# ClipTextEncodeFlux（CLIPTextEncodeFlux）

<div class="node-meta"><code>CLIPTextEncodeFlux</code><span>model/conditioning/flux</span><span>角色：条件编码</span><span class="star">★ 常用节点</span></div>

`CLIPTextEncodeFlux` 是一个专为 Flux 架构设计的文本编码节点。它通过不同的编码器——CLIP-L 和 T5XXL——处理两个独立的文本输入，并将它们与 guidance 缩放系数结合，生成统一的 conditioning 输出，用于图像生成。

## 参数

| 参数         | 类型           | 默认 / 范围             | 说明                                                        |
| ---------- | ------------ | ------------------- | --------------------------------------------------------- |
| `clip`     | CLIP · 文本编码器 | —（连线输入）             | 支持 Flux 架构的 CLIP 模型，包含 CLIP-L 和 T5XXL 两个编码器。              |
| `clip_l`   | STRING       | 多行文本                | 由 CLIP-L 编码器处理的文本输入。适用于简洁的关键词描述，例如风格或主题。支持多行输入和动态提示词。     |
| `t5xxl`    | STRING       | 多行文本                | 由 T5XXL 编码器处理的文本输入。适用于详细的自然语言描述，可表达复杂的场景和细节。支持多行输入和动态提示词。 |
| `guidance` | FLOAT        | 0.0 \~ 100.0，步长 0.1 | Flux 专用，dev 模型 2.5-4.0，越高越贴提示词。                           |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`clip_l`（多行文本）、`t5xxl`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPTextEncodeFlux 端口与连线示意](/svg/CLIPTextEncodeFlux.svg)

## 同类节点

[Flux引导](/nodes/03/FluxGuidance.md) · [Flux 布局提示词](/nodes/03/Flux3LayoutPrompt.md) · [Flux禁用指导](/nodes/03/FluxDisableGuidance.md) · [图像缩放为FluxKontext](/nodes/03/FluxKontextImageScale.md) · [FluxKontext多参考潜在方法](/nodes/03/FluxKontextMultiReferenceLatentMethod.md)
