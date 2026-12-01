> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 采样算法（SD3）（ModelSamplingSD3）

<div class="node-meta"><code>ModelSamplingSD3</code><span>model/patch/stable diffusion</span><span>角色：模型补丁</span><span class="star">★ 常用节点</span></div>

此节点将 Stable Diffusion 3 风格的采样设置应用于模型。它会复制模型，并将其采样方法替换为一种基于流的采样配置，该配置使用给定的 `shift` 值，该值控制采样分布的形成方式。

## 参数

| 参数      | 类型           | 默认 / 范围              | 说明                 |
| ------- | ------------ | -------------------- | ------------------ |
| `model` | MODEL · 扩散模型 | —（连线输入）              | 已应用 SD3 采样参数的修改后模型 |
| `shift` | FLOAT        | 0.0 \~ 100.0，步长 0.01 | —                  |

## 输出

| 输出   | 类型    | 说明   |
| ---- | ----- | ---- |
| 扩散模型 | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`shift`（3.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![ModelSamplingSD3 端口与连线示意](/svg/ModelSamplingSD3.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。
