# 豆包图片生成配置指南

本文档说明如何配置 Doubao API Key 以使用 doubao-image skill。

---

## 一、获取 API Key

### 步骤 1：注册火山引擎

1. 访问 [火山引擎官网](https://console.volcengine.com/ark)
2. 注册账号（手机号或邮箱）
3. 完成实名认证

### 步骤 2：创建 API Key

1. 登录后进入 [火山引擎控制台](https://console.volcengine.com/ark)
2. 点击左侧「API Key 管理」
3. 点击「创建新的 API Key」
4. 复制生成的 API Key（格式如：`72585cd7-423e-4b62-95de-94bedc79bded`）

### 步骤 3：领取免费额度

豆包提供 200 张免费图片额度，足够测试使用。

---

## 二、配置 API Key

有三种配置方式，按推荐顺序：

### 方式 1：配置文件（推荐）✅

**优点**：一次配置，永久有效

1. 在 skill 目录下创建 `config.json` 文件：
   ```bash
   # Windows 路径
   C:\Users\你的用户名\.claude\skills\doubao-image\config.json
   ```

2. 填入 API Key：
   ```json
   {
     "api_key": "你的API_KEY",
     "note": "从火山引擎控制台获取"
   }
   ```

3. 保存文件

### 方式 2：环境变量（临时）

**优点**：不影响其他终端会话

**PowerShell**：
```powershell
$env:ARK_API_KEY = "你的API_KEY"
```

**CMD**：
```cmd
set ARK_API_KEY=你的API_KEY
```

**Linux/Mac**：
```bash
export ARK_API_KEY="你的API_KEY"
```

### 方式 3：命令行参数（一次性）

直接在使用时传入：
```bash
python scripts/generate_image.py "提示词" --api-key "你的API_KEY"
```

---

## 三、测试配置

配置完成后，测试是否成功：

在 Claude Code 中输入：
```
使用doubao-image生成图片：一只可爱的猫咪
```

如果成功，会返回：
```
图片已生成：doubao_2K_20260119210000_猫咪.png
保存路径：C:\Users\你的用户名\图片.png
```

---

## 四、常见问题

### Q1：提示 "API Key 无效"

**A**：检查以下几点：
1. API Key 是否完整复制（没有多余空格）
2. API Key 是否已激活
3. 账户是否有可用额度

### Q2：提示 "No module named 'openai'"

**A**：需要安装依赖：
```bash
pip install openai
```

### Q3：生成速度慢

**A**：正常情况，豆包生图需要 10-15 秒。

### Q4：图片有水印

**A**：在提示词中添加 `--no-watermark` 参数：
```
使用doubao-image生成图片：猫咪 --no-watermark
```

---

## 五、API 使用说明

### 免费额度

- **数量**：200 张图片
- **有效期**：长期有效
- **适用模型**：doubao-seedream-4-0-250828

### 超出免费额度后

如需更多额度，可以：
1. 购买按量付费套餐
2. 或切换到其他生图方式（手动、免费图库等）

---

## 六、安全建议

⚠️ **重要**：
1. **不要**将包含真实 API Key 的 `config.json` 提交到 Git
2. **不要**在公开场合分享 API Key
3. **定期**更换 API Key
4. **使用** `.gitignore` 忽略 `config.json`

---

## 七、配置示例

### 完整的 config.json

```json
{
  "api_key": "72585cd7-423e-4b62-95de-94bedc79bded",
  "note": "从 https://console.volcengine.com/ark 获取"
}
```

### 完整的 .gitignore

```
# Ignore actual API key configuration
config.json

# Keep example file
!config.example.json
```

---

## 八、相关链接

- [火山引擎控制台](https://console.volcengine.com/ark)
- [豆包 SeedDream 文档](https://www.volcengine.com/docs/83413)
- [GitHub Issues](https://github.com/wangdalan273/xiaohongshu-auto-generator/issues)

---

**有问题？** 在 GitHub 提 Issue 或在公众号「AI淇橦学」留言。
