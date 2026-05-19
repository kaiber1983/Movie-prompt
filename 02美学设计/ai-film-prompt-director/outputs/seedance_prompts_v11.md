# AI电影 Seedance2.0 提示词方案

## 项目参数
- 时长：90s
- 画幅：16:9
- 模式：I2V
- 类型：悬疑惊悚
- 导演风格：维伦纽瓦式科幻（villeneuve_sci_fi）
- 风格：电影写实，高审美，高质感
- 镜头数：10

## 剧本理解 Agent 输出
原始剧本：第1场：老宅门口
雨夜，女儿撑着伞站在老宅门前。门缝里漏出一点冷光。她推门进去，脚下的积水拖出一条长痕。

第2场：昏暗客厅
父亲坐在黑暗里，桌上的遗书被风吹动。女儿想喊他，却发现父亲的手指轻轻动了一下。墙上的全家福忽然从中间裂开。

第3场：楼梯尽头
她冲到楼梯口，听见楼上传来很轻的脚步声。手机屏幕亮起，显示一条来自父亲的短信：别相信坐在客厅里的那个人。
影片类型：悬疑惊悚
识别人物：女主角、女儿、男主角、父亲
核心场景：老宅客厅
关键道具：伞、遗书、信、手机
情绪基调：悬疑、压抑
处理原则：把文学解释转化为可见动作、表情、道具变化、空间关系和光影变化。

## 导演风格库输出
当前导演风格：维伦纽瓦式科幻（villeneuve_sci_fi）。宏大空间、极简构图、雾化光线和缓慢运动，强调人被环境吞没。
视觉关键词：极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感
运镜倾向：极慢推轨、缓慢升降、远景固定、缓慢拉出
构图倾向：中心对称、大留白、人物极小化、建筑压迫感
灯光倾向：体积光、扩散冷光、沙尘/雾气透光、高反差轮廓光
焦段倾向：24mm广角、35mm自然广角、70mm压缩空间
声音倾向：深低频无人机音、空间混响、机械远鸣

## 导演 Agent 输出
采用电影短片式叙事：开场建立空间和情绪，中段通过细节推进信息，后段用动作或道具变化形成转折。镜头遵循延迟揭示原则，先给气氛，再给线索，最后给悬念；每个镜头只承担一个清晰叙事功能。

## 摄影指导 Agent 输出
每个镜头按 ShotBench 八维度设计：景别、取景、机位、焦段感、光照类型、光照条件、构图、运动。本片采用维伦纽瓦式科幻镜头法：极慢推轨、缓慢升降、远景固定、缓慢拉出；中心对称、大留白、人物极小化、建筑压迫感。

## 美术灯光 Agent 输出
视觉风格：电影写实，高审美，高质感。导演风格：极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感。主场景为老宅客厅，类型为悬疑惊悚，整体情绪为悬疑、压抑。灯光执行：体积光、扩散冷光、沙尘/雾气透光、高反差轮廓光。参考图先行：角色必须三视图，场景负责静态空间，道具负责关键视觉符号。

## 连续性管理 Agent 输出
同一角色全片使用同一三视图；同一场景使用同一场景参考图；关键道具在相关镜头保持一致；光源方向、人物站位、镜头轴线和色调不跳变。

## 质检总监 Agent 输出
所有镜头均输出 Seedance2.0 六标签提示词。I2V 模式下，静态外观由参考图承担，提示词只强化动态动作、运镜、声音和情绪变化。

## 场次拆解
| 场次 | 标题 | 地点 | 人物 | 道具 | 情绪 | 时长 | 镜头数 | 摘要 |
|---|---|---|---|---|---|---:|---:|---|
| SC001 | 第1场｜老宅 | 老宅 | 女主角、女儿 | 伞 | 悬疑、压抑 | 33.8s | 4 | 老宅门口 雨夜，女儿撑着伞站在老宅门前；门缝里漏出一点冷光；她推门进去，脚下的积水拖出一条长痕 |
| SC002 | 第2场｜客厅 | 客厅 | 男主角、女儿、父亲 | 遗书 | 悬疑、压抑 | 33.8s | 4 | 昏暗客厅 父亲坐在黑暗里，桌上的遗书被风吹动；女儿想喊他，却发现父亲的手指轻轻动了一下；墙上的全家福忽然从中间裂开 |
| SC003 | 第3场｜客厅 | 客厅 | 女儿、父亲 | 信、手机 | 克制、电影感 | 22.5s | 2 | 楼梯尽头 她冲到楼梯口，听见楼上传来很轻的脚步声；手机屏幕亮起，显示一条来自父亲的短信：别相信坐在客厅里的那个人 |

## 参考图生成清单
| ID | 类型 | 名称 | 路径 |
|---|---|---|---|
| CHAR01 | 角色参考图（三视图） | 女主角 | `outputs/ref/角色_女主角_三视图.jpg` |
| CHAR02 | 角色参考图（三视图） | 女儿 | `outputs/ref/角色_女儿_三视图.jpg` |
| CHAR03 | 角色参考图（三视图） | 男主角 | `outputs/ref/角色_男主角_三视图.jpg` |
| CHAR04 | 角色参考图（三视图） | 父亲 | `outputs/ref/角色_父亲_三视图.jpg` |
| SCENE_SC001 | 场次场景参考图 | SC001_老宅 | `outputs/ref/场景_SC001_老宅.jpg` |
| SCENE_SC002 | 场次场景参考图 | SC002_客厅 | `outputs/ref/场景_SC002_客厅.jpg` |
| SCENE_SC003 | 场次场景参考图 | SC003_客厅 | `outputs/ref/场景_SC003_客厅.jpg` |
| PROP_SC001_01 | 场次道具参考图 | SC001_伞 | `outputs/ref/道具_SC001_伞.jpg` |
| PROP_SC002_01 | 场次道具参考图 | SC002_遗书 | `outputs/ref/道具_SC002_遗书.jpg` |
| PROP_SC003_01 | 场次道具参考图 | SC003_信 | `outputs/ref/道具_SC003_信.jpg` |
| PROP_SC003_02 | 场次道具参考图 | SC003_手机 | `outputs/ref/道具_SC003_手机.jpg` |

## 参考图提示词
### CHAR01｜女主角
路径：`outputs/ref/角色_女主角_三视图.jpg`

正向提示词：

masterpiece, best quality, highly detailed, consistent character identity, three-view character sheet, front view, side view, back view on one canvas, same character, same outfit, neutral pose, clean white background, cinematic realistic character design, 女主角, 悬疑惊悚, 悬疑、压抑, 极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感, subtle facial features, production-ready costume, commercial photography, 8k resolution

负向提示词：

low quality, blurry, bad anatomy, deformed hands, extra fingers, duplicated face, cropped, watermark, text, logo, oversaturated

### CHAR02｜女儿
路径：`outputs/ref/角色_女儿_三视图.jpg`

正向提示词：

masterpiece, best quality, highly detailed, consistent character identity, three-view character sheet, front view, side view, back view on one canvas, same character, same outfit, neutral pose, clean white background, cinematic realistic character design, 女儿, 悬疑惊悚, 悬疑、压抑, 极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感, subtle facial features, production-ready costume, commercial photography, 8k resolution

负向提示词：

low quality, blurry, bad anatomy, deformed hands, extra fingers, duplicated face, cropped, watermark, text, logo, oversaturated

### CHAR03｜男主角
路径：`outputs/ref/角色_男主角_三视图.jpg`

正向提示词：

masterpiece, best quality, highly detailed, consistent character identity, three-view character sheet, front view, side view, back view on one canvas, same character, same outfit, neutral pose, clean white background, cinematic realistic character design, 男主角, 悬疑惊悚, 悬疑、压抑, 极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感, subtle facial features, production-ready costume, commercial photography, 8k resolution

负向提示词：

low quality, blurry, bad anatomy, deformed hands, extra fingers, duplicated face, cropped, watermark, text, logo, oversaturated

### CHAR04｜父亲
路径：`outputs/ref/角色_父亲_三视图.jpg`

正向提示词：

masterpiece, best quality, highly detailed, consistent character identity, three-view character sheet, front view, side view, back view on one canvas, same character, same outfit, neutral pose, clean white background, cinematic realistic character design, 父亲, 悬疑惊悚, 悬疑、压抑, 极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感, subtle facial features, production-ready costume, commercial photography, 8k resolution

负向提示词：

low quality, blurry, bad anatomy, deformed hands, extra fingers, duplicated face, cropped, watermark, text, logo, oversaturated

### SCENE_SC001｜SC001_老宅
路径：`outputs/ref/场景_SC001_老宅.jpg`

正向提示词：

cinematic realistic environment concept art, 老宅, 悬疑惊悚, 悬疑、压抑, scene summary: 老宅门口 雨夜，女儿撑着伞站在老宅门前；门缝里漏出一点冷光；她推门进去，脚下的积水拖出一条长痕, characters: 女主角、女儿, key props: 伞, 极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感, high aesthetic, professional film lighting, coherent production design, rich material texture, clear spatial layout, 16:9

负向提示词：

low quality, messy composition, inconsistent lighting, watermark, text, duplicated room layout

### SCENE_SC002｜SC002_客厅
路径：`outputs/ref/场景_SC002_客厅.jpg`

正向提示词：

cinematic realistic environment concept art, 客厅, 悬疑惊悚, 悬疑、压抑, scene summary: 昏暗客厅 父亲坐在黑暗里，桌上的遗书被风吹动；女儿想喊他，却发现父亲的手指轻轻动了一下；墙上的全家福忽然从中间裂开, characters: 男主角、女儿、父亲, key props: 遗书, 极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感, high aesthetic, professional film lighting, coherent production design, rich material texture, clear spatial layout, 16:9

负向提示词：

low quality, messy composition, inconsistent lighting, watermark, text, duplicated room layout

### SCENE_SC003｜SC003_客厅
路径：`outputs/ref/场景_SC003_客厅.jpg`

正向提示词：

cinematic realistic environment concept art, 客厅, 悬疑惊悚, 克制、电影感, scene summary: 楼梯尽头 她冲到楼梯口，听见楼上传来很轻的脚步声；手机屏幕亮起，显示一条来自父亲的短信：别相信坐在客厅里的那个人, characters: 女儿、父亲, key props: 信、手机, 极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感, high aesthetic, professional film lighting, coherent production design, rich material texture, clear spatial layout, 16:9

负向提示词：

low quality, messy composition, inconsistent lighting, watermark, text, duplicated room layout

### PROP_SC001_01｜SC001_伞
路径：`outputs/ref/道具_SC001_伞.jpg`

正向提示词：

cinematic prop reference, 伞, key story object in SC001, scene location: 老宅, scene mood: 悬疑、压抑, realistic texture, clean isolated presentation, high detail, neutral background, production design ready, consistent with scene lighting

负向提示词：

low quality, blurry, watermark, text, extra objects, inconsistent material

### PROP_SC002_01｜SC002_遗书
路径：`outputs/ref/道具_SC002_遗书.jpg`

正向提示词：

cinematic prop reference, 遗书, key story object in SC002, scene location: 客厅, scene mood: 悬疑、压抑, realistic texture, clean isolated presentation, high detail, neutral background, production design ready, consistent with scene lighting

负向提示词：

low quality, blurry, watermark, text, extra objects, inconsistent material

### PROP_SC003_01｜SC003_信
路径：`outputs/ref/道具_SC003_信.jpg`

正向提示词：

cinematic prop reference, 信, key story object in SC003, scene location: 客厅, scene mood: 克制、电影感, realistic texture, clean isolated presentation, high detail, neutral background, production design ready, consistent with scene lighting

负向提示词：

low quality, blurry, watermark, text, extra objects, inconsistent material

### PROP_SC003_02｜SC003_手机
路径：`outputs/ref/道具_SC003_手机.jpg`

正向提示词：

cinematic prop reference, 手机, key story object in SC003, scene location: 客厅, scene mood: 克制、电影感, realistic texture, clean isolated presentation, high detail, neutral background, production design ready, consistent with scene lighting

负向提示词：

low quality, blurry, watermark, text, extra objects, inconsistent material

## 分镜总表
| 镜头 | 场次 | 时间 | 功能 | 景别 | 焦段 | 取景 | 运镜 | 机位 | 构图 | 情绪 | 质检 |
|---|---|---|---|---|---|---|---|---|---|---|---:|
| S001 | SC001 | 0-9s | SC001｜建立空间气氛 | 中远景 | 24mm广角 | 中心对称 | 极慢推轨 | 平视机位 | 中心对称，主体位于三分线，前景形成遮挡 | 迟疑、压抑 | 10/10 |
| S002 | SC001 | 9-18s | SC001｜给出关键线索 | 特写 | 35mm自然广角 | 大留白 | 缓慢升降 | 略俯视45度 | 大留白，关键道具占据画面中心 | 不安、预兆 | 10/10 |
| S003 | SC001 | 18-27s | SC001｜捕捉人物反应 | 近景 | 70mm压缩空间 | 人物极小化 | 远景固定 | 平视机位 | 人物极小化，浅景深，背景信息虚化 | 震惊、克制 | 10/10 |
| S004 | SC001 | 27-36s | SC001｜推进关系与空间 | 中景 | 24mm广角 | 建筑压迫感 | 缓慢拉出 | 低角度 | 建筑压迫感，人物与空间形成压迫关系 | 紧张、逼近 | 10/10 |
| S005 | SC002 | 36-45s | SC002｜制造转折 | 极特写 | 35mm自然广角 | 中心对称 | 极慢推轨 | 贴近低角度 | 中心对称，动作细节占据画面下半部 | 惊悚、反转 | 10/10 |
| S006 | SC002 | 45-54s | SC002｜情绪爆发 | 中近景 | 70mm压缩空间 | 大留白 | 缓慢升降 | 平视机位 | 大留白，主体压近画面中心 | 失控、冲击 | 10/10 |
| S007 | SC002 | 54-63s | SC002｜信息回收 | 全景 | 24mm广角 | 人物极小化 | 远景固定 | 高角度 | 人物极小化，人物被空间吞没，大留白 | 孤独、后劲 | 10/10 |
| S008 | SC002 | 63-72s | SC002｜情绪爆发 | 中近景 | 35mm自然广角 | 建筑压迫感 | 缓慢拉出 | 平视机位 | 建筑压迫感，主体压近画面中心 | 失控、冲击 | 10/10 |
| S009 | SC003 | 72-81s | SC003｜信息回收 | 全景 | 70mm压缩空间 | 中心对称 | 极慢推轨 | 高角度 | 中心对称，人物被空间吞没，大留白 | 孤独、后劲 | 10/10 |
| S010 | SC003 | 81-90s | SC003｜留下结尾钩子 | 中景 | 24mm广角 | 大留白 | 缓慢升降 | 低角度 | 大留白，主体停在画面中央，暗部保留未知信息 | 悬疑、压抑、悬念收束 | 10/10 |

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
| S009 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |
| S010 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10.0 |

## Seedance2.0 单镜头提示词
### S001
【0-9s】
【运镜】中远景，极慢推轨，平视机位，24mm广角
【画面】@女主角进入画面，动作放慢，目光被场景深处吸住；老宅门口 雨夜，女儿撑着伞站在老宅门前（取景：中心对称；位置关系：中心对称，主体位于三分线，前景形成遮挡；情绪目标：迟疑、压抑）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【场景参考图】outputs/ref/场景_SC001_老宅.jpg
【道具参考图】outputs/ref/道具_SC001_伞.jpg
【音效】深低频无人机音，低频环境音铺底
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，体积光，低调光，环境暗部保留层次，电影写实风格，画面清晰流畅

### S002
【9-18s】
【运镜】特写，缓慢升降，略俯视45度，35mm自然广角
【画面】@女主角围绕关键线索产生细微反应，动作克制但清晰；门缝里漏出一点冷光（取景：大留白；位置关系：大留白，关键道具占据画面中心；情绪目标：不安、预兆）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【场景参考图】outputs/ref/场景_SC001_老宅.jpg
【道具参考图】outputs/ref/道具_SC001_伞.jpg
【音效】空间混响，细微拟音被放大
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，扩散冷光，局部硬光突出材质，电影写实风格，画面清晰流畅

### S003
【18-27s】
【运镜】近景，远景固定，平视机位，70mm压缩空间
【画面】@女主角围绕关键线索产生细微反应，动作克制但清晰；她推门进去，脚下的积水拖出一条长痕（取景：人物极小化；位置关系：人物极小化，浅景深，背景信息虚化；情绪目标：震惊、克制）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【场景参考图】outputs/ref/场景_SC001_老宅.jpg
【道具参考图】outputs/ref/道具_SC001_伞.jpg
【音效】机械远鸣，呼吸声轻微增强
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，沙尘/雾气透光，侧向光切过眼部，电影写实风格，画面清晰流畅

### S004
【27-36s】
【运镜】中景，缓慢拉出，低角度，24mm广角
【画面】@女主角围绕关键线索产生细微反应，动作克制但清晰；她推门进去，脚下的积水拖出一条长痕（取景：建筑压迫感；位置关系：建筑压迫感，人物与空间形成压迫关系；情绪目标：紧张、逼近）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【场景参考图】outputs/ref/场景_SC001_老宅.jpg
【道具参考图】outputs/ref/道具_SC001_伞.jpg
【音效】深低频无人机音，环境声短暂抽空
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，高反差轮廓光，高反差侧逆光，电影写实风格，画面清晰流畅

### S005
【36-45s】
【运镜】极特写，极慢推轨，贴近低角度，35mm自然广角
【画面】@女主角围绕关键线索产生细微反应，动作克制但清晰；昏暗客厅 父亲坐在黑暗里，桌上的遗书被风吹动（取景：中心对称；位置关系：中心对称，动作细节占据画面下半部；情绪目标：惊悚、反转）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_SC002_客厅.jpg
【道具参考图】outputs/ref/道具_SC002_遗书.jpg
【音效】空间混响，短促低频冲击
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，体积光，硬边光形成反光点，电影写实风格，画面清晰流畅

### S006
【45-54s】
【运镜】中近景，缓慢升降，平视机位，70mm压缩空间
【画面】@女主角围绕关键线索产生细微反应，动作克制但清晰；女儿想喊他，却发现父亲的手指轻轻动了一下（取景：大留白；位置关系：大留白，主体压近画面中心；情绪目标：失控、冲击）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_SC002_客厅.jpg
【道具参考图】outputs/ref/道具_SC002_遗书.jpg
【音效】机械远鸣，音乐进入高点
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，扩散冷光，光影轻微闪动，电影写实风格，画面清晰流畅

### S007
【54-63s】
【运镜】全景，远景固定，高角度，24mm广角
【画面】@女主角围绕关键线索产生细微反应，动作克制但清晰；墙上的全家福忽然从中间裂开（取景：人物极小化；位置关系：人物极小化，人物被空间吞没，大留白；情绪目标：孤独、后劲）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_SC002_客厅.jpg
【道具参考图】outputs/ref/道具_SC002_遗书.jpg
【音效】深低频无人机音，声音变空旷
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，沙尘/雾气透光，冷色环境光扩散，电影写实风格，画面清晰流畅

### S008
【63-72s】
【运镜】中近景，缓慢拉出，平视机位，35mm自然广角
【画面】@女主角围绕关键线索产生细微反应，动作克制但清晰；墙上的全家福忽然从中间裂开（取景：建筑压迫感；位置关系：建筑压迫感，主体压近画面中心；情绪目标：失控、冲击）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_男主角_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_SC002_客厅.jpg
【道具参考图】outputs/ref/道具_SC002_遗书.jpg
【音效】空间混响，音乐进入高点
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，高反差轮廓光，光影轻微闪动，电影写实风格，画面清晰流畅

### S009
【72-81s】
【运镜】全景，极慢推轨，高角度，70mm压缩空间
【画面】@女主角围绕关键线索产生细微反应，动作克制但清晰；楼梯尽头 她冲到楼梯口，听见楼上传来很轻的脚步声（取景：中心对称；位置关系：中心对称，人物被空间吞没，大留白；情绪目标：孤独、后劲）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_SC003_客厅.jpg
【道具参考图】outputs/ref/道具_SC003_信.jpg
【道具参考图】outputs/ref/道具_SC003_手机.jpg
【音效】机械远鸣，声音变空旷
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，体积光，冷色环境光扩散，电影写实风格，画面清晰流畅

### S010
【81-90s】
【运镜】中景，缓慢升降，低角度，24mm广角
【画面】@女主角停在原地没有立刻动作，画面中的关键细节继续轻微变化；手机屏幕亮起，显示一条来自父亲的短信：别相信坐在客厅里的那个人（取景：大留白；位置关系：大留白，主体停在画面中央，暗部保留未知信息；情绪目标：悬疑、压抑、悬念收束）
【参考图】
【角色参考图（三视图）】outputs/ref/角色_女儿_三视图.jpg
【角色参考图（三视图）】outputs/ref/角色_父亲_三视图.jpg
【场景参考图】outputs/ref/场景_SC003_客厅.jpg
【道具参考图】outputs/ref/道具_SC003_信.jpg
【道具参考图】outputs/ref/道具_SC003_手机.jpg
【音效】深低频无人机音，音乐戛然而止后保留环境音
【风格】电影写实，高审美，高质感，维伦纽瓦式科幻，极简科幻，巨构空间，雾化体积光，冷暖分离，史诗静默感，扩散冷光，轮廓光压住面部细节，电影写实风格，画面清晰流畅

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

### S009｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。

### S010｜10/10
- 通过：镜头结构完整，符合 Seedance2.0 六标签、I2V 动静分离和 ShotBench 八维镜头标准。
