# 离线塔罗直播抽牌

这是一个完全离线运行的塔罗直播小游戏。项目使用静态 HTML 页面、本地 PNG 卡牌资源和本地 JSON 解读库，不需要 API key、云服务、账号登录，也不需要外网连接。

## 功能

- 完整 78 张塔罗牌和牌背图。
- 可切换使用已经烘焙中文牌名的卡牌 PNG。
- 支持单张指引和三张牌阵。
- 抽牌、发牌、翻牌动效。
- 内置离线详细解读引擎，支持常见问题类型：
  - 感情
  - 金钱
  - 事业
  - 工作
  - 健康
  - 朋友
  - 亲人家属
  - 学习
  - 综合指引
- 适合 OBS 浏览器源使用的本地地址工作流。
- 运行时不依赖 OpenAI、Codex、Ollama 或任何外部 API。

## 快速开始

进入项目目录后运行：

```bash
python3 -m http.server 8766 --bind 127.0.0.1
```

然后打开：

```text
http://localhost:8766/app/index.html
```

在 macOS 上，也可以直接双击：

```text
启动塔罗.command
```

使用期间请保持终端窗口打开。关闭终端窗口后，本地服务会停止。

## OBS 使用方式

在 OBS 里添加“浏览器源”，地址填写：

```text
http://localhost:8766/app/index.html
```

这个应用是本地应用。`localhost` 地址只有在本地静态服务运行时才可以访问。

## 项目结构

```text
app/
  index.html                 静态塔罗直播应用
assets/tarot/cards/
  final/                     原始无文字 PNG 卡牌
  named_zh/                  已烘焙中文牌名的 PNG 卡牌
  samples/                   示例卡牌资源
data/
  tarot_cards.json           卡牌元数据
  tarot_reading_library.json 离线解读模板和规则
docs/
  tarot-art-direction.md     卡牌美术方向和提示词记录
scripts/
  generate_labeled_cards.py  重新生成中文牌名卡牌图
```

## 重新生成中文牌名卡牌

如果没有安装 Pillow，先安装：

```bash
python3 -m pip install pillow
```

然后运行：

```bash
python3 scripts/generate_labeled_cards.py
```

脚本会优先使用本机可用的中文字体，并把带中文牌名的 PNG 输出到：

```text
assets/tarot/cards/named_zh/
```

## 隐私说明

这个仓库按公开发布的要求整理过：

- 不包含 API key
- 不包含账号 token
- 不包含后端服务
- 不包含用户数据库
- 不包含遥测统计
- 应用运行时不会请求第三方网络接口

## 开源协议

MIT License。
