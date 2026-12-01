> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Trellis2TextureStage（Trellis2TextureStage）

<div class="node-meta"><code>Trellis2TextureStage</code><span>model/conditioning/trellis</span><span>角色：条件修饰</span></div>

此节点为 Trellis2 生成设置纹理阶段采样流程。它从传入的形状 latent 中读取坐标布局和逐体素形状 latent，在相同坐标布局上构建一个具有 32 个通道的空稀疏 latent，并将所需的纹理阶段元数据附加到条件上。

## 参数

| 参数             | 类型                | 默认 / 范围 | 说明                                                                                                                                                           |
| -------------- | ----------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `positive`     | CONDITIONING · 条件 | —（连线输入） | 附加了纹理阶段元数据的正向条件（生成模式、坐标、坐标计数、形状 latent、模型坐标系，以及适用时的投影特征）。                                                                                                    |
| `negative`     | CONDITIONING · 条件 | —（连线输入） | 附加了相同纹理阶段元数据的负向条件。                                                                                                                                           |
| `shape_latent` | LATENT · 潜空间      | —（连线输入） | 由 Trellis2ShapeStage 或 Trellis2UpsampleStage 生成的 latent 字典。它必须包含 `coords`（坐标布局，形状为 \[N, 4]）和 `samples`（逐体素形状 latent）；`coord_resolution` 和 `model_frame` 为可选。 |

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

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `positive`、`negative`、`shape_latent` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![Trellis2TextureStage 端口与连线示意](/svg/Trellis2TextureStage.svg)

## 同类节点

[Pixal3DConditioning](/nodes/03/Pixal3DConditioning.md) · [Pixal3D 多视角条件控制](/nodes/03/Pixal3DMultiViewConditioning.md) · [Trellis2Conditioning](/nodes/03/Trellis2Conditioning.md) · [Trellis2ShapeStage](/nodes/03/Trellis2ShapeStage.md) · [Trellis2 上采样阶段](/nodes/03/Trellis2UpsampleStage.md)
