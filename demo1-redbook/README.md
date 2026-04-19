# CrewAI 小红书爆款文案专家

这是一个基于 `CrewAI` 的最小可运行 Demo，用来生成适合小红书场景的爆款内容方案，包括：

- 爆款选题方向
- 标题候选
- 正文脚本
- 封面文案
- 标签建议
- 发布优化建议

## 1. 安装依赖

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 2. 配置环境变量

程序会优先从全局环境读取：

```bash
ANTHROPIC_API_KEY
ANTHROPIC_BASE_URL
ANTHROPIC_MODEL
```

当前环境已经可以直接复用系统级变量，不需要在项目里重复保存密钥。项目内已经提供了一个不含密钥的 `.env`，只固定默认模型为 `MiniMax-M2.7`。

如果你希望只在项目内覆盖，也可以复制 `.env.example` 为 `.env`：

```bash
ANTHROPIC_API_KEY=your_api_key
ANTHROPIC_BASE_URL=https://api.minimax.io/anthropic
ANTHROPIC_MODEL=MiniMax-M2.7
```

当前项目按 Anthropic 风格变量配置 MiniMax：

- `ANTHROPIC_API_KEY`
- `ANTHROPIC_BASE_URL=https://api.minimax.io/anthropic`
- `ANTHROPIC_MODEL=MiniMax-M2.7`

代码里显式使用 `CrewAI` 的 Anthropic provider 去调用 MiniMax 的 Anthropic 兼容接口。如果没有显式配置模型名，程序默认使用 `MiniMax-M2.7`。

模型配置已从主入口拆到 `config.py`，`main.py` 只负责参数解析和任务执行。运行时目录初始化放在 `bootstrap.py`，会把 CrewAI 的本地数据和临时文件落到项目内，避免写系统目录时报权限错误。

## 3. 运行

```bash
python main.py ^
  --product "抗糖饮冲剂" ^
  --audience "25-35岁一二线城市女性白领，关注皮肤状态和轻养生" ^
  --selling-points "0糖低卡,独立包装,携带方便,成分干净" ^
  --tone "真诚、种草、轻专业" ^
  --goal "提升笔记收藏和私信咨询"
```

## 4. 输出内容

程序会输出一份结构化 Markdown，默认包含：

- 用户洞察
- 选题策略
- 10 个标题
- 1 篇爆款正文
- 封面文案
- 互动引导语
- 话题标签
- 发布时间与发布建议
