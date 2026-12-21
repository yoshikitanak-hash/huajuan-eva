# 画卷 · EVA | Huajuan EVA

五套 EVA 同人主题，提供两个独立版本。请选择对应应用的安装包。  
Five unofficial EVA fan themes in two editions. Choose the package for your app.

| 应用 / App | 下载与安装 / Download & install |
| --- | --- |
| Codex Dream Skin | [逐套下载 · Individual ZIPs](#codex-dream-skin) |
| Antigravity App 2.42.0+ | [五合一插件 · All-in-one ZIP](antigravity/huajuan-eva.zip?raw=1) · [实机预览与安装 · Screenshots & setup](antigravity/README.md) |

## Codex Dream Skin

五套非官方 EVA 同人主题，适用于 [Codex Dream Skin](https://github.com/Fei-Away/Codex-Dream-Skin)。每套都包含人物插画、界面配色和样式。点击预览可以查看大图。

![終わらない夏](previews/tape.jpg)

### 选择主题 / Downloads

下载下表中所需语言的单个 ZIP，直接在 Dream Skin 中导入并应用。中文包保留日文题名，英文包替换标题和首页文案。

Download one ZIP and import it into Codex Dream Skin. Both editions include the same full wallpaper. The images below are interface mockups.

| 预览 | 主题 | 中文 | English |
| --- | --- | --- | --- |
| <img src="previews/tape.jpg" width="360" alt="終わらない夏"> | **終わらない夏**<br>薰与真嗣，黄绿色的天台 | [下载](packages/tape.zip?raw=1) | [Download](packages/tape-en.zip?raw=1) · [Preview](previews/tape-en.jpg) |
| <img src="previews/fortress.jpg" width="360" alt="要塞都市"> | **要塞都市**<br>第三新东京市与朱红铁塔 | [下载](packages/fortress.zip?raw=1) | [Download](packages/fortress-en.zip?raw=1) · [Preview](previews/fortress-en.jpg) |
| <img src="previews/winter.jpg" width="360" alt="赤い冬"> | **赤い冬**<br>明日香与伦敦街头的鸽群 | [下载](packages/winter.zip?raw=1) | [Download](packages/winter-en.zip?raw=1) · [Preview](previews/winter-en.jpg) |
| <img src="previews/autumn.jpg" width="360" alt="秋の記憶"> | **秋の記憶**<br>枫叶下的四人和雨后倒影 | [下载](packages/autumn.zip?raw=1) | [Download](packages/autumn-en.zip?raw=1) · [Preview](previews/autumn-en.jpg) |
| <img src="previews/school.jpg" width="360" alt="放課後"> | **放課後**<br>放学后的楼梯间，四人版 | [下载](packages/school.zip?raw=1) | [Download](packages/school-en.zip?raw=1) · [Preview](previews/school-en.jpg) |

### Codex 验证与构建 / Codex validation & build

十个 ZIP 已通过 Windows Dream Skin 导入和安全 CSS 校验。预览为界面示意图，未验证实际桌面渲染和 macOS。请勿把整个源码压缩包作为单套主题导入。

使用 Python 3.10 或更新版本在仓库根目录运行以下命令。

~~~sh
python tools/make_en_variants.py
python tools/make_official_packages.py
~~~

生成预览需要 Node.js、Playwright 和 Microsoft Edge。安装 Playwright 后运行 `node tools/preview.cjs`。

本项目独立于[画卷原版](https://github.com/yoshikitanak-hash/huajuan-skins)。代码和配置采用 [MIT](LICENSE)，插画另见[画作说明](LICENSE-ART.md)及[来源](CREDITS.md)。本项目与 OpenAI 及 EVA 官方无隶属关系。

The ten Codex ZIPs passed Dream Skin import and CSS checks on Windows. Desktop rendering and macOS remain unverified for this edition. The build commands above require Python 3.10+. Preview generation requires Node.js, Playwright and Microsoft Edge.

## Antigravity App

[下载五合一插件 / Download all five themes](antigravity/huajuan-eva.zip?raw=1) · [查看五张实机截图 / View all five screenshots](antigravity/README.md)

[![赤い冬 · Antigravity App](antigravity/previews/winter.png)](antigravity/README.md)

解压后将 `huajuan-eva` 文件夹放到 `~/.gemini/config/plugins/`。在 **Plugins → Installed → 画卷 · EVA** 中选择主题，点击 **Apply**。详见[中英文安装指南](antigravity/README.md)。

Extract the ZIP and copy the `huajuan-eva` folder into `~/.gemini/config/plugins/`. Open **Plugins → Installed → 画卷 · EVA**, choose a theme and click **Apply**. See the [installation guide](antigravity/README.md) for Windows paths and troubleshooting.
