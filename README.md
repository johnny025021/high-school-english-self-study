# 高中英语自主学习 V1.3.1 · Emma音频版

本目录可直接作为 GitHub 仓库根目录上传。

## 部署

1. 新建 GitHub 仓库。
2. 将本压缩包解压后的全部文件上传到仓库根目录，必须保留“题库”等子目录。
3. 打开仓库 **Settings → Pages**。
4. Source 选择 **Deploy from a branch**，分支选择 `main`，目录选择 `/(root)`。
5. 保存后使用 GitHub Pages 地址访问。

## 在线题库机制

- 网页启动时读取根目录 `catalog.json`。
- `load_mode` 为 `auto` 的已发布题库会自动下载或升级。
- 下载后的题库存入当前设备浏览器 IndexedDB，后续打开无需重复导入。
- 网络不可用时，已缓存题库和学习记录仍可使用。
- “题库管理”中保留手工导入 ZIP 作为备用。

## Emma美式发音

- 新高一暑期单词按29个测验日包加载，每包50词。
- 2026高考英语词库按10词微包加载，生成练习后预取当前及后续音频包。
- 518核心词组不提供语音按钮。
- 支持慢速、背诵、正常三档速度，以及“慢速＋正常”双读。
- 下载后的MP3解压并保存到IndexedDB，重复播放不再访问网络。
- Emma音频不可用时自动回退到设备系统英语语音。
- 后期增加Andrew时使用相同`audio_id`并增加独立音色目录，不修改题库ID。

## 后续新增题库

1. 把符合规范的 ZIP 放入 `题库/` 或其子目录。
2. 在 `catalog.json` 的 `packages` 数组增加该题库记录。
3. `package_id` 用于识别题库；修订同一题库时保持 `package_id` 不变，只升级 `version`。
4. `path` 必须与仓库中的实际路径完全一致，注意 GitHub Pages 区分大小写。
5. 设置 `"published": true` 和 `"load_mode": "auto"` 后，Pad 下次打开页面会自动加载。

## 学习记录

学习记录保存在每台设备的浏览器 IndexedDB 中，不会自动写回 GitHub。请使用网页中的“立即备份学习记录”或“下载记录 JSON”定期备份。

## 重要文件

- `index.html`：学习系统
- `catalog.json`：在线题库目录
- `题库/`：题库 ZIP
- `service-worker.js`：页面外壳离线缓存
- `manifest.webmanifest`：Pad/手机添加到主屏幕配置
- `audio/`：Emma音频目录、ID映射、随机微包和新高一日包
- `.nojekyll`：确保 GitHub Pages 按原目录发布
