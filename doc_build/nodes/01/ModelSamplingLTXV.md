> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# 采样算法（LTXV）（ModelSamplingLTXV）

<div class="node-meta"><code>ModelSamplingLTXV</code><span>model/patch/ltxv</span><span>角色：模型补丁</span></div>

ModelSamplingLTXV 节点根据 token 数量对模型应用高级采样参数。它通过在 token 范围内对 `base_shift` 和 `max_shift` 进行线性插值来计算偏移值，然后使用专门的采样配置为输入模型打补丁。如果提供了 latent，则由其维度决定 token 数量；否则使用 4096 个 token。

## 参数

| 参数           | 类型           | 默认 / 范围              | 说明                                                             |
| ------------ | ------------ | -------------------- | -------------------------------------------------------------- |
| `model`      | MODEL · 扩散模型 | —（连线输入）              | 应用了采样参数后的修改后模型。                                                |
| `max_shift`  | FLOAT        | 0.0 \~ 100.0，步长 0.01 | Flow 类模型（Flux 等）的采样偏移，分辨率越高越需要调大。                              |
| `base_shift` | FLOAT        | 0.0 \~ 100.0，步长 0.01 | Flow 匹配模型的时间步偏移基准，通常保持默认。                                      |
| `latent`（选填） | LATENT · 潜空间 | —（连线输入）              | 可选的 latent 输入，用于确定偏移计算所需的 token 数量。如果未提供，则使用默认的 token 数量 4096。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`max_shift`（2.05）、`base_shift`（0.95） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![ModelSamplingLTXV 端口与连线示意](/svg/ModelSamplingLTXV.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。
