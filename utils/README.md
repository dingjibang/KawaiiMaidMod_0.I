# CDDA JSON 配置迁移工具

本目录包含两个用于《大灾变：劫后余生》(Cataclysm: Dark Days Ahead) Mod 配置迁移的 Python 脚本。

## 1. `upgrade_json.py` - 字段升级转换

### 作用
将旧版 Mod 的 `items.json` 等配置文件转换为新版格式，支持字段类型转换、单位追加、嵌套展开等。

### 主要功能
- **数字加单位**：`price`/`volume`/`weight` 等自动变为 `"120 USD"` / `"100 ml"` 等
- **类型转换**：旧 `type`（如 `ARMOR`、`GUN`、`TOOL`）统一转为 `"ITEM"`，并插入 `subtypes`
- **字段重命名**：`ident` → `id`，条件重命名如 `ammo: "battery"` → `tool_ammo`
- **嵌套展开**：`armor_data`、`relic_data` 内容提升到根级
- **字段清理**：移除 `environmental_protection`、过滤 `flags`/`weapon_category` 中的特定值
- **自动追加子类型**：根据 `power_draw`/`relic_data` 等自动添加 `"TOOL"`/`"ARTIFACT"` 到 `subtypes`

### 使用方式
1. 修改脚本顶部的配置区（`INPUT_FILES`、各种映射表）
2. 修改`main`区域`files`代码，然后运行。
3. 脚本直接覆盖原文件，**请提前备份**

---

## 2. `translate.py` - 翻译提取与回写

### 作用
从 JSON 配置中提取 `name` 和 `description` 字段，生成待翻译文件；翻译完成后将译文写回原文件。

### 主要功能
- **提取模式**：扫描所有源文件，生成 `translate.json.prepare`，键名格式为 `{物品id}_{字段}`
- **处理对象 name**：若 `name` 为对象（含 `str`/`str_pl`），分别提取为 `_name_str` / `_name_str_pl`
- **回写模式**：读取翻译好的 `translate.json`，自动匹配并覆写源文件对应字段

### 使用方式
1. 修改 `INPUT_FILES` 列表指定要处理的文件
2. **提取**：运行 `python translate.py`（默认执行提取）
3. 将生成的 `translate.json.prepare` 翻译，丢给AI什么的就行。
4. **回写**：注释掉 `extract_translatable()`，启用 `apply_translations()`，再次运行


### AI翻译的prompt
```
帮我翻译这个json，这是个CDDA(大灾变)的某个kawaii mod，年久失修我正在翻新，原文字符串资源都是日语，现在翻译成简体中文。
翻译要求：
- 这是个偏向二次元萌萌的、偶尔有些刻板印象的卡哇伊mod，翻译的文字首先要求和原文一致，其次可以萌萌但有的地方（如死神镰刀）就很帅的翻译出来，注意不要添油加醋。
- 如果出现某种奇怪的缩写（如A&M強化ガラス），就直接翻译成A&M强化玻璃，不要去猜“A&M”是什么然后给出奇怪的解释。直接输出即可。
- 有些字符串可能带有`[kawaii]`这种后缀（或者前缀），这个是道具名称，方便搜索使用的，必须保留，仍然叫`[kawaii]`。
- 如果出现某种类似标记语言的文字（一定是尖括号开头结尾的，类似XML/HTML标签），要保留这个标记语言，并且不能翻译标记语言里的tag name，如`ブーツ<color_light_red>+</color>`翻译成`鞋子<color_light_red>+</color>`
- 合理利用你的“注意力”机制，翻译全文的文字不能有割裂，比如这一条某个名词翻译成了A，下一条却翻译成了B，接下来我可能还和你进行二三轮对话，后续的翻译也要沿用前面的翻译风格和文字。
- 返回json
- 不要在思考过程中列举出全部需要翻译的内容，这会大量消耗我的token，一定要思考的话，只提取关键的翻译文字。
```

- 使用DeepSeekV4Pro翻译
---

## 注意事项
- 所有脚本均**直接覆盖源文件**，使用前务必备份
- 配置文件路径和规则集中在脚本顶部的配置区，按需修改即可
- 需 Python 3.6+，仅依赖标准库

## AI真是太好用了.jpg