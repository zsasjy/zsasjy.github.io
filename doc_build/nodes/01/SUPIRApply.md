> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SUPIRApply（SUPIRApply）

<div class="node-meta"><code>SUPIRApply</code><span>model/patch/supir</span><span>角色：模型补丁</span></div>

SUPIRApply 节点将 SUPIR 模型补丁应用于扩散模型。它使用该补丁修改模型的行为，使其能够在采样过程中融入来自输入图像的引导。该节点还提供控制项，用于随时间调整此引导的强度，并包含一个可选功能，帮助保持对原始输入的保真度。

## 参数

| 参数                   | 类型           | 默认 / 范围             | 说明                                                      |
| -------------------- | ------------ | ------------------- | ------------------------------------------------------- |
| `model`              | MODEL · 扩散模型 | —（连线输入）             | 应用了 SUPIR 补丁并配置了任何额外的 post-CFG 函数的输入模型克隆副本。             |
| `model_patch`        | MODEL_PATCH  | —（连线输入）             | 包含用于修改模型的权重和配置的 SUPIR 模型补丁。                             |
| `vae`                | VAE · 自编码器   | —（连线输入）             | 用于将输入图像编码为 latent 表示的 VAE（变分自编码器）。                      |
| `image`              | IMAGE · 图像   | —（连线输入）             | 用于引导生成过程的输入图像。仅使用前三个颜色通道（RGB）。                          |
| `strength_start`     | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 采样开始（高 sigma）时的控制强度。图像引导的影响从该值开始。（默认值：1.0）              |
| `strength_end`       | FLOAT        | 0.0 \~ 10.0，步长 0.01 | 采样结束（低 sigma）时的控制强度。从起始值线性插值。图像引导的影响在该值结束。（默认值：1.0）     |
| `restore_cfg`        | FLOAT        | 0.0 \~ 20.0，步长 0.1  | 将去噪输出拉向输入 latent。数值越高 = 对输入的保真度越强。0 表示禁用。（默认值：4.0，高级设置） |
| `restore_cfg_s_tmin` | FLOAT        | 0.0 \~ 1.0，步长 0.01  | sigma 阈值，低于该值时 `restore_cfg` 被禁用。（默认值：0.05，高级设置）        |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`model_patch`、`vae` 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![SUPIRApply 端口与连线示意](/svg/SUPIRApply.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。
