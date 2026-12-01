> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# SenseNova 采样选项（SenseNovaSamplingOptions）

<div class="node-meta"><code>SenseNovaSamplingOptions</code><span>model/patch/sensenova</span><span>角色：模型补丁</span></div>

SenseNova Sampling Options 用于在模型上设置 SenseNova flow shift。它会克隆输入模型，使用所选的 flow shift 值附加 SenseNova 模型采样配置，并返回修补后的模型，供采样过程中使用。

## 参数

| 参数      | 类型           | 默认 / 范围 | 说明                                                     |
| ------- | ------------ | ------- | ------------------------------------------------------ |
| `model` | MODEL · 扩散模型 | —（连线输入） | 应用了 SenseNova flow shift 采样配置的输入模型克隆。                  |
| `shift` | FLOAT        | 浮点数     | 在 SenseNova 模型采样上设置的 flow shift 值（默认值：3.0；UI 步长：0.01）。 |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`shift`（3.0） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。注意：补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。

## 端口与连线示意

![SenseNovaSamplingOptions 端口与连线示意](/svg/SenseNovaSamplingOptions.svg)

## 实战提示

- 补丁节点按「加载器 → 补丁 → 采样器」的顺序串接，顺序不同效果不同。
