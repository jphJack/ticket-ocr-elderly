# 贡献指南

感谢您考虑为本项目做出贡献！🎉

## 如何贡献

### 报告Bug

如果您发现了Bug，请创建一个Issue，包含以下信息：

- 详细的Bug描述
- 复现步骤
- 期望行为
- 实际行为
- 截图（如果适用）
- 您的环境信息（操作系统、Python版本等）

### 提出新功能

如果您有新功能的想法，请创建一个Issue，描述：

- 功能描述
- 使用场景
- 可能的实现方式

### 提交代码

1. **Fork 仓库**

   点击右上角的 Fork 按钮

2. **克隆您的Fork**

   ```bash
   git clone https://github.com/your-username/ticket-ocr.git
   cd ticket-ocr
   ```

3. **创建分支**

   ```bash
   git checkout -b feature/your-feature-name
   ```

4. **安装开发依赖**

   ```bash
   pip install -r requirements.txt
   ```

5. **进行更改**

   - 编写代码
   - 添加测试（如果适用）
   - 更新文档

6. **提交更改**

   ```bash
   git add .
   git commit -m "feat: 添加某某功能"
   ```

   提交信息格式：
   - `feat:` 新功能
   - `fix:` Bug修复
   - `docs:` 文档更新
   - `style:` 代码格式调整
   - `refactor:` 代码重构
   - `test:` 测试相关

7. **推送到您的Fork**

   ```bash
   git push origin feature/your-feature-name
   ```

8. **创建Pull Request**

   在GitHub上创建Pull Request，描述您的更改

## 代码规范

- 使用Python 3.8+语法
- 遵循PEP 8代码风格
- 添加适当的注释
- 保持代码简洁易读

## 项目结构

```
src/
├── ocr_recognizer.py    # OCR识别模块
├── info_parser.py       # 信息解析模块
├── html_generator.py    # HTML生成模块
└── main.py              # 主程序入口
```

## 需要帮助？

如果您有任何问题，可以：

- 创建Issue
- 查看现有Issues
- 阅读README.md

再次感谢您的贡献！❤️
