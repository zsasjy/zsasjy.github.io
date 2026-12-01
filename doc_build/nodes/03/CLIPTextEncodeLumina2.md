> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# CLIP文本编码（Lumina2）（CLIPTextEncodeLumina2）

<div class="node-meta"><code>CLIPTextEncodeLumina2</code><span>model/conditioning/lumina</span><span>角色：条件编码</span></div>

此节点使用 CLIP 模型将系统提示和用户提示编码为嵌入，该嵌入可用于引导扩散模型生成特定图像。它将预定义的 Lumina 2 系统提示与您的自定义文本提示相结合，并通过 CLIP 模型处理它们，为图像生成创建 conditioning 数据。

## 参数

| 参数              | 类型           | 默认 / 范围            | 说明               |
| --------------- | ------------ | ------------------ | ---------------- |
| `system_prompt` | COMBO        | superior、alignment | —                |
| `user_prompt`   | STRING       | 多行文本               | —                |
| `clip`          | CLIP · 文本编码器 | —（连线输入）            | 用于编码文本的 CLIP 模型。 |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：KSampler.positive / negative
- **接线**：把 CLIP（或视觉/音频编码器）接到本节点，输出的 CONDITIONING 接 KSampler 的 `positive` 或 `negative`；条件在采样器之前还可以继续用条件修饰节点加工。

## 使用案例

属于「条件编码」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `system_prompt`（superior、alignment）、`user_prompt`（多行文本）、`clip` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![CLIPTextEncodeLumina2 端口与连线示意](/svg/CLIPTextEncodeLumina2.svg)
