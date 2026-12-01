> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 选择 CLIP 设备（SelectCLIPDevice）

<div class="node-meta"><code>SelectCLIPDevice</code><span>advanced/multigpu</span><span>角色：CLIP 处理</span></div>

选择 CLIP 设备节点允许您指定 CLIP 文本编码器运行的设备（CPU 或特定 GPU）。默认情况下，设备由模型加载器分配，但您可以覆盖此设置，改为使用 CPU 或特定 GPU。如果请求的设备在您的机器上不存在，该节点会直接原样传递 CLIP 而不做更改，并记录一条消息，而不会引发错误。

## 参数

| 参数       | 类型           | 默认 / 范围     | 说明                                                                                                                   |
| -------- | ------------ | ----------- | -------------------------------------------------------------------------------------------------------------------- |
| `clip`   | CLIP · 文本编码器 | —（连线输入）     | 分配到所选设备的 CLIP 文本编码器；如果请求的设备不可用，则原样传递原始 CLIP。                                                                         |
| `device` | COMBO        | default、cpu | 放置 CLIP 文本编码器的设备。`"default"` 恢复由加载器分配的设备。`"cpu"` 将加载设备和卸载设备都固定到 CPU。`"gpu:N"` 将加载设备固定到第 N 个可用的 GPU（默认值：`"default"`）。 |

## 输出

| 输出   | 类型   | 说明    |
| ---- | ---- | ----- |
| CLIP | CLIP | 文本编码器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / CLIPLoader / DualCLIPLoader
- **下游**：CLIPTextEncode
- **接线**：夹在 CLIP 与 CLIPTextEncode 之间，用来改层数、权重或挂钩子；输出仍接 `clip`。

## 使用案例

属于「CLIP 处理」类节点，向下游提供文本编码器。从 `clip`、`device`（default、cpu） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `CLIPTextEncode`。输出类型是 CLIP，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![SelectCLIPDevice 端口与连线示意](/svg/SelectCLIPDevice.svg)

## 同类节点

[多GPU CFG 拆分](/nodes/12/MultiGPU_WorkUnits.md) · [选择模型设备](/nodes/12/SelectModelDevice.md) · [选择VAE设备](/nodes/12/SelectVAEDevice.md)
