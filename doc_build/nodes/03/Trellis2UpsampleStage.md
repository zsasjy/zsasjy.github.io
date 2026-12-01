> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Trellis2 上采样阶段（Trellis2UpsampleStage）

<div class="node-meta"><code>Trellis2UpsampleStage</code><span>model/conditioning/trellis</span><span>角色：条件修饰</span></div>

此节点将 512 分辨率的形状 latent 上采样为高分辨率稀疏坐标，并在目标分辨率下准备第二阶段形状采样的第二次采样过程。它会将各阶段的元数据附加到 conditioning 上，以便模型在生成过程中使用。

## 参数

| 参数                  | 类型                | 默认 / 范围             | 说明                                        |
| ------------------- | ----------------- | ------------------- | ----------------------------------------- |
| `positive`          | CONDITIONING · 条件 | —（连线输入）             | 附加了上采样阶段形状元数据的正向 conditioning。            |
| `negative`          | CONDITIONING · 条件 | —（连线输入）             | 附加了上采样阶段形状元数据的负向 conditioning。            |
| `shape_latent`      | LATENT · 潜空间      | —（连线输入）             | 来自第一阶段形状 KSampler 的 512 分辨率形状 latent 输出。  |
| `vae`               | VAE · 自编码器        | —（连线输入）             | 用于将形状 latent 解码为高分辨率稀疏坐标的 Trellis2 VAE。   |
| `target_resolution` | INT               | 1024 \~ 2048，步长 128 | 上采样后形状的体素分辨率。数值越高 = 细节越多，显存占用越大。默认值：1024。 |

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

![Trellis2UpsampleStage 端口与连线示意](/svg/Trellis2UpsampleStage.svg)

## 同类节点

[Pixal3DConditioning](/nodes/03/Pixal3DConditioning.md) · [Pixal3D 多视角条件控制](/nodes/03/Pixal3DMultiViewConditioning.md) · [Trellis2Conditioning](/nodes/03/Trellis2Conditioning.md) · [Trellis2ShapeStage](/nodes/03/Trellis2ShapeStage.md) · [Trellis2TextureStage](/nodes/03/Trellis2TextureStage.md)
