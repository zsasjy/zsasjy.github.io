> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# QwenImage21Cache（QwenImage21Cache）

<div class="node-meta"><code>QwenImage21Cache</code><span>model/conditioning/qwen image</span><span>角色：模型补丁</span></div>

QwenImage21Cache 节点用于配置 Qwen-Image 2.1 模型的 KV 前缀缓存：缓存键和值的存储位置以及存储精度。文本和参考 token 只计算一次，并在各个采样步骤中复用，编辑工作流的大部分速度提升正来源于此；此节点让你可以用内存换取速度，或完全禁用缓存。此节点标记为实验性。

## 参数

| 参数       | 类型           | 默认 / 范围           | 说明                                                                                                                                                |
| -------- | ------------ | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `model`  | MODEL · 扩散模型 | —（连线输入）           | 已应用缓存设备和精度的模型，可供采样。                                                                                                                               |
| `device` | COMBO        | auto、gpu、cpu、off  | 缓存键和值的存储位置。`"auto"`（默认）会优先使用空闲 VRAM，然后使用 RAM；`"gpu"` 将缓存存储在 VRAM 中；`"cpu"` 将其存储在 RAM 中，并在计算期间后台预取，速度损失很小；`"off"` 会在每一步重新计算前缀，速度较慢，但这是完全排除缓存的唯一方法。 |
| `dtype`  | COMBO        | default、int8、int4 | 缓存的存储精度。`"default"` 无损；`"int8"` 将缓存大小减半，精度约为 bf16；`"int4"` 将其大小降至四分之一，但每一步的误差大约翻倍。                                                                |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`device`（auto）、`dtype`（default） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![QwenImage21Cache 端口与连线示意](/svg/QwenImage21Cache.svg)

## 同类节点

[TextEncodeQwenImage21](/nodes/03/TextEncodeQwenImage21.md) · [文本编码（QwenImageEdit）](/nodes/03/TextEncodeQwenImageEdit.md) · [文本编码（QwenImageEditPlus）](/nodes/03/TextEncodeQwenImageEditPlus.md)
