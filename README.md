# 小红书自动生成器 - Claude Code Skills

> 用 Claude Code 自动将公众号文章改写成小红书格式，支持手动/自动生图

## 效果对比

| 方式 | 时间 | 操作 |
|------|------|------|
| 手动改写 | 1小时 | 改写文案 → 写提示词 → 复制到豆包 → 下载图片 → 插入文章 |
| **自动生成** | **5分钟** | **输入一条命令，全自动完成** |

**效率提升：10倍以上**

---

## 两个 Skills

### 1. xiaohongshu（手动生图版）

自动改写文案 + 自动生成配图提示词，需要手动复制到豆包/即梦生图。

**适用场景**：
- 偶尔使用
- 不想配置 API
- 对图片生成有定制需求

**使用方法**：
```
/xiaohongshu @文章名.md
```

**输出**：
```
07小红书/YYYYMMDD_标题/
├── 01-小红书文案.md
├── 02-配图提示词.md
└── 03-发布检查清单.md
```

---

### 2. xiaohongshu-auto（自动生图版）

全自动版本：自动改写文案 + 自动生成配图提示词 + 自动调用 doubao-image 生成图片。

**适用场景**：
- 高频使用
- 追求效率
- 已配置 doubao-image skill

**依赖**：
- [doubao-image skill](./doubao-image)（已包含在本仓库中）

**使用方法**：
```
/xiaohongshu-auto @文章名.md
```

**输出**：
```
07小红书/YYYYMMDD_标题/
├── 01-小红书文案.md
├── 02-配图提示词.md
├── 03-发布检查清单.md
└── images/
    ├── 封面图.png
    ├── 内容图1.png
    └── 内容图2.png
```

---

## 安装步骤

### 步骤 1：下载 Skills

**方式 1：直接下载**
1. 下载本仓库所有文件夹
2. 复制到 `C:\Users\你的用户名\.claude\skills\` 目录

**方式 2：Git Clone**
```bash
cd C:\Users\你的用户名\.claude\skills
git clone https://github.com/wangdalan273/xiaohongshu-auto-generator.git temp
mv temp/xiaohongshu-publisher .
mv temp/xiaohongshuzidong .
mv temp/doubao-image .
rm -rf temp
```

### 步骤 2：重命名（可选）

如果想用更简洁的触发词，可以重命名文件夹：
- `xiaohongshu-publisher` → `xiaohongshu`
- `xiaohongshuzidong` → `xiaohongshu-auto`

### 步骤 3：配置保存路径（可选）

编辑 `SKILL.md`，修改保存路径：
```yaml
description: ...保存到 你的路径/文章名/ 文件夹。
```

### 步骤 4：配置 doubao-image（仅 xiaohongshu-auto 需要）

如果使用自动生图版本，需要配置 doubao-image skill。

**详细配置步骤**：查看 [doubao-image 配置指南](./doubao-image/CONFIGURATION.md)

**快速配置**：
1. 注册火山引擎：https://console.volcengine.com/ark
2. 创建 API Key
3. 在 `doubao-image` 目录下创建 `config.json`：
   ```json
   {
     "api_key": "你的API_KEY"
   }
   ```

**免费额度**：豆包提供 200 张免费图片，足够测试使用。

---

## 使用示例

### 示例 1：基本使用

```bash
# 进入你的文章目录
cd D:\你的公众号路径\01内容创作

# 运行 skill
/xiaohongshu @20260113_我的文章.md
```

### 示例 2：自动生图

```bash
# 进入你的文章目录
cd D:\你的公众号路径\01内容创作

# 运行自动生图版本
/xiaohongshu-auto @20260113_我的文章.md
```

---

## 小红书平台规则

Skills 已内置以下规则：
- **标题限制**：最多 20 个字（含标点符号）
- **正文限制**：最多 1000 字（含标点符号和空格）
- **图片比例**：推荐 3:4 竖版（1242 x 1660 像素）

---

## 常见问题

### Q1：生成的图片上有颜色代码（#E8F5E9）？

**A**：这是 AI 生图工具的常见问题。提示词中避免使用 hex 颜色代码，改用描述性词语（浅绿、深灰等）。

本项目的 Skills 已经优化，会自动使用描述性词语。

### Q2：Windows 下提示编码错误？

**A**：确保保存路径中没有 emoji 或特殊字符。

例如：
- ✅ `D:\公众号\07小红书\文章\`
- ❌ `D:\公众号\07小红书🏠\文章\`

### Q3：如何自定义配图风格？

**A**：编辑 `references/image-standards.md`，修改风格描述。

### Q4：doubao-image 提示 API Key 无效？

**A**：请检查：
1. API Key 是否完整复制
2. 是否已激活火山引擎账号
3. 是否有可用额度

详细说明：[doubao-image 配置指南](./doubao-image/CONFIGURATION.md)

### Q5：不想配置 API Key 怎么办？

**A**：使用 `xiaohongshu`（手动生图版），只生成提示词，手动复制到豆包/即梦生图。

---

## 技术架构

### Progressive Disclosure 设计

Claude Code Skills 采用「渐进式披露」设计：

1. **Metadata 层**（始终加载）：技能名称和描述
2. **Body 层**（触发时加载）：使用说明和工作流程
3. **Resources 层**（按需加载）：参考资料、模板、检查清单

### 文件结构

```
xiaohongshu-auto-generator/
├── xiaohongshu-publisher/       # 手动生图版 skill
│   ├── SKILL.md                 # Skill 主文件
│   └── references/
│       ├── content-templates.md # 文案模板
│       ├── image-standards.md   # 配图标准
│       └── checklist-template.md# 检查清单模板
├── xiaohongshuzidong/           # 自动生图版 skill
│   ├── SKILL.md                 # Skill 主文件
│   └── references/
│       └── ...（同上）
└── doubao-image/                # 豆包生图 skill
    ├── SKILL.md                 # Skill 主文件
    ├── CONFIGURATION.md         # 配置指南
    ├── config.example.json      # 配置示例
    └── scripts/
        └── generate_image.py    # 生图脚本
```

---

## 开发背景

这两个 Skills 是我为解决自己的痛点而开发的：

- **痛点**：公众号文章要发小红书，手动改写太慢
- **目标**：自动化改写 + 自动生图
- **结果**：效率提升 10 倍

完整开发过程记录：
[从手动到自动：我把小红书内容生成效率提升了10倍](https://mp.weixin.qq.com/s/xxx)

---

## 贡献

欢迎提交 Issue 和 Pull Request！

### 可以贡献的方向

1. 支持更多平台（抖音、知乎、B站等）
2. 优化配图风格
3. 增加文案模板
4. 改进错误处理

---

## 许可证

MIT License

---

## 关于作者

**AI淇橦学**

- 公众号：[AI淇橦学](https://mp.weixin.qq.com/s/xxx)
- GitHub：[wangdalan273](https://github.com/wangdalan273)
- 邮箱：你的邮箱

专注于 AI 工具使用经验分享，帮你从工具使用者进化为工具创造者。

---

**关注公众号「AI淇橦学」**，回复「**小红书skill**」获取详细安装教程。

从工具到助手，不只是换个软件，更是思维方式的升级。
