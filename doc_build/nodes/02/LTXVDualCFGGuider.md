> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LTXV 双CFG引导器（LTXVDualCFGGuider）

<div class="node-meta"><code>LTXVDualCFGGuider</code><span>model/sampling/guiders</span><span>角色：引导器</span></div>

此节点为 LTXV-AV 模型创建引导采样对象（CFG guider）。它对打包的 LTXV-AV latent 的视频部分和音频部分分别应用不同的引导系数，让你可以独立控制条件对每种模态的影响。如果两个系数相等，或者 latent 不包含分离的视频和音频组件，则改为使用一个统一的总体系数。

## 参数

| 参数          | 类型                | 默认 / 范围             | 说明                             |
| ----------- | ----------------- | ------------------- | ------------------------------ |
| `model`     | MODEL · 扩散模型      | —（连线输入）             | 采样时要使用的模型。                     |
| `positive`  | CONDITIONING · 条件 | —（连线输入）             | 正向条件，引导生成朝向其方向。                |
| `negative`  | CONDITIONING · 条件 | —（连线输入）             | 负向条件，引导生成远离其方向。                |
| `video_cfg` | FLOAT             | 0.0 \~ 100.0，步长 0.1 | 应用于 latent 视频模态的引导强度（默认值：3.0）。 |
| `audio_cfg` | FLOAT             | 0.0 \~ 100.0，步长 0.1 | 应用于 latent 音频模态的引导强度（默认值：7.0）。 |

## 输出

| 输出     | 类型     | 说明  |
| ------ | ------ | --- |
| GUIDER | GUIDER | 引导器 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：SamplerCustomAdvanced
- **接线**：把模型与条件封装成 GUIDER：MODEL 接 `model`、条件接 `positive`/`negative`，输出接 SamplerCustomAdvanced 的 `guider`，用来实现双模型、跳过 CFG 等特殊引导。

## 使用案例

从 `model`、`positive`、`negative` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `SamplerCustomAdvanced`。输出类型是 GUIDER，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LTXVDualCFGGuider 端口与连线示意](/svg/LTXVDualCFGGuider.svg)

## 同类节点

[基本引导器](/nodes/02/BasicGuider.md) · [CFG引导器](/nodes/02/CFGGuider.md) · [双CFG引导器](/nodes/02/DualCFGGuider.md) · [CFG 覆盖](/nodes/02/CFGOverride.md) · [双模型 CFG 指导器](/nodes/02/DualModelGuider.md) · [视频线性CFG引导](/nodes/02/VideoLinearCFGGuidance.md) · [视频三角形CFG引导](/nodes/02/VideoTriangleCFGGuidance.md)
