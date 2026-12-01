> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# EasyCache（EasyCache）

<div class="node-meta"><code>EasyCache</code><span>advanced/debug</span><span>角色：模型补丁</span></div>

EasyCache 节点向扩散模型添加原生缓存系统，通过复用先前已计算步骤的结果而不是重新计算每个步骤来加速采样。它仅在采样过程中可配置的起点和终点之间激活，并且当估计的输出变化保持低于用户定义的阈值时跳过步骤。这是一个实验性节点，用于高级调试用途。

## 参数

| 参数                | 类型           | 默认 / 范围            | 说明                   |
| ----------------- | ------------ | ------------------ | -------------------- |
| `model`           | MODEL · 扩散模型 | —（连线输入）            | 添加了 EasyCache 功能的模型。 |
| `reuse_threshold` | FLOAT        | 0.0 \~ 3.0，步长 0.01 | —                    |
| `start_percent`   | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 从采样进度的该比例开始生效，0 为起点。 |
| `end_percent`     | FLOAT        | 0.0 \~ 1.0，步长 0.01 | 到该比例停止生效，1 为终点。      |
| `verbose`         | BOOLEAN · 布尔 | true / false       | —                    |

## 输出

| 输出    | 类型    | 说明   |
| ----- | ----- | ---- |
| MODEL | MODEL | 扩散模型 |

## 怎么接

- **上游**：CheckpointLoaderSimple / UNETLoader
- **下游**：KSampler / 下一个补丁节点
- **接线**：串在模型链中间：上游接 CheckpointLoaderSimple / UNETLoader 的 MODEL，输出接 KSampler 的 `model` 或下一个补丁；多个补丁叠加时顺序会改变结果。

## 使用案例

属于「模型补丁」类节点，向下游提供可采样的模型对象。从 `model`、`reuse_threshold`（0.2）、`start_percent`（0.15） 开始填就能跑起来。典型接法：`CheckpointLoaderSimple` → 本节点 → `KSampler`。输出类型是 MODEL，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![EasyCache 端口与连线示意](/svg/EasyCache.svg)

## 同类节点

[惰性缓存](/nodes/12/LazyCache.md) · [模型计算Dtype](/nodes/12/ModelComputeDtype.md)
