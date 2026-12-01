> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# Stable Cascade_B阶段_条件（StableCascade_StageB_Conditioning）

<div class="node-meta"><code>StableCascade_StageB_Conditioning</code><span>model/conditioning/stable cascade</span><span>角色：条件修饰</span></div>

StableCascade_StageB_Conditioning 节点通过将现有的 conditioning 信息与 Stage C 生成的先验潜在表示相结合，为 Stable Cascade Stage B 生成准备 conditioning 数据。它会复制每一条 conditioning 条目，并将 Stage C 的 latent 样本存入其中，这样后续的生成步骤就能使用这一先验信息，从而获得更连贯的结果。

## 参数

| 参数             | 类型                | 默认 / 范围 | 说明                                     |
| -------------- | ----------------- | ------- | -------------------------------------- |
| `conditioning` | CONDITIONING · 条件 | —（连线输入） | 已整合 Stage C 先验信息的修改后的 conditioning 数据。 |
| `stage_c`      | LATENT · 潜空间      | —（连线输入） | —                                      |

## 输出

| 输出           | 类型           | 说明 |
| ------------ | ------------ | -- |
| CONDITIONING | CONDITIONING | 条件 |

## 怎么接

- **上游**：CLIPTextEncode / 条件节点
- **下游**：KSampler.positive / negative
- **接线**：上游接 CLIPTextEncode 出来的条件，输出继续接 KSampler 的 `positive`/`negative`；多个条件修饰可以串联，后面的会覆盖或叠加前面的区域/强度设置。

## 使用案例

属于「条件修饰」类节点，向下游提供条件，最终进采样器的 positive 或 negative。从 `conditioning`、`stage_c` 开始填就能跑起来。典型接法：`CLIPTextEncode` → 本节点 → `KSampler.positive`。输出类型是 CONDITIONING，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![StableCascade_StageB_Conditioning 端口与连线示意](/svg/StableCascade_StageB_Conditioning.svg)
