> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP文本编码（SD3）（CLIPTextEncodeSD3）

<div class="node-meta"><code>CLIPTextEncodeSD3</code><span>model/conditioning/stable diffusion</span><span>角色：条件编码</span><span class="star">★ 常用节点</span></div>

CLIPTextEncodeSD3 通过使用不同的 CLIP 模型对多个文本提示进行编码，为 Stable Diffusion 3 模型处理文本输入。它处理三个独立的文本输入（`clip_g`、`clip_l` 和 `t5xxl`），并提供管理空文本填充的选项。该节点确保不同文本输入之间的 token 对齐正确，并返回适用于 SD3 生成流程的条件数据。

## 参数

| 参数              | 类型           | 默认 / 范围           | 说明                           |
| --------------- | ------------ | ----------------- | ---------------------------- |
| `clip`          | CLIP · 文本编码器 | —（连线输入）           | 用于文本编码的 CLIP 模型              |
| `clip_l`        | STRING       | 多行文本              | 本地 CLIP 模型的文本输入。支持多行文本和动态提示。 |
| `clip_g`        | STRING       | 多行文本              | 全局 CLIP 模型的文本输入。支持多行文本和动态提示。 |
| `t5xxl`         | STRING       | 多行文本              | T5-XXL 模型的文本输入。支持多行文本和动态提示。  |
| `empty_padding` | COMBO        | none、empty_prompt | —                            |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `clip`、`clip_l`（多行文本）、`clip_g`（多行文本） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPTextEncodeSD3 端口与连线示意](/svg/CLIPTextEncodeSD3.svg)

## 同类节点

[CLIP文本编码（SDXL）](/nodes/03/CLIPTextEncodeSDXL.md) · [CLIP文本编码（SDXLRefiner）](/nodes/03/CLIPTextEncodeSDXLRefiner.md)
