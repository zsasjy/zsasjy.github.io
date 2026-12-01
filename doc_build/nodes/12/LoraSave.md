> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 保存LoRA（LoraSave）

<div class="node-meta"><code>LoraSave</code><span>experimental</span><span>角色：输出落盘</span><span class="star">★ 常用节点</span></div>

LoraSave 节点可从模型差异中提取并保存 LoRA（低秩适应）文件。它可以处理扩散模型差异、文本编码器差异或两者同时处理，将其转换为指定秩和类型的 LoRA 格式。生成的 LoRA 文件将保存到输出目录中供后续使用。

## 参数

| 参数                      | 类型           | 默认 / 范围            | 说明                                                       |
| ----------------------- | ------------ | ------------------ | -------------------------------------------------------- |
| `filename_prefix`       | STRING       | 文本                 | 存盘命名，支持 %date:yyyy-MM-dd% 等占位符。                          |
| `rank`                  | INT          | 1 \~ 4096          | —                                                        |
| `lora_type`             | COMBO        | standard、full_diff | —                                                        |
| `bias_diff`             | BOOLEAN · 布尔 | true / false       | —                                                        |
| `model_diff`（选填）        | MODEL · 扩散模型 | —（连线输入）            | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `text_encoder_diff`（选填） | CLIP · 文本编码器 | —（连线输入）            | 要叠加的文字内容。                                                |

## 输出

无输出端口，用于预览或落盘。

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：—（终点）
- **接线**：把 `images` 接进来即完成收尾：结果写入 `output/` 目录，并在节点上直接显示预览。需要保留元数据时，PNG 会把整份工作流写进文件，拖回 ComfyUI 即可复现。

## 使用案例

「保存LoRA」是链路末端节点，本身不再向下游输出。从 `filename_prefix`（loras/ComfyUI_extracted_lora）、`rank`（8）、`lora_type`（standard、full_diff） 开始填就能跑起来。典型上游是 `CheckpointLoaderSimple`。注意：文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 端口与连线示意

![LoraSave 端口与连线示意](/svg/LoraSave.svg)

## 实战提示

- 文件名支持 `%date:yyyy-MM-dd%`、`%KSampler.seed%` 等占位符，便于归档。

## 同类节点

[差异扩散DifferentialDiffusion](/nodes/12/DifferentialDiffusion.md) · [SAG自注意力引导](/nodes/12/SelfAttentionGuidance.md) · [Torch编译模型](/nodes/12/TorchCompileModel.md) · [Flux KV 缓存](/nodes/12/FluxKVCache.md) · [FreSca](/nodes/12/FreSca.md) · [混合Latent](/nodes/12/LatentBlend.md) · [真寻太可爱了，她应该有个更好的引导功能！！(。・ω・。)](/nodes/12/Mahiro.md) · [Perp-Neg（已弃用，使用PerpNegGuider）](/nodes/12/PerpNeg.md) · [PerpNeg引导器](/nodes/12/PerpNegGuider.md) · [EuleCFG++采样器](/nodes/12/SamplerEulerCFGpp.md)
