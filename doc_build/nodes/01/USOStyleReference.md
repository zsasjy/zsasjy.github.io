> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# USO风格参考（USOStyleReference）

<div class="node-meta"><code>USOStyleReference</code><span>model/patch/flux</span><span>角色：模型补丁</span></div>

USOStyleReference 节点通过将 CLIP 视觉特征与模型补丁相结合，将风格参考应用于模型，并返回输入模型的修补副本。视觉风格信息与模型的文本条件相结合，从而影响生成结果。此节点适用于 Flux 模型，并被标记为实验性功能。

## 参数

| 参数                   | 类型                 | 默认 / 范围 | 说明                                                       |
| -------------------- | ------------------ | ------- | -------------------------------------------------------- |
| `model`              | MODEL · 扩散模型       | —（连线输入） | 已应用风格参考补丁的修改后模型。                                         |
| `model_patch`        | MODEL_PATCH        | —（连线输入） | 扩散模型（UNet/DiT）。通常来自 CheckpointLoaderSimple 或 UNETLoader。 |
| `clip_vision_output` | CLIP_VISION_OUTPUT | —（连线输入） | 把提示词编码成条件的文本塔，必须与模型家族匹配。                                 |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`model_patch`、`clip_vision_output` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![USOStyleReference 端口与连线示意](/svg/USOStyleReference.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 同类节点

[采样算法（Flux）](/nodes/01/ModelSamplingFlux.md)
