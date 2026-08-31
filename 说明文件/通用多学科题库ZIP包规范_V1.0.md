# 通用多学科题库 ZIP 包规范 V1.0

> 适用范围：数学、物理、化学、英语、语文及后续其他学科。  
> 适用对象：题库整理人员、题库生成工具、HTML／PWA 学习应用、题库发布和版本维护人员。  
> 当前版本：V1.0（2026-07-30）。  
> 规范定位：本文件只统一定义“网页正式运行题库 ZIP 包”的结构、身份、版本、资源、校验、更新和跨学科扩展规则；题目提取、OCR、截图、双源匹配和学习记录同步仍分别遵循对应专项规范。

---

## 0. 规范结论

统一采用以下原则：

```text
一个物理题库包
=
一个 ZIP 文件
=
一个 package_id
=
一个可独立导入、校验、缓存、更新和卸载的最小发布单元
```

同时允许：

```text
一个逻辑题库 library_id
=
一个或多个物理题库包 package_id
```

例如：

```text
2026上海高考核心词汇（逻辑题库）
├─ A—F词汇包.zip
├─ G—L词汇包.zip
├─ M—R词汇包.zip
└─ S—Z词汇包.zip
```

学生主要选择逻辑题库和库内范围；网页后台按需加载对应 ZIP 包。

### 0.1 必须统一的底层结构

所有正式题库包均以以下结构为基础：

```text
<题库包>.zip
├─ manifest.json           必须
├─ questions.json          必须
├─ entities.json           可选
├─ relations.json          可选
├─ migration.json          可选
├─ checksums.json          推荐
└─ assets/                 有资源时必须
```

### 0.2 统一规则与学科差异的关系

统一的是：

- ZIP 包身份；
- 文件结构；
- `manifest.json`；
- `questions.json` 公共字段；
- 资源路径；
- 版本和更新；
- 校验和拒绝规则；
- 按需加载；
- 学习记录与题库分离。

允许不同的是：

- 学科 `subject_id`；
- 学习板块 `module_id`；
- 题型；
- 父级资源类型；
- 作答组件；
- 判分规则；
- 学科扩展字段；
- 包的合理拆分方式。

---

# 1. 核心术语

## 1.1 逻辑题库 `library_id`

逻辑题库是用户看到和选择的完整学习资源，例如：

```text
上海高中数学必修一
2026上海高考核心词汇
高中英语时态专项
高一阅读训练第一册
高中物理必修一
个人英语错题本
```

一个逻辑题库可以由一个或多个 ZIP 包组成。

逻辑题库不作为 ZIP 去重身份，不能替代 `package_id`。

---

## 1.2 物理题库包 `package_id`

物理题库包是实际 ZIP 文件对应的最小发布单元。

要求：

- 一个 ZIP 只能有一个 `package_id`；
- 一个 `package_id` 只能表示一个稳定题库包身份；
- ZIP 文件名、所在目录、下载路径都不能替代 `package_id`；
- 同一题库包改名或移动路径后，仍视为同一个包；
- 同一个包的新版本继续使用原 `package_id`。

---

## 1.3 库内范围 `section_id`

库内范围用于对一个包或逻辑题库继续细分，例如：

```text
数学章节下的小节
英语教材 Unit
词汇 A—F 或第1—500词
语法知识点
阅读训练组
物理实验专题
语文课文或文体
```

`section_id` 是筛选字段，不是 ZIP 包身份。

---

## 1.4 父级资源实体 `entity_id`

有些题目不能只保存为扁平单题，需要共用父级资源。

典型实体：

```text
lexeme       英语单词词条
passage      阅读、完形、语文阅读文章
material     综合材料、图表材料
experiment   物理或化学实验材料
text         课文、古文、诗歌
conclusion   数学二级结论或学科结论
```

父级实体保存在 `entities.json`，题目通过 `parent_entity_id` 引用。

---

## 1.5 学习记录

学习记录不是题库内容。

以下内容禁止写入正式题库 ZIP：

- 学生作答历史；
- 当前掌握状态；
- 今日完成；
- 错题复习次数；
- 线下默写结果；
- 设备信息；
- 学习者身份；
- 学习统计。

这些数据应保存在 IndexedDB 和独立学习记录 JSON 中。

个人错题题面可以形成独立的“个人错题本 ZIP”，但作答事件仍不写入错题 ZIP。

---

# 2. 题库包类型

## 2.1 正式题库包

```json
{
  "package_type": "standard_question_bank"
}
```

用于：

- 教材章节题库；
- 专项训练题库；
- 词汇库；
- 语法库；
- 阅读库；
- 完形或语篇填空库；
- 真题库；
- 教师整理题库；
- 合法公开的扩展题库。

---

## 2.2 个人错题本包

```json
{
  "package_type": "personal_error_book"
}
```

用于：

- 扫描或拍照录入的线下错题；
- 不存在于正式题库中的个人题目；
- 个人错题图片及答案图片；
- 个人错题跨设备备份和迁移。

个人错题本必须包含 `profile_id`，不同学习者之间禁止普通导入合并。

---

## 2.3 当前不建议作为正式题库包的内容

以下内容应作为制作源，而不是网页正式运行包：

```text
PDF
Word
Excel
CSV
SQLite
单独图片文件夹
OCR中间结果
待清洗文本
```

统一流程为：

```text
PDF／Word／图片／Excel／CSV
→ 整理和复核
→ JSON结构化
→ ZIP正式发布
```

---

# 3. 标准 ZIP 目录结构

## 3.1 最小结构

纯结构化题库可以只有：

```text
PKG_xxx.zip
├─ manifest.json
└─ questions.json
```

`questions.json` 中必须至少有一道有效题目。

---

## 3.2 完整结构

```text
PKG_xxx.zip
├─ manifest.json
├─ questions.json
├─ entities.json
├─ relations.json
├─ migration.json
├─ checksums.json
└─ assets/
   ├─ questions/
   │  └─ <question_id>/
   │     ├─ question.webp
   │     ├─ question_02.webp
   │     ├─ answer.webp
   │     └─ audio.mp3
   ├─ entities/
   │  └─ <entity_id>/
   │     ├─ passage.webp
   │     ├─ diagram.svg
   │     └─ audio.mp3
   └─ shared/
      └─ <shared_asset_id>/
         └─ resource.webp
```

---

## 3.3 根目录规则

ZIP 解压后的第一层必须直接出现：

```text
manifest.json
questions.json
```

不得额外套一层无意义目录，例如：

```text
错误：
某某题库/
└─ manifest.json

正确：
manifest.json
```

为兼容已经发布的旧包，HTML 导入器可以兼容以下旧路径：

```text
data/questions.json
```

但所有新生成的统一规范题库，推荐输出：

```text
questions.json
```

---

## 3.4 内部文件名规则

ZIP 内部路径应使用：

- 稳定 ID；
- 英文字母、数字、下划线和短横线；
- `/` 作为目录分隔符；
- 小写扩展名。

推荐：

```text
assets/questions/Q_MATH_B1_C02_0001/question.webp
```

不推荐：

```text
assets/第二章/第1题最终修正版（2）.jpg
```

ZIP 外部显示文件名可以包含中文，内部路径不建议依赖中文名称。

禁止：

```text
../
绝对路径
盘符
反斜杠路径
仅大小写不同的重复文件名
```

---

# 4. `manifest.json` 统一规则

## 4.1 必填字段

```json
{
  "package_schema_version": "1.0",
  "package_type": "standard_question_bank",

  "app_id": "general_learning_question_bank",
  "subject_id": "math",
  "module_id": "chapter_practice",

  "library_id": "MATH_SH_B1",
  "library_name": "上海高中数学必修一",

  "package_id": "PKG_MATH_SH_B1_C02",
  "package_name": "第2章 等式与不等式",
  "package_version": "1.0.0",

  "question_schema_version": "1.2",
  "entity_schema_version": "1.0",

  "question_count": 135,
  "entity_count": 0,
  "asset_count": 270,

  "created_at": "2026-07-30T20:00:00+08:00",
  "updated_at": "2026-07-30T20:00:00+08:00",

  "minimum_html_version": "3.0.0",
  "load_mode": "on_demand",
  "status": "published"
}
```

---

## 4.2 推荐字段

```json
{
  "curriculum_id": "shanghai_2020",
  "region_scope": ["shanghai"],
  "grade_scope": ["grade10"],
  "semester_scope": ["semester1"],

  "book_id": "MATH_B1",
  "chapter_id": "T_MATH_B1_C02",
  "chapter_name": "第2章 等式与不等式",

  "section_scheme": "chapter_section",
  "section_ids": [
    "T_MATH_B1_C02_S01",
    "T_MATH_B1_C02_S02"
  ],

  "content_language": "zh-CN",
  "source_summary": "题目版建立题面，解析版匹配答案",
  "content_status_summary": {
    "verified": 120,
    "needs_review": 15
  },

  "data_files": [
    {
      "role": "questions",
      "path": "questions.json",
      "required": true,
      "count": 135
    },
    {
      "role": "entities",
      "path": "entities.json",
      "required": false,
      "count": 0
    }
  ]
}
```

---

## 4.3 个人错题本附加必填字段

```json
{
  "package_type": "personal_error_book",
  "profile_id": "STUDENT_001",
  "profile_name": "学生",
  "privacy_scope": "personal"
}
```

不同 `profile_id` 的个人错题本禁止普通导入。

---

## 4.4 字段含义

| 字段 | 含义 |
|---|---|
| `package_schema_version` | ZIP 包封装与 manifest 结构版本 |
| `package_type` | 正式题库包或个人错题本包 |
| `app_id` | 应用体系身份 |
| `subject_id` | 学科身份 |
| `module_id` | 学科内学习板块 |
| `library_id` | 用户看到的逻辑题库 |
| `package_id` | ZIP 包永久身份 |
| `package_version` | 当前 ZIP 包内容版本 |
| `question_schema_version` | 单题数据结构版本 |
| `entity_schema_version` | 父级资源实体结构版本 |
| `minimum_html_version` | 最低可读取 HTML 版本 |
| `load_mode` | 默认使用 `on_demand` |
| `status` | `draft`、`published`、`retired` |

---

## 4.5 旧数学包兼容

现有数学题库可能使用：

```json
{
  "schema_version": "1.1"
}
```

统一导入器处理规则：

```text
若没有 package_schema_version：
→ 按旧包兼容模式读取

若没有 question_schema_version：
→ 将 manifest.schema_version 解释为 question_schema_version
```

现有数学题库不要求立即重新打包。

所有新包应使用明确分离的：

```text
package_schema_version
question_schema_version
entity_schema_version
```

---

# 5. `questions.json` 统一规则

## 5.1 顶层结构

```json
{
  "schema_version": "1.2",
  "package_id": "PKG_MATH_SH_B1_C02",
  "subject_id": "math",
  "questions": []
}
```

要求：

- `questions` 必须为数组；
- 正式题库包至少有一道有效题目；
- `package_id` 必须与 `manifest.json` 一致；
- `subject_id` 必须与 `manifest.json` 一致；
- 同一包内 `question_id` 不得重复。

---

## 5.2 单题公共字段

```json
{
  "question_id": "Q_MATH_B1_C02_0035",
  "question_version": "1.2",
  "is_active": true,

  "subject_id": "math",
  "module_id": "chapter_practice",
  "library_id": "MATH_SH_B1",
  "package_id": "PKG_MATH_SH_B1_C02",
  "section_ids": ["T_MATH_B1_C02_S03"],

  "parent_entity_id": null,

  "primary_knowledge_id": "KP_MATH_B1_C02_04",
  "secondary_knowledge_ids": [],
  "prerequisite_knowledge_ids": [],
  "method_ids": [],
  "error_ids": [],

  "question_type": "solution",
  "difficulty": 2,

  "display_mode": "full_question_images",
  "response_mode": "paper",
  "scoring_mode": "self_assessment",

  "question_text": "请根据下方完整原题截图作答。",
  "options": [],
  "blanks": [],
  "standard_answer": "见答案解析图片",
  "analysis": "",

  "content_config": {},
  "response_config": {},
  "answer_config": {},
  "extensions": {},

  "content_status": "verified",
  "review_flags": [],

  "source_id": "SRC_MATH_B1_L06",
  "source_type": "original",
  "source_file_name": "第06讲原卷版.docx",
  "source_printed_page": 18,
  "source_question_no": "例4",

  "assets": []
}
```

---

## 5.3 必须稳定的字段

以下字段一经正式发布，不得因排序、重新打包或改名而改变：

```text
question_id
package_id
library_id
subject_id
```

其中：

- 题面、答案、解析和资源修正时，保留 `question_id`；
- 提升 `question_version`；
- 题目条件或考查目标发生实质变化时，创建新 `question_id`；
- 显示顺序使用 `display_order`，不得修改题号实现排序。

---

## 5.4 显示、作答和判分必须分离

统一采用：

```text
display_mode
response_mode
scoring_mode
```

例如：

| 场景 | `display_mode` | `response_mode` | `scoring_mode` |
|---|---|---|---|
| 数学图片解答题 | `full_question_images` | `paper` | `self_assessment` |
| 英语中译英 | `word_display` | `english_spelling` | `automatic` |
| 英语英译中 | `word_display` | `pos_choice_and_chinese_text` | `hybrid` |
| 语法单选 | `structured_text` | `single_choice` | `automatic` |
| 阅读选择 | `passage_with_question` | `single_choice` | `automatic` |
| 完形填空 | `cloze_passage` | `single_choice` | `automatic` |
| 物理数值题 | `structured_or_image` | `numeric_input` | `automatic` |
| 语文阅读简答 | `passage_with_question` | `short_answer` | `self_assessment` |

网页不得只根据题目文字猜测题型。

---

## 5.5 学科扩展字段

学科特有数据统一放入：

```json
{
  "extensions": {
    "math": {},
    "physics": {},
    "chemistry": {},
    "english": {},
    "chinese": {}
  }
}
```

示例：

```json
{
  "extensions": {
    "english": {
      "direction": "english_to_chinese",
      "case_sensitive": false
    }
  }
}
```

```json
{
  "extensions": {
    "physics": {
      "units_required": true,
      "accepted_units": ["m/s"]
    }
  }
}
```

```json
{
  "extensions": {
    "chemistry": {
      "equation_normalization": true
    }
  }
}
```

---

# 6. `entities.json` 统一规则

## 6.1 使用条件

当多个题目共用一个父级内容时，必须使用实体，避免重复保存同一内容。

典型场景：

- 一个英语单词生成双向默写题；
- 一篇阅读文章对应多个小题；
- 一篇完形文章对应多个空；
- 一段语文材料对应多个问题；
- 一个物理实验材料对应多个问题；
- 一个化学反应流程对应多个问题；
- 一个数学公共题干对应多个小问。

---

## 6.2 顶层结构

```json
{
  "schema_version": "1.0",
  "package_id": "PKG_ENGLISH_READING_G10_01",
  "subject_id": "english",
  "entities": []
}
```

---

## 6.3 实体公共结构

```json
{
  "entity_id": "P_ENGLISH_READING_0001",
  "entity_version": "1.0",
  "entity_type": "passage",

  "subject_id": "english",
  "module_id": "reading",
  "library_id": "ENGLISH_READING_G10",
  "package_id": "PKG_ENGLISH_READING_G10_01",
  "section_ids": ["UNIT_01"],

  "title": "Technology and Learning",
  "content": {
    "text": "..."
  },

  "child_question_ids": [
    "Q_ENGLISH_READING_0001_01",
    "Q_ENGLISH_READING_0001_02"
  ],

  "assets": [],
  "source_id": "SRC_ENGLISH_READING_BOOK01",
  "content_status": "verified"
}
```

---

## 6.4 实体类型

推荐统一值：

```text
lexeme
passage
material
experiment
text
poem
conclusion
shared_stem
```

可以扩展，但不得为同一含义随意创造多个名称。

---

## 6.5 父子完整性规则

硬性要求：

- 父实体和全部直接子题必须位于同一 ZIP；
- 阅读文章不得与其小题拆到不同 ZIP；
- 完形文章不得与空位拆到不同 ZIP；
- 综合题公共题干不得与小问拆到不同 ZIP；
- 子题的 `parent_entity_id` 必须能在本包 `entities.json` 中找到；
- 父实体的 `child_question_ids` 必须与实际题目一致。

默认禁止跨包依赖父实体。

---

# 7. `relations.json` 规则

## 7.1 使用场景

`relations.json` 用于保存不适合直接写入单题的多对多关系，例如：

```text
题目—知识点
题目—方法
题目—二级结论
题目—错因
题目—变式组
实体—知识点
```

小型题库可以不提供，直接在题目中保存关系字段。

---

## 7.2 示例

```json
{
  "schema_version": "1.0",
  "package_id": "PKG_MATH_SH_B1_C02",
  "relations": [
    {
      "relation_id": "REL_0001",
      "from_id": "Q_MATH_B1_C02_0035",
      "to_id": "KP_MATH_B1_C02_04",
      "relation_type": "primary_knowledge",
      "confidence": 0.96,
      "status": "verified"
    }
  ]
}
```

---

# 8. 图片、音频和其他资源规则

## 8.1 资源不得直接塞入 JSON

禁止把大图片或音频转换成 Base64 后写入：

```text
questions.json
entities.json
学习记录JSON
```

资源必须作为 ZIP 内独立文件保存，JSON 仅保存相对路径。

---

## 8.2 资源路径

题目专属资源：

```text
assets/questions/<question_id>/
```

父实体资源：

```text
assets/entities/<entity_id>/
```

包内共享资源：

```text
assets/shared/<shared_asset_id>/
```

---

## 8.3 资源描述

```json
{
  "asset_id": "ASSET_Q_MATH_B1_C02_0035_Q01",
  "asset_role": "original_question",
  "file_path": "assets/questions/Q_MATH_B1_C02_0035/question.webp",
  "mime_type": "image/webp",
  "sort_order": 1,
  "width": 1600,
  "height": 2200,
  "sha256": ""
}
```

---

## 8.4 推荐资源角色

```text
original_question
answer_image
analysis_image
passage_image
diagram
table
formula
audio_prompt
audio_answer
user_answer_image
source_page
```

---

## 8.5 图片格式

推荐：

- `WebP`：普通题图和扫描图；
- `PNG`：透明图、线条图、公式图；
- `JPEG`：照片型资源；
- `SVG`：简单矢量图，需验证浏览器兼容；
- 不强制把所有图片转换为同一种格式。

---

## 8.6 音频格式

后续听力题可使用：

```text
MP3
M4A
OGG
```

题目中通过资源角色引用，不得在 JSON 中嵌入音频二进制。

---

## 8.7 题面和答案必须分离

首次练习显示的题面资源不得包含：

- 标准答案；
- 解析；
- 红笔批注；
- 能直接暴露答案的标记。

推荐：

```text
question.webp
answer.webp
```

---

# 9. 各学科题库包的拆分规则

## 9.1 共同原则

包边界按以下优先级确定：

```text
语义完整性
＞
资料章节或学习单元
＞
更新维护便利
＞
加载性能
＞
固定题量
```

不得为了凑固定题量破坏完整文章、综合题或实验材料。

---

## 9.2 数学

推荐一个章节或一个合理专题一个 ZIP：

```text
MATH_B1_C01_集合与逻辑_V1.0.0.zip
MATH_B1_C02_等式与不等式_V1.0.0.zip
```

包含大量图片时仍以章节完整性优先；章节过大时按稳定小节拆分，但逻辑题库可继续合并显示。

---

## 9.3 物理

推荐按：

```text
教材章节
实验专题
力学／电学专题
阶段训练
```

拆包。

实验材料与相关小题必须在同一 ZIP。

物理题可增加：

```text
单位要求
允许误差
有效数字
图表资源
实验资源
```

---

## 9.4 化学

推荐按：

```text
教材章节
物质类别
反应专题
实验专题
阶段训练
```

拆包。

反应流程、装置图、结构式及其小题必须在同一 ZIP。

化学题可增加：

```text
方程式规范化
上下标处理
反应条件
物质状态
结构式资源
```

---

## 9.5 英语词汇

小型教材词汇库可一个逻辑库一个 ZIP：

```text
ENGLISH_VOCAB_G10_SEM1_V1.0.0.zip
```

大型词汇库可拆成多个 ZIP：

```text
ENGLISH_VOCAB_SH2026_A_F_V1.0.0.zip
ENGLISH_VOCAB_SH2026_G_L_V1.0.0.zip
```

这些包使用同一个 `library_id`。

每个单词作为 `lexeme` 实体，双向默写题通过 `parent_entity_id` 关联。

---

## 9.6 英语语法

推荐按语法章节或知识群拆包：

```text
ENGLISH_GRAMMAR_TENSE_V1.0.0.zip
ENGLISH_GRAMMAR_NONFINITE_V1.0.0.zip
```

选择、判断、单空、多空等题型可以共存在同一包中。

---

## 9.7 英语阅读和语篇填空

推荐按资料章节、年份或训练组拆包：

```text
ENGLISH_READING_G10_SET01_V1.0.0.zip
ENGLISH_CLOZE_G10_SET01_V1.0.0.zip
```

硬性要求：

- 同一文章和全部子题不得拆包；
- 同一完形或语法填空语篇和全部空不得拆包；
- 能力标签用于筛选，不作为破坏文章完整性的拆包依据。

---

## 9.8 语文

推荐按：

```text
教材单元
课文
古诗文专题
阅读专题
语言文字运用专题
```

拆包。

课文、古文、诗歌或阅读材料与其问题必须在同一 ZIP。

作文素材和写作训练可独立成包，但写作记录不写入题库 ZIP。

---

# 10. 包容量和性能建议

容量不是身份字段，也不作为唯一拆包依据。

工程建议：

- 纯结构化 JSON 包尽量保持轻量；
- 图片型包优先控制在目标设备可快速载入的范围；
- 单 ZIP 超过约 100 MB 时应进行 Pad 实机测试；
- 单 ZIP 超过约 150 MB 时原则上应评估拆分；
- 不建议单包超过 200 MB；
- 不允许启动时一次性解压全部已登记包；
- 运行时只解压当前需要的包和资源；
- 离开当前范围后释放不再使用的对象 URL 和解压资源。

以上容量属于工程建议，不是判断题库合法性的唯一条件。

---

# 11. ZIP 文件命名规则

## 11.1 推荐格式

```text
<SUBJECT>_<MODULE>_<LIBRARY或BOOK>_<RANGE>_V<package_version>.zip
```

示例：

```text
MATH_B1_C02_等式与不等式_V1.0.0.zip
PHYSICS_B1_C03_运动与力_V1.0.0.zip
CHEMISTRY_B1_C02_物质的量_V1.0.0.zip
ENGLISH_VOCAB_SH2026_A_F_V1.0.0.zip
ENGLISH_GRAMMAR_TENSE_V1.0.0.zip
CHINESE_READING_CLASSICAL_01_V1.0.0.zip
```

文件名用于人工识别，不作为程序唯一身份。

---

# 12. ID 统一规则

## 12.1 学科标识

```text
math
physics
chemistry
english
chinese
```

后续学科使用稳定英文小写 ID。

---

## 12.2 包 ID

推荐：

```text
PKG_<SUBJECT>_<MODULE或BOOK>_<RANGE>
```

示例：

```text
PKG_MATH_B1_C02
PKG_PHYSICS_B1_C03
PKG_ENGLISH_VOCAB_SH2026_A_F
PKG_ENGLISH_READING_G10_SET01
```

---

## 12.3 逻辑题库 ID

推荐：

```text
LIB_<SUBJECT>_<NAME>
```

现有项目中已经使用的稳定 `library_id` 可以继续保留，不要求强制改名前缀。

---

## 12.4 题目 ID

推荐：

```text
Q_<SUBJECT>_<BOOK或MODULE>_<RANGE>_<SEQUENCE>
```

示例：

```text
Q_MATH_B1_C02_0035
Q_ENGLISH_VOCAB_E2C_000001
Q_ENGLISH_READING_0001_01
Q_PHYSICS_B1_C03_0012
```

---

## 12.5 实体 ID

推荐：

```text
LEX_       词条
P_         文章或语篇
MAT_       材料
EXP_       实验
TXT_       课文
CON_       结论
STEM_      公共题干
```

---

# 13. 版本规则

## 13.1 四类版本必须分开

```text
package_schema_version
question_schema_version
entity_schema_version
package_version
```

单题另有：

```text
question_version
```

---

## 13.2 版本语义

使用：

```text
主版本.次版本.修订版本
```

例如：

```text
1.0.0
1.1.0
1.1.3
2.0.0
```

---

## 13.3 何时提升版本

| 变化 | 提升内容 |
|---|---|
| 修正一题截图、答案或解析 | 该题 `question_version`＋包 `package_version` |
| 新增同包题目 | 包 `package_version` |
| 停用题目 | 包 `package_version` |
| 修改公共题目结构 | `question_schema_version` |
| 修改实体结构 | `entity_schema_version` |
| 修改 ZIP 封装或 manifest 结构 | `package_schema_version` |
| 只修改 HTML | 只提升 HTML 版本 |

仅改变 ZIP 压缩级别、文件排列或重新压缩，不应提升题目版本。

---

## 13.4 同包版本处理

| 导入情况 | 处理 |
|---|---|
| 同 `package_id`、同版本、同内容 | 跳过，不重复登记 |
| 同 `package_id`、新版本 | 更新原包 |
| 同 `package_id`、旧版本 | 拒绝覆盖 |
| 同 `package_id`、同版本、内容不同 | 严重冲突，拒绝 |
| 文件名不同但 `package_id` 相同 | 仍视为同一包 |
| 路径不同但 `package_id` 相同 | 仍视为同一包 |

---

# 14. 包拆分、合并和迁移

## 14.1 原包内增量更新

优先保持原 `package_id`：

```text
读取原包
→ 保留原 question_id
→ 新题分配新 ID
→ 修订题提升 question_version
→ 更新资源
→ 提升 package_version
→ 输出新版 ZIP
```

---

## 14.2 包拆分

当原包过大需要拆分时：

- 新建多个 `package_id`；
- 保留所有原 `question_id`；
- 在 `migration.json` 中登记迁移；
- 旧包标记为 `retired`；
- 不允许新旧包同时重复计数。

示例：

```json
{
  "schema_version": "1.0",
  "migration_type": "package_split",
  "from_package_id": "PKG_ENGLISH_VOCAB_SH2026_ALL",
  "to_package_ids": [
    "PKG_ENGLISH_VOCAB_SH2026_A_L",
    "PKG_ENGLISH_VOCAB_SH2026_M_Z"
  ],
  "question_id_preserved": true
}
```

---

## 14.3 包合并

合并多个旧包时：

- 创建新 `package_id`；
- 保留题目 ID；
- 旧包进入 `retired`；
- 提供迁移映射；
- 学习记录仍按 `question_id` 关联。

---

## 14.4 题目跨包移动

原则上不频繁移动。

确需移动时：

- 保留 `question_id`；
- 新包声明迁移；
- 旧包中题目标记停用或旧包退役；
- 禁止两包同时把同一 `question_id` 作为有效题重复出题。

---

# 15. `checksums.json` 规则

## 15.1 定位

`checksums.json` 用于验证 ZIP 内文件是否损坏或被意外替换。

当前试用阶段推荐提供；正式发布工具和 HTML 支持后应作为发布必检项。

---

## 15.2 示例

```json
{
  "algorithm": "SHA-256",
  "files": {
    "manifest.json": "...",
    "questions.json": "...",
    "entities.json": "...",
    "assets/questions/Q_MATH_B1_C02_0035/question.webp": "..."
  }
}
```

`checksums.json` 本身不计算自身哈希。

---

# 16. 导入和校验顺序

网页导入 ZIP 时必须按以下顺序处理：

```text
1. ZIP能否读取
2. 路径是否安全
3. manifest.json是否存在并可解析
4. package_schema_version是否兼容
5. app_id是否匹配
6. subject_id是否匹配
7. package_id是否存在
8. package_version是否合法
9. questions.json是否存在并可解析
10. question_schema_version是否兼容
11. 是否存在有效题目
12. question_id是否唯一
13. 题目中的package_id和subject_id是否一致
14. 父实体引用是否存在
15. 资源路径是否存在
16. 题量和资源数量是否一致
17. checksums是否通过
18. 与本地已有包进行版本和内容冲突检查
19. 全部通过后写入IndexedDB
20. 用户选择是否加入学习范围
```

---

# 17. 必须拒绝导入的情况

以下情况不得提供“强制导入”：

- ZIP 损坏；
- 路径穿越或非法绝对路径；
- 缺少 `manifest.json`；
- 缺少 `questions.json`；
- `app_id` 不一致；
- `subject_id` 不一致；
- `package_id` 为空；
- 包结构主版本不兼容；
- 题目结构主版本不兼容；
- 正式题库有效题量为 0；
- 同一包内 `question_id` 重复；
- 父实体引用不存在；
- 活跃题目的必需图片不存在；
- 同一 `package_id` 同版本但内容不同；
- 一个 ZIP 中混入多个学科；
- 个人错题本 `profile_id` 不一致；
- 检测到严重数据冲突或校验失败。

---

# 18. 可以导入但必须提示的情况

- 包来自较旧但兼容的结构版本；
- 部分题目为 `needs_review`；
- 部分可选资源缺失；
- 题库版本较旧但未覆盖本机新版；
- 题目引用的知识点索引尚未安装；
- 个人错题未分类；
- 包体积较大，可能影响 Pad 加载；
- 缺少 `checksums.json`，但最低结构仍完整。

---

# 19. 个人错题本 ZIP 专项规则

## 19.1 标准结构

```text
PERSONAL_ERROR_BOOK_ENGLISH_V1.0.0.zip
├─ manifest.json
├─ questions.json
├─ entities.json
├─ checksums.json
└─ assets/
   └─ questions/
      └─ <personal_question_id>/
         ├─ question.webp
         ├─ answer.webp
         └─ user_answer.webp
```

---

## 19.2 个人题目字段

```json
{
  "question_id": "Q_USER_ENGLISH_20260730_0001",
  "question_version": "1.0",
  "subject_id": "english",
  "module_id": "grammar",
  "library_id": "PERSONAL_ERROR_BOOK_ENGLISH",
  "package_id": "PKG_PERSONAL_ERROR_BOOK_ENGLISH_STUDENT_001",

  "source_type": "user_mistake",
  "source_note": "高一英语练习册第3章第12题",
  "mistake_date": "2026-07-30",
  "mistake_reason": ["concept"],

  "linked_original_question_id": null,

  "display_mode": "full_question_images",
  "response_mode": "paper",
  "scoring_mode": "self_assessment",

  "content_status": "verified",
  "assets": []
}
```

---

## 19.3 与正式题库题目的关系

若错题已经存在于正式题库：

- 优先记录 `linked_original_question_id`；
- 不重复建立正式题目身份；
- 可以保存个人作答图片；
- 后续练习优先使用正式题库题面和解析；
- 为保证错题包独立可用，可选择附带题面快照，但不得冒充正式原题版本。

---

## 19.4 不写入错题 ZIP 的内容

禁止写入：

- 全部作答事件；
- 当前错题状态；
- 掌握度；
- 复习次数；
- 设备信息；
- 线下默写批次结果。

这些仍属于学习记录。

---

# 20. 逻辑题库与多个 ZIP 的关系

## 20.1 分组依据

多个包具有相同：

```text
subject_id
module_id
library_id
```

时，网页可将它们显示为一个逻辑题库。

例如：

```json
{
  "subject_id": "english",
  "module_id": "vocabulary",
  "library_id": "VOCAB_SH_GAOKAO_2026",
  "package_id": "PKG_ENGLISH_VOCAB_SH2026_A_F"
}
```

```json
{
  "subject_id": "english",
  "module_id": "vocabulary",
  "library_id": "VOCAB_SH_GAOKAO_2026",
  "package_id": "PKG_ENGLISH_VOCAB_SH2026_G_L"
}
```

页面显示：

```text
2026上海高考核心词汇
```

而不是强迫学生逐个理解技术包。

---

## 20.2 逻辑题库不改变包唯一性

真正去重仍使用：

```text
subject_id + package_id
```

不能只用 `library_id` 去重。

---

## 20.3 外部目录清单

在线发布或固定目录可使用独立 `catalog.json`：

```json
{
  "catalog_version": "1.0",
  "app_id": "general_learning_question_bank",
  "packages": [
    {
      "subject_id": "english",
      "module_id": "vocabulary",
      "library_id": "VOCAB_SH_GAOKAO_2026",
      "package_id": "PKG_ENGLISH_VOCAB_SH2026_A_F",
      "version": "1.0.0",
      "path": "题库/english/ENGLISH_VOCAB_SH2026_A_F_V1.0.0.zip",
      "published": true,
      "load_mode": "on_demand"
    }
  ]
}
```

`catalog.json` 不放入每个 ZIP 内，也不能替代 ZIP 自身的 `manifest.json`。

---

# 21. 当前数学题库迁移规则

现有数学 ZIP 一般采用：

```text
manifest.json
questions.json
assets/
```

这与统一规范的基础结构一致。

因此：

1. 现有数学题库不需要立即重打包；
2. HTML 继续兼容旧 `schema_version`；
3. 现有 `assets/subjects/math/<question_id>/` 路径继续可读；
4. 新生成的数学包推荐改用统一路径：
   `assets/questions/<question_id>/`；
5. 现有稳定 `question_id`、`package_id` 和学习记录不得改变；
6. 以后只有在该章节内容实际更新时，才按统一规范输出新版；
7. 不因规范升级批量重新编号或重发全部数学包。

---

# 22. 发布前验收清单

## 22.1 ZIP 身份

- [ ] 一个 ZIP 只有一个 `package_id`；
- [ ] `subject_id + package_id` 唯一；
- [ ] 文件名和路径不作为唯一身份；
- [ ] `library_id` 与逻辑题库归属正确；
- [ ] `module_id` 与学习板块一致。

## 22.2 文件结构

- [ ] 根目录直接包含 `manifest.json`；
- [ ] 根目录直接包含 `questions.json`；
- [ ] 有父实体时包含 `entities.json`；
- [ ] 有图片或音频时包含 `assets/`；
- [ ] 无绝对路径、`../` 或非法路径；
- [ ] 无无意义的外层目录。

## 22.3 JSON

- [ ] 所有 JSON 可解析；
- [ ] 题目数组非空；
- [ ] `question_id` 唯一；
- [ ] 包、学科和结构版本一致；
- [ ] 父子引用完整；
- [ ] 必填字段存在；
- [ ] 内容状态明确。

## 22.4 资源

- [ ] 所有声明资源存在；
- [ ] 题面和答案资源分离；
- [ ] 多图顺序正确；
- [ ] 图片清晰且无裁切；
- [ ] 资源不以 Base64 塞入 JSON；
- [ ] 路径使用稳定 ID。

## 22.5 版本

- [ ] `package_version` 合理；
- [ ] 修订题保留 `question_id`；
- [ ] 新题使用新 ID；
- [ ] 旧题停用而非物理删除；
- [ ] 同版本不同内容被识别为冲突；
- [ ] 包拆分或合并提供迁移说明。

## 22.6 多学科

- [ ] 不同学科不混包；
- [ ] 学科扩展字段放入对应对象；
- [ ] 阅读、完形、实验、公共题干未被拆散；
- [ ] 词汇、文章和材料使用父实体；
- [ ] 个人错题本与正式题库区分。

---

# 23. 禁止事项

不得：

1. 一个 ZIP 包含多个不同 `package_id`；
2. 以 ZIP 文件名代替 `package_id`；
3. 以目录路径代替题库身份；
4. 将不同学科题目混入同一包；
5. 将学习记录写入正式题库 ZIP；
6. 将图片或音频以超大 Base64 写入 JSON；
7. 把阅读文章与子题拆到不同 ZIP；
8. 把完形语篇与空位拆到不同 ZIP；
9. 把综合题公共题干与小问拆到不同 ZIP；
10. 只因重新压缩就修改全部题目版本；
11. 为了排序修改已发布 `question_id`；
12. 更新包时清空学习记录；
13. 同版本静默覆盖不同内容；
14. 导入旧包时绕过学科和结构校验；
15. 对严重冲突提供强制导入；
16. 将个人错题包冒充正式出版题库；
17. 把 OCR 中间结果直接当作正式题库；
18. 把 ZIP 必须存放在固定目录写死到 HTML；
19. 启动时一次性解压全部题库；
20. 因统一规范升级而无必要地重发全部现有题库。

---

# 24. 可直接交给其他 AI 或开发人员的执行指令

```text
请按照《通用多学科题库 ZIP 包规范 V1.0》生成或更新题库包。

统一要求：

1. 一个 ZIP 只能对应一个 package_id；
2. 一个逻辑题库 library_id 可以由多个 package_id 组成；
3. ZIP 根目录必须直接包含 manifest.json 和 questions.json；
4. 有父级资源时使用 entities.json；
5. 有图片、音频或图表时保存到 assets/，JSON 只保存相对路径；
6. 正式包以 subject_id + package_id 去重；
7. 不同学科不得混包；
8. 题目必须使用稳定 question_id；
9. 更新同一题时保留 question_id，只提升 question_version；
10. 学习记录、线下默写结果和掌握状态不得写入题库 ZIP；
11. 阅读文章、完形语篇、实验材料和综合题公共题干必须与全部子题位于同一 ZIP；
12. 学科专属字段放入 extensions 对象；
13. 同 package_id 同版本但内容不同必须判定为冲突；
14. 包结构、题目结构和实体结构版本必须分开管理；
15. 旧数学包保持兼容，不因本规范升级批量重打包；
16. 完成后必须执行 ZIP、JSON、ID、资源、父子引用、版本和学科校验；
17. 输出题库包时同步提供 manifest 摘要、题量、实体量、资源量、版本和验收结果。
```

---

# 25. 版本变更记录

## V1.0（2026-07-30）

- 统一定义一个 ZIP 对应一个 `package_id`；
- 新增逻辑题库 `library_id` 与多个物理包的关系；
- 保留现有数学 `manifest.json + questions.json + assets/` 基础结构；
- 新增统一 `entities.json` 父级资源结构；
- 新增阅读、完形、词汇、实验和公共材料的父子完整性规则；
- 新增正式题库包和个人错题本包；
- 新增跨学科 `module_id` 和 `extensions` 规则；
- 新增包拆分、合并和 `migration.json`；
- 新增资源路径、音频、校验值和路径安全规则；
- 新增统一导入校验、拒绝和兼容规则；
- 明确学习记录、线下默写结果和掌握状态不进入题库 ZIP；
- 明确现有数学包无需立即重打包。
