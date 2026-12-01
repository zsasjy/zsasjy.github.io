> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Trellis2ShapeStage（Trellis2ShapeStage）

<div class="node-meta"><code>Trellis2ShapeStage</code><span>model/conditioning/trellis</span><span>角色：条件修饰</span></div>

此节点用于设置 Trellis2 流水线的第一次形状生成采样阶段。它接收由 VaeDecodeStructureTrellis2 生成的稠密结构体素，提取已填充体素的稀疏坐标，创建空的稀疏潜在表示，并将采样元数据附加到 conditioning 上，以便模型在采样期间读取。对于上采样后的第二次形状阶段，请改用 Trellis2UpsampleStage，它将级联与第二阶段设置合并在一起。

## 参数

| 参数         | 类型                | 默认 / 范围 | 说明                          |
| ---------- | ----------------- | ------- | --------------------------- |
| `positive` | CONDITIONING · 条件 | —（连线输入） | 你希望出现的内容，来自 CLIPTextEncode。 |
| `negative` | CONDITIONING · 条件 | —（连线输入） | 你不希望出现的内容，CFG>1 时才生效。       |
| `voxel`    | VOXEL             | —（连线输入） | —                           |

## 输出

| 输出       | 类型           | 说明  |
| -------- | ------------ | --- |
| positive | CONDITIONING | 条件  |
| negative | CONDITIONING | 条件  |
| LATENT   | LATENT       | 潜空间 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`voxel` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Trellis2ShapeStage 端口与连线示意](/svg/Trellis2ShapeStage.svg)

## 同类节点

[Pixal3DConditioning](/nodes/03/Pixal3DConditioning.md) · [Pixal3D 多视角条件控制](/nodes/03/Pixal3DMultiViewConditioning.md) · [Trellis2Conditioning](/nodes/03/Trellis2Conditioning.md) · [Trellis2TextureStage](/nodes/03/Trellis2TextureStage.md) · [Trellis2 上采样阶段](/nodes/03/Trellis2UpsampleStage.md)
