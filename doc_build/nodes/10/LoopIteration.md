> For AI agents: the complete documentation index is available at /llms.txt, the full documentation bundle is available at /llms-full.txt.

# LoopIteration（LoopIteration）

<div class="node-meta"><code>LoopIteration</code><span>sd</span><span>角色：数值读取</span></div>

此节点为循环式工作流提供迭代元数据。它接收基于列表的输入，并传递每个列表的第一个元素，因此循环可以跟踪当前索引、是否为第一步或最后一步、当前列表项以及任何运行中的迭代值。缓存行为由 `reuse_cache` 标志控制。此节点被标记为仅供开发者使用。

## 参数

| 参数                            | 类型           | 默认 / 范围      | 说明                                                                  |
| ----------------------------- | ------------ | ------------ | ------------------------------------------------------------------- |
| `iteration_index`             | INT          | 整数           | 当前迭代的索引。                                                            |
| `is_first`                    | BOOLEAN · 布尔 | true / false | 当前迭代是否为第一次迭代。                                                       |
| `is_last`                     | BOOLEAN · 布尔 | true / false | 当前迭代是否为最后一次迭代。                                                      |
| `reuse_cache`                 | BOOLEAN · 布尔 | true / false | 控制结果是否可以从缓存中复用。启用时，节点会保持稳定的指纹，以便复用缓存结果。禁用时，会生成不匹配的指纹，使节点在每次迭代时重新运行。 |
| `list_item`（选填）               | \*           | —（连线输入）      | 本次迭代从列表中取出的项，未提供项时为 None。                                           |
| `current_iteration_value`（选填） | \*           | —（连线输入）      | 当前迭代携带的值，未提供值时为 None。该输出以列表形式返回。                                    |

## 输出

| 输出      | 类型      | 说明 |
| ------- | ------- | -- |
| INT     | INT     | 整数 |
| BOOLEAN | BOOLEAN | 布尔 |
| BOOLEAN | BOOLEAN | 布尔 |
| \*      | \*      | \* |
| \*      | \*      | \* |

## 怎么接

- **上游**：图像/潜空间/视频数据
- **下游**：任何 INT 参数口
- **接线**：输出的是数值，可接到任何同类型参数口（右键参数 →「转换为输入」）；常用来把图像尺寸、视频帧数动态传给下游，避免手改参数。

## 使用案例

从 `iteration_index`（整数）、`is_first`（true / false）、`is_last`（true / false） 开始填就能跑起来。典型接法：`图像` → 本节点 → `任何 INT 参数口`。输出类型是 INT，只能接同类型的输入端口，颜色对不上就是接错了。

## 端口与连线示意

![LoopIteration 端口与连线示意](/svg/LoopIteration.svg)

## 同类节点

[LoopProgress](/nodes/10/LoopProgress.md) · [LoopResult](/nodes/10/LoopResult.md)
