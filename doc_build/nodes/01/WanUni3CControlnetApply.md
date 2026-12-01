> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 应用 Wan Uni3C ControlNet（WanUni3CControlnetApply）

<div class="node-meta"><code>WanUni3CControlnetApply</code><span>model/patch/wan</span><span>角色：模型补丁</span></div>

此节点将一个 Uni3C ControlNet 应用于 Wan 视频扩散模型，利用渲染的引导视频（例如，扭曲的点云渲染）来影响模型的输出。它在特定的块层注入控制信号，从而在视频生成过程中实现基于相机轨迹的引导。

## 参数

| 参数              | 类型           | 默认 / 范围               | 说明                                                       |
| --------------- | ------------ | --------------------- | -------------------------------------------------------- |
| `model`         | MODEL · 扩散模型 | —（连线输入）               | 应用了 Uni3C ControlNet 后的修补版 Wan 模型。                       |
| `model_patch`   | MODEL_PATCH  | —（连线输入）               | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `vae`           | VAE · 自编码器   | —（连线输入）               | 用于将引导视频编码为潜空间的 VAE。                                      |
| `render_video`  | IMAGE · 图像   | —（连线输入）               | —                                                        |
| `strength`      | FLOAT        | -10.0 \~ 10.0，步长 0.01 | 该节点作用的整体强度，1.0 为默认，0 相当于旁路。                              |
| `start_percent` | FLOAT        | 0.0 \~ 1.0，步长 0.001   | 从采样进度的该比例开始生效，0 为起点。                                     |
| `end_percent`   | FLOAT        | 0.0 \~ 1.0，步长 0.001   | 到该比例停止生效，1 为终点。                                          |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`model_patch`、`vae` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![WanUni3CControlnetApply 端口与连线示意](/svg/WanUni3CControlnetApply.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。
