# AI电影提示词导演系统

把用户输入的剧本转化为可直接用于 `Seedance2.0 / 即梦` 的电影级视频提示词。

## 能力

- 剧本拆解
- 长剧本自动拆场
- 具体空间识别：支持门口、楼梯尽头、老宅客厅等细分场景
- 多场景参考图：每个场次独立生成场景参考图
- 场次级道具参考图：每场只引用本场关键道具
- 角色场次出场管理：镜头只引用当前场次人物
- 主动人物识别：区分执行动作的人物和短信/对白/道具中被提及的人物
- 导演分镜
- 摄影镜头设计
- 美术/灯光/色彩设定
- 导演风格库（可选）
- 连续性检查
- Seedance2.0 六标签提示词输出
- 真实大模型逐镜头优化（可选）
- 真实大模型完整分镜 JSON 生成（可选）
- 低分镜头自动返工（可选）
- 质量检查报告




## 安装

```powershell
cd d:/01workspace/02美学设计/ai-film-prompt-director
pip install -e .
```

## 使用

从文本文件生成：

```powershell
python -m film_prompt_director.cli generate .\examples\script.txt --output .\outputs\seedance_prompts.md --duration 60 --shot-count 8 --style "电影写实，冷峻悬疑，高质感"
```

同时输出 Markdown 和 JSON：

```powershell
python -m film_prompt_director.cli generate .\examples\script.txt --output .\outputs\seedance_prompts --duration 60 --shot-count 8 --format both
```

指定导演风格库：

```powershell
python -m film_prompt_director.cli generate .\examples\script.txt --output .\outputs\seedance_prompts_v8 --format both --director-style villeneuve_sci_fi
```

长剧本会自动拆场：优先识别空行或“第X场”，否则按句子数量自动分组。输出中会增加“场次拆解”表，并在每个镜头上标注 `SC001 / SC002` 等场次编号。每个场次会识别具体空间，如门口、楼梯尽头、老宅客厅，并生成独立场景参考图，例如 `outputs/ref/场景_SC001_老宅门口.jpg`，对应场次内的镜头只引用自己的场景图；道具也按场次生成，例如 `outputs/ref/道具_SC002_遗书.jpg`，避免跨场误引用。角色参考图会按场次收敛，动作主体会优先匹配镜头片段中的明确人物或代词，并过滤“短信来自父亲”这类仅被提及的人物；动作句会按进入、观察、触碰、信号、揭示、追逃、反应、钩子等类型生成。同一场多镜头会自动分配建立、推进、反应、留钩节拍，减少模板重复。

可选风格：

- `cold_suspense`：冷峻悬疑
- `wong_kar_wai`：王家卫式情绪
- `villeneuve_sci_fi`：维伦纽瓦式科幻
- `nolan_high_concept`：诺兰式高概念
- `hou_hsiao_hsien`：侯孝贤式静观

直接输入一句剧本：

```powershell
python -m film_prompt_director.cli generate-text "她推开门，看见父亲坐在黑暗里，桌上的遗书被风吹动。" --output .\outputs\demo.md --shot-count 6
```

> 如果本机已把 Python Scripts 目录加入 PATH，也可以把 `python -m film_prompt_director.cli` 替换成 `film-director`。

## 输出结构

1. 项目视觉圣经
2. 多 Agent 分析
3. 场次拆解
4. 角色/场景/道具参考图生成清单
5. 参考图正向/负向提示词
6. 分镜总表
7. ShotBench 八维镜头评分
8. Seedance2.0 单镜头提示词
9. 连续性检查
10. 质量检查报告
11. JSON 结构化数据

## 当前版本说明

当前默认使用本地规则模板完成结构化生成，不依赖外部 LLM。启用 `--provider openai` 后，真实大模型会参与多 Agent 补充分析，并逐镜头优化 ACTION / EMOTION / SOUND / STYLE，再回填到 Seedance2.0 六标签提示词中。


如需启用真实大模型，可使用 OpenAI-compatible 接口：

```powershell
$env:OPENAI_API_KEY="你的 API Key"
$env:OPENAI_BASE_URL="https://api.openai.com/v1"
$env:OPENAI_MODEL="gpt-4o-mini"
python -m film_prompt_director.cli generate .\examples\script.txt --output .\outputs\llm_demo --format both --provider openai
```

也可以直接传参：

```powershell
python -m film_prompt_director.cli generate .\examples\script.txt --provider openai --api-key "你的 API Key" --base-url "https://api.openai.com/v1" --model "gpt-4o-mini"
```

让大模型直接生成完整分镜 JSON，再由本地校验器转成 Seedance2.0 提示词：

```powershell
python -m film_prompt_director.cli generate .\examples\script.txt --output .\outputs\llm_shots --format both --provider openai --remote-shot-json
```

启用低分镜头自动返工：

```powershell
python -m film_prompt_director.cli generate .\examples\script.txt --output .\outputs\llm_rewrite --format both --provider openai --remote-shot-json --max-rewrites 2
```



