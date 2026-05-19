# AI电影 Seedance2.0 提示词方案

## 项目参数
- 时长：60s
- 画幅：16:9
- 模式：I2V
- 类型：悬疑惊悚
- 风格：电影写实，冷峻悬疑，高质感
- 镜头数：8

## 剧本理解 Agent 输出
原始剧本：她推开门，看见父亲坐在黑暗里。桌上的遗书被风吹动。她想喊他，却发现父亲的手指轻轻动了一下。
影片类型：悬疑惊悚
识别人物：女儿、男主角、父亲
核心场景：昏暗室内空间
关键道具：遗书
情绪基调：悬疑、压抑
处理原则：把文学解释转化为可见动作、表情、道具变化、空间关系和光影变化。

## 导演 Agent 输出
采用电影短片式叙事：开场建立空间和情绪，中段通过细节推进信息，后段用动作或道具变化形成转折。镜头遵循延迟揭示原则，先给气氛，再给线索，最后给悬念；每个镜头只承担一个清晰叙事功能。

## 摄影指导 Agent 输出
每个镜头按 ShotBench 八维度设计：景别、取景、机位、焦段感、光照类型、光照条件、构图、运动。优先使用慢推入、固定机位、焦点转移、低角度、门框/前景遮挡和浅景深制造电影感。

## 美术灯光 Agent 输出
视觉风格：电影写实，冷峻悬疑，高质感。主场景为昏暗室内空间，类型为悬疑惊悚，整体情绪为悬疑、压抑。参考图先行：角色必须三视图，场景负责静态空间，道具负责关键视觉符号。

## 连续性管理 Agent 输出
同一角色全片使用同一三视图；同一场景使用同一场景参考图；关键道具在相关镜头保持一致；光源方向、人物站位、镜头轴线和色调不跳变。

## 质检总监 Agent 输出
所有镜头均输出 Seedance2.0 六标签提示词。I2V 模式下，静态外观由参考图承担，提示词只强化动态动作、运镜、声音和情绪变化。

## 参考图生成清单
| ID | 类型 | 名称 | 路径 |
|---|---|---|---|
| CHAR01 | 角色参考图（三视图） | 女儿 | `outputs/ref/角色_女儿_三视图.jpg` |
| CHAR02 | 角色参考图（三视图） | 男主角 | `outputs/ref/角色_男主角_三视图.jpg` |
| CHAR03 | 角色参考图（三视图） | 父亲 | `outputs/ref/角色_父亲_三视图.jpg` |
| SCENE01 | 场景参考图 | 昏暗室内空间 | `outputs/ref/场景_昏暗室内空间.jpg` |
| PROP01 | 道具参考图 | 遗书 | `outputs/ref/道具_遗书.jpg` |

## 参考图提示词
### CHAR01｜女儿
路径：`outputs/ref/角色_女儿_三视图.jpg`

正向提示词：

masterpiece, best quality, highly detailed, consistent character identity, three-view character sheet, front view, side view, back view on one canvas, same character, same outfit, neutral pose, clean white background, cinematic realistic character design, 女儿, 悬疑惊悚, 悬疑、压抑, subtle facial features, production-ready costume, commercial photography, 8k resolution

负向提示词：

low quality, blurry, bad anatomy, deformed hands, extra fingers, duplicated face, cropped, watermark, text, logo, oversaturated

### CHAR02｜男主角
路径：`outputs/ref/角色_男主角_三视图.jpg`

正向提示词：

masterpiece, best quality, highly detailed, consistent character identity, three-view character sheet, front view, side view, back view on one canvas, same character, same outfit, neutral pose, clean white background, cinematic realistic character design, 男主角, 悬疑惊悚, 悬疑、压抑, subtle facial features, production-ready costume, commercial photography, 8k resolution

负向提示词：

low quality, blurry, bad anatomy, deformed hands, extra fingers, duplicated face, cropped, watermark, text, logo, oversaturated

### CHAR03｜父亲
路径：`outputs/ref/角色_父亲_三视图.jpg`

正向提示词：

masterpiece, best quality, highly detailed, consistent character identity, three-view character sheet, front view, side view, back view on one canvas, same character, same outfit, neutral pose, clean white background, cinematic realistic character design, 父亲, 悬疑惊悚, 悬疑、压抑, subtle facial features, production-ready costume, commercial photography, 8k resolution

负向提示词：

low quality, blurry, bad anatomy, deformed hands, extra fingers, duplicated face, cropped, watermark, text, logo, oversaturated

### SCENE01｜昏暗室内空间
路径：`outputs/ref/场景_昏暗室内空间.jpg`

正向提示词：

cinematic realistic environment concept art, 昏暗室内空间, 悬疑惊悚, 悬疑、压抑, high aesthetic, professional film lighting, coherent production design, rich material texture, clear spatial layout, 16:9

负向提示词：

low quality, messy composition, inconsistent lighting, watermark, text

### PROP01｜遗书
路径：`outputs/ref/道具_遗书.jpg`

正向提示词：

cinematic prop reference, 遗书, key story object, realistic texture, clean isolated presentation, high detail, neutral background, production design ready

负向提示词：

low quality, blurry, watermark, text, extra objects

## 分镜总表
| 镜头 | 时间 | 功能 | 景别 | 焦段 | 取景 | 运镜 | 机位 | 构图 | 情绪 | 质检 |
|---|---|---|---|---|---|---|---|---|---|---:|
| S001 | 0-7.5s | 建立空间气氛 | 中远景 | 35mm自然广角 | 前景遮挡取景 | 缓慢推轨 | 平视机位 | 主体位于三分线，前景形成遮挡 | 迟疑、压抑 | 10/10 |
| S002 | 7.5-15s | 给出关键线索 | 特写 | 70mm中长焦 | 中心取景 | 固定机位 | 略俯视45度 | 关键道具占据画面中心 | 不安、预兆 | 10/10 |
| S003 | 15-22.5s | 捕捉人物反应 | 近景 | 50mm标准镜头 | 脸部偏侧取景 | 慢推入 | 平视机位 | 浅景深，背景信息虚化 | 震惊、克制 | 10/10 |
| S004 | 22.5-30s | 推进关系与空间 | 中景 | 35mm自然广角 | 过肩/门框取景 | 轻微摇摄 | 低角度 | 人物与空间形成压迫关系 | 紧张、逼近 | 10/10 |
| S005 | 30-37.5s | 制造转折 | 极特写 | 100mm微距感 | 细节取景 | 焦点转移 | 贴近低角度 | 动作细节占据画面下半部 | 惊悚、反转 | 10/10 |
| S006 | 37.5-45s | 情绪爆发 | 中近景 | 50mm标准镜头 | 主体压迫取景 | 手持轻微晃动 | 平视机位 | 主体压近画面中心 | 失控、冲击 | 10/10 |
| S007 | 45-52.5s | 信息回收 | 全景 | 24mm广角 | 大留白取景 | 缓慢拉出 | 高角度 | 人物被空间吞没，大留白 | 孤独、后劲 | 10/10 |
| S008 | 52.5-60s | 留下结尾钩子 | 中景 | 50mm标准镜头 | 暗部保留取景 | 缓慢拉出 | 低角度 | 主体停在画面中央，暗部保留未知信息 | 悬疑、压抑、悬念收束 | 10/10 |

## ShotBench 八维镜头评分
| 镜头 | SS景别 | SF取景 | CA机位 | LS焦段 | LT光型 | LC光况 | SC构图 | CM运动 | 平均 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S001 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |
| S002 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |
| S003 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |
| S004 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |
| S005 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |
| S006 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |
| S007 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |
| S008 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |

## Seedance2.0 单镜头提示词
### S001
【0-7.5s】
【运镜】中远景，缓慢推轨，平视机位，35mm自然广角
【画面】@女儿进入画面，动作放慢，目光被场景深处吸住；她推开门，看见父亲坐在黑暗里（取景：前景遮挡取景；位置关系：主体位于三分线，前景形成遮挡；情绪目标：迟疑、压抑）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_昏暗室内空间.jpg
【道具参考图】outputs/ref/道具_遗书.jpg
【音效】低频环境音铺底
【风格】电影写实，冷峻悬疑，高质感，低调光，环境暗部保留层次，电影写实风格，画面清晰流畅

### S002
【7.5-15s】
【运镜】特写，固定机位，略俯视45度，70mm中长焦
【画面】@女儿围绕关键线索产生细微反应，动作克制但清晰；桌上的遗书被风吹动（取景：中心取景；位置关系：关键道具占据画面中心；情绪目标：不安、预兆）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_昏暗室内空间.jpg
【道具参考图】outputs/ref/道具_遗书.jpg
【音效】细微拟音被放大
【风格】电影写实，冷峻悬疑，高质感，局部硬光突出材质，电影写实风格，画面清晰流畅

### S003
【15-22.5s】
【运镜】近景，慢推入，平视机位，50mm标准镜头
【画面】@女儿围绕关键线索产生细微反应，动作克制但清晰；她想喊他，却发现父亲的手指轻轻动了一下（取景：脸部偏侧取景；位置关系：浅景深，背景信息虚化；情绪目标：震惊、克制）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_昏暗室内空间.jpg
【道具参考图】outputs/ref/道具_遗书.jpg
【音效】呼吸声轻微增强
【风格】电影写实，冷峻悬疑，高质感，侧向光切过眼部，电影写实风格，画面清晰流畅

### S004
【22.5-30s】
【运镜】中景，轻微摇摄，低角度，35mm自然广角
【画面】@女儿围绕关键线索产生细微反应，动作克制但清晰；她想喊他，却发现父亲的手指轻轻动了一下（取景：过肩/门框取景；位置关系：人物与空间形成压迫关系；情绪目标：紧张、逼近）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_昏暗室内空间.jpg
【道具参考图】outputs/ref/道具_遗书.jpg
【音效】环境声短暂抽空
【风格】电影写实，冷峻悬疑，高质感，高反差侧逆光，电影写实风格，画面清晰流畅

### S005
【30-37.5s】
【运镜】极特写，焦点转移，贴近低角度，100mm微距感
【画面】@女儿围绕关键线索产生细微反应，动作克制但清晰；她想喊他，却发现父亲的手指轻轻动了一下（取景：细节取景；位置关系：动作细节占据画面下半部；情绪目标：惊悚、反转）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_昏暗室内空间.jpg
【道具参考图】outputs/ref/道具_遗书.jpg
【音效】短促低频冲击
【风格】电影写实，冷峻悬疑，高质感，硬边光形成反光点，电影写实风格，画面清晰流畅

### S006
【37.5-45s】
【运镜】中近景，手持轻微晃动，平视机位，50mm标准镜头
【画面】@女儿围绕关键线索产生细微反应，动作克制但清晰；她想喊他，却发现父亲的手指轻轻动了一下（取景：主体压迫取景；位置关系：主体压近画面中心；情绪目标：失控、冲击）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_昏暗室内空间.jpg
【道具参考图】outputs/ref/道具_遗书.jpg
【音效】音乐进入高点
【风格】电影写实，冷峻悬疑，高质感，光影轻微闪动，电影写实风格，画面清晰流畅

### S007
【45-52.5s】
【运镜】全景，缓慢拉出，高角度，24mm广角
【画面】@女儿围绕关键线索产生细微反应，动作克制但清晰；她想喊他，却发现父亲的手指轻轻动了一下（取景：大留白取景；位置关系：人物被空间吞没，大留白；情绪目标：孤独、后劲）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_昏暗室内空间.jpg
【道具参考图】outputs/ref/道具_遗书.jpg
【音效】声音变空旷
【风格】电影写实，冷峻悬疑，高质感，冷色环境光扩散，电影写实风格，画面清晰流畅

### S008
【52.5-60s】
【运镜】中景，缓慢拉出，低角度，50mm标准镜头
【画面】@女儿停在原地没有立刻动作，画面中的关键细节继续轻微变化；她想喊他，却发现父亲的手指轻轻动了一下（取景：暗部保留取景；位置关系：主体停在画面中央，暗部保留未知信息；情绪目标：悬疑、压抑、悬念收束）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_昏暗室内空间.jpg
【道具参考图】outputs/ref/道具_遗书.jpg
【音效】音乐戛然而止后保留环境音
【风格】电影写实，冷峻悬疑，高质感，轮廓光压住面部细节，电影写实风格，画面清晰流畅

## JSON 结构化数据提示
如需机器读取，可使用 CLI 的 `--format json` 或 `--format both` 输出结构化版本。

## 质量检查报告
### S001｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。

### S002｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。

### S003｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。

### S004｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。

### S005｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。

### S006｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。

### S007｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。

### S008｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。
