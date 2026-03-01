# 常见问题解答 (FAQ)

## 安装问题

### Q: 安装依赖时出现错误怎么办？

A: 请确保您使用的是Python 3.8或更高版本：
```bash
python --version
```

如果版本过低，请升级Python或使用conda创建新环境：
```bash
conda create -n ticket-ocr python=3.10
conda activate ticket-ocr
```

### Q: RapidOCR安装失败怎么办？

A: RapidOCR依赖onnxruntime，如果安装失败，可以尝试：
```bash
pip install onnxruntime
pip install rapidocr_onnxruntime
```

## 使用问题

### Q: 支持哪些图片格式？

A: 目前支持以下格式：
- JPG / JPEG
- PNG
- BMP

### Q: 识别不准确怎么办？

A: 请确保：
1. 图片清晰，分辨率足够高
2. 火车票信息完整显示在图片中
3. 光线均匀，无反光
4. 使用官方购票APP截图效果最佳

### Q: 支持哪些购票平台的截图？

A: 目前主要支持：
- 铁路12306官方APP
- 携程旅行
- 去哪儿旅行
- 美团火车票

其他平台的截图可能需要调整识别逻辑。

### Q: 支持哪些车次类型？

A: 支持所有类型：
- G - 高铁
- D - 动车
- C - 城际
- Z - 直达
- T - 特快
- K - 快速
- L - 临客

### Q: 为什么有的城市识别不出来？

A: 项目内置了100+常见城市，如果您的城市不在列表中，可以在 `src/info_parser.py` 的 `city_list` 中添加。

## 输出问题

### Q: 生成的HTML文件在哪里？

A: 默认输出到 `output/ticket_order.html`，您也可以使用 `-o` 参数指定输出路径：
```bash
python src/main.py photo/ticket.jpg -o my_output.html
```

### Q: 可以自定义HTML模板吗？

A: 可以！修改 `templates/ticket_template.html` 文件即可自定义样式。

### Q: 字体太小/太大怎么办？

A: 修改 `templates/ticket_template.html` 中的CSS样式，调整 `font-size` 属性。

## 其他问题

### Q: 可以批量处理多张图片吗？

A: 目前不支持，计划在未来版本中添加。

### Q: 可以在手机上使用吗？

A: 目前是命令行工具，计划在未来添加Web界面版本。

### Q: 有API接口吗？

A: 目前没有，但您可以基于现有代码自行开发。

---

如果您的问题没有在这里找到答案，欢迎提交 [Issue](https://github.com/yourusername/ticket-ocr/issues)！
