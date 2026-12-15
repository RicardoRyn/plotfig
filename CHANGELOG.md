# Changelog

## [3.0.0](https://github.com/RicardoRyn/plotfig/compare/v2.2.1...v3.0.0) (2026-12-15)


### ⚠ BREAKING CHANGES

* **single_bar:** x_tick_fontsize and x_tick_rotation parameters are removed; use labels_fontsize and labels_rotation instead.

### Features ✨

* **bar:** add customizable y_base and interval for significance annotations ([b544985](https://github.com/RicardoRyn/plotfig/commit/b544985ac29208885c9ef24d80c30bd17ce25e05)), closes [#61](https://github.com/RicardoRyn/plotfig/issues/61)
* **bar:** add one-sample t-test functionality ([00fdceb](https://github.com/RicardoRyn/plotfig/commit/00fdceb4b2b565fb33580a45f88f1ad5f5a8a258)), closes [#5](https://github.com/RicardoRyn/plotfig/issues/5)
* **bar:** allow single-group bar plots to optionally show dots ([de2a2bb](https://github.com/RicardoRyn/plotfig/commit/de2a2bb5ab846041b380cf6225002575beb0406a))
* **bar:** support color transparency adjustment via `color_alpha` argument ([530980d](https://github.com/RicardoRyn/plotfig/commit/530980dc346a338658d8333bb274004fcaac8d7d))
* **bar:** support combining multiple statistical test methods ([34b6960](https://github.com/RicardoRyn/plotfig/commit/34b6960ff705468154bc5fbf75b9917ba8ac64fd))
* **bar:** 增加函数绘制多组bar图 ([d740fbe](https://github.com/RicardoRyn/plotfig/commit/d740fbec2534fd91f660ca183323fdf014c5537a))
* **bar:** 每个独立的样本点都能够指定颜色 ([8c0f297](https://github.com/RicardoRyn/plotfig/commit/8c0f297c7a6c847e53db3ee3f2719568ff644d72))
* **bar:** 能够绘制间渐变色的bar图，设置bar边框颜色 ([02d163f](https://github.com/RicardoRyn/plotfig/commit/02d163ffbe0b0d51cb7c7b59ca7d75b71da4ed9d))
* **brain-surface:** add CHARM4 atlas support for macaque species ([ec300f3](https://github.com/RicardoRyn/plotfig/commit/ec300f3613a36fe624a122dfd34808b06616bc47))
* **circos:** add support for changing node label orientation via `node_label_orientation` ([abb7746](https://github.com/RicardoRyn/plotfig/commit/abb77465b33ea91d1a23592436b27d400799995f))
* **circos:** Implement a new method for drawing circos plots ([ebf3352](https://github.com/RicardoRyn/plotfig/commit/ebf3352491566817fc6202c1a9323e9f6e8a323a))
* **connec:** Add `line_color` parameter to customize connection line colors ([e4de41e](https://github.com/RicardoRyn/plotfig/commit/e4de41effe495767cde0980ce5e2cee458d8b3a8))
* **connection:** add batch image cropping and GIF creation utilities ([f6554aa](https://github.com/RicardoRyn/plotfig/commit/f6554aaac27549428b10646d11a646b93ce389af))
* **connection:** 可为脑连接html文件截图 ([5172a89](https://github.com/RicardoRyn/plotfig/commit/5172a890cea45b3405c3fb4a2048fc0d81295c4b))
* **connection:** 增加函数绘制玻璃大脑连接图 ([43ac5e5](https://github.com/RicardoRyn/plotfig/commit/43ac5e53f92b37b03b475c95fd930cb79cbfeb45)), closes [#1](https://github.com/RicardoRyn/plotfig/issues/1)
* **connection:** 现在默认不显示没有任何连接的节点 ([25c9e0d](https://github.com/RicardoRyn/plotfig/commit/25c9e0de1dd89ccec9755a2b365f1746778cf8ee)), closes [#2](https://github.com/RicardoRyn/plotfig/issues/2)
* **correlation:** add axis limits ([0484b2b](https://github.com/RicardoRyn/plotfig/commit/0484b2bb81018ead5d253ead263dddd7f716291f)), closes [#53](https://github.com/RicardoRyn/plotfig/issues/53)
* **correlation:** add ci_color parameter and update default y_format ([6070f94](https://github.com/RicardoRyn/plotfig/commit/6070f943051a50fc372f38bbc4184300c8c9fd48))
* **correlation:** improve type hints and add dots_edgecolor parameter ([4e3707c](https://github.com/RicardoRyn/plotfig/commit/4e3707c7c3cca8a03298eed8edf61b012dead7e0)), closes [#78](https://github.com/RicardoRyn/plotfig/issues/78)
* **corr:** 在绘制相关点线图时，允许用正六边形展示大量散点的分布密度 ([8e25741](https://github.com/RicardoRyn/plotfig/commit/8e25741fa2337eb8e356f4ae5467ac782b2f0311))
* **corr:** 现在可以手动选择是否显示p值 ([d93e719](https://github.com/RicardoRyn/plotfig/commit/d93e71946cb802b949097e0d5b5fb560e561b05b))
* **data:** add human and macaque flat brain surface data ([86c56b6](https://github.com/RicardoRyn/plotfig/commit/86c56b6d556f62e087ff37cb515c927596f83afe))
* **matrix:** add xlabel and ylabel parameters for axis labels ([2bea2b0](https://github.com/RicardoRyn/plotfig/commit/2bea2b0338bbc13a8186592559b11bc081a999e2)), closes [#56](https://github.com/RicardoRyn/plotfig/issues/56)
* **plot:** add configurable interval segment count ([941cfa0](https://github.com/RicardoRyn/plotfig/commit/941cfa0ee8b33d69a6b3bf03ce8b841824bfa1b8))
* **plotfig:** add data-only mode to brain_surface and improve type hints in bar plots ([dc8d039](https://github.com/RicardoRyn/plotfig/commit/dc8d0394b9d43e1cc3cc35f61a9e0054b51954ac))
* **plotfig:** add mean point and median line to single bar plots ([485a1c4](https://github.com/RicardoRyn/plotfig/commit/485a1c494376e5346e802a449b58fe01701d1d35))
* **plotfig:** support near-significant markers ([46011d2](https://github.com/RicardoRyn/plotfig/commit/46011d200298c7682abeeac6e2ad219ff0cee92d))
* **single_bar/violin:** add dots_alpha parameter for scatter transparency ([aa5eef1](https://github.com/RicardoRyn/plotfig/commit/aa5eef104f74c259b051175832517b5cbe0af562))
* **single_bar/violin:** add support for custom scatter dot markers ([80145c5](https://github.com/RicardoRyn/plotfig/commit/80145c567b427939e63fea3044231aaf236c8b50)), closes [#76](https://github.com/RicardoRyn/plotfig/issues/76)
* **single_bar:** add box plot function ([c29009c](https://github.com/RicardoRyn/plotfig/commit/c29009cee4b82423672f1fa086f1a83b2d672008))
* **single_bar:** add errorbar customization and upper-only mode ([57100b3](https://github.com/RicardoRyn/plotfig/commit/57100b302eeb6a5009da33ce296980f71b94b766))
* **single_bar:** add x_label_va parameter for vertical alignment ([5ff48a7](https://github.com/RicardoRyn/plotfig/commit/5ff48a79e5b4b1763f2c6d721257c58387c30002))
* **surface:** add flat surface support and sulcal data ([fd64707](https://github.com/RicardoRyn/plotfig/commit/fd6470774b83fd97de96fba3fc60e73cc56fa1e0))
* **surface:** add support for plotting only left or right hemisphere ([b128766](https://github.com/RicardoRyn/plotfig/commit/b128766a39b75fae9b3dc9d2b8bd613f77bd7d10))
* **surface:** 增加函数绘制猕猴D99图集的脑区图 ([ae33f94](https://github.com/RicardoRyn/plotfig/commit/ae33f94319aa7e4fcb849c11624523da01cbb6ab))
* **surface:** 增加函数绘制黑猩猩BNA图集脑图 ([95aaae1](https://github.com/RicardoRyn/plotfig/commit/95aaae12cf0b9b5c43a7259ecd39dbffdefab515))
* **utils:** Add several utility functions ([b59f2a4](https://github.com/RicardoRyn/plotfig/commit/b59f2a49a6683e8ce942f47a2adc2a79a94e6f84))
* **violin:** add function to plot single-group violin fig ([5c15b21](https://github.com/RicardoRyn/plotfig/commit/5c15b2172ab6df3eb40722f33374abcc606b9be5))
* **violin:** add function to plot single-group violin fig ([8b2884b](https://github.com/RicardoRyn/plotfig/commit/8b2884bdb7eb2a839c46e673e3f29901ec433722))
* **连接:** 添加 `line_color` 参数以自定义连接线颜色 ([e4de41e](https://github.com/RicardoRyn/plotfig/commit/e4de41effe495767cde0980ce5e2cee458d8b3a8))


### Bug Fixes 🔧

* **bar:** base y-axis range on drawn elements ([6dd1ae3](https://github.com/RicardoRyn/plotfig/commit/6dd1ae37edc7fcb64ef2cef7752aed3908116af9)), closes [#88](https://github.com/RicardoRyn/plotfig/issues/88)
* **bar:** compute y-axis envelope from error bars ([9193ad2](https://github.com/RicardoRyn/plotfig/commit/9193ad246a283a1a94f608a3bb707ac2afaf7a5c))
* **bar:** fix bug causing multi_bar plot failure ([a797006](https://github.com/RicardoRyn/plotfig/commit/a797006ed7b0598f65ff14f29d1c4c0280b1d811))
* **bar:** fix the statistic line color not displaying as expected ([51489d4](https://github.com/RicardoRyn/plotfig/commit/51489d4231711f756e24203dd25b70e8128fc89f))
* **bar:** handle empty significance plot without error ([a048ef2](https://github.com/RicardoRyn/plotfig/commit/a048ef272e40cdc85be99adcb4dfc11911abf964))
* **bar:** isolate random number generator inside function ([a423c90](https://github.com/RicardoRyn/plotfig/commit/a423c90a3ba6ecdd0950ca10de6e61e9bb94fd64))
* **bar:** remove leftover debug print in bar functions ([37f6f4c](https://github.com/RicardoRyn/plotfig/commit/37f6f4cfe55ed7ad0578040838f09f5966ce89cf))
* **bar:** rename `y_lim_range` to `y_lim` in `plot_one_group_bar_figure` ([8d18d3a](https://github.com/RicardoRyn/plotfig/commit/8d18d3ad24708c0de621cf0fddc7e3382992895c))
* **circos:** prevent type warning from type annotations ([b3552da](https://github.com/RicardoRyn/plotfig/commit/b3552dafd21fe72d9a294e0a52b8dc286d6a108e))
* **connec:** Fix color bug caused by integer values ([b104c1f](https://github.com/RicardoRyn/plotfig/commit/b104c1f985c4aeaf1576c716fc1f0b7725774e26))
* **connec:** fix issue with line_color display under color scale ([83d46d7](https://github.com/RicardoRyn/plotfig/commit/83d46d7031c49a455ab2648a92193ae5278750f4))
* **deps:** pin surfplot to 0.3.0rc0 and add uv workspace config ([b6e179f](https://github.com/RicardoRyn/plotfig/commit/b6e179faf878027d983239d14418f8b5ad4d6053))
* **deps:** update surfplot dependency and gitignore ([fc4c04b](https://github.com/RicardoRyn/plotfig/commit/fc4c04bc04dfe5f7c23aebc4566ba2acb87f332f))
* **deps:** update surfplot dependency info to use GitHub version ([de4ad0c](https://github.com/RicardoRyn/plotfig/commit/de4ad0ce889b418a788659e6f700eebc34a02a33))
* **deps:** use the correct version of surfplot ([7467c20](https://github.com/RicardoRyn/plotfig/commit/7467c200f46af37a7ad0cac6aef464d1e24d9ef8))
* **deps:** vendor surfplot to lock specific commit 60c5000 ([f9ad75d](https://github.com/RicardoRyn/plotfig/commit/f9ad75dfaa9d2c81c0605e840c4804f00f5c0933))
* **matrix:** 改成返回None ([b7d1b8d](https://github.com/RicardoRyn/plotfig/commit/b7d1b8d8cabbc0e57bd3245baccbcb71a5edfda8))
* **plotfig:** update x_label_va default to 'top' ([779a907](https://github.com/RicardoRyn/plotfig/commit/779a907ca2c3d89f3496ac0b20425b6386d9c39b))
* **surface:** 修复函数并非仅返回fig的bug ([e0eb9f7](https://github.com/RicardoRyn/plotfig/commit/e0eb9f7fc2fba3ab02ca880c012445f22fd6c22d))
* **surface:** 修复当值为0的情况下，脑区不显示的bug ([ba792de](https://github.com/RicardoRyn/plotfig/commit/ba792dee52827fa5643adc48934e2155e7dcd1ad))


### Code Refactoring ♻️

* **bar:** enable dots by default and reduce size in single_bar ([487d8c8](https://github.com/RicardoRyn/plotfig/commit/487d8c8d56654b54dbc3321aedaa32500e178172))
* **bar:** mark string input for `test_method` as planned for deprecation ([e56d6d7](https://github.com/RicardoRyn/plotfig/commit/e56d6d7b79104b6079619b73158e21ee284a5304))
* **bar:** Remove the legacy `plot_one_group_violin_figure_old` function ([6d1316d](https://github.com/RicardoRyn/plotfig/commit/6d1316d3050279f849d5c941ff6280c0ce419145))
* **bar:** rename arguments in plot_one_group_bar_figure ([22a19cb](https://github.com/RicardoRyn/plotfig/commit/22a19cb35b46b334ee0498b740d085f3a0591dc8))
* **bar:** replace print with warnings.warn ([3560d64](https://github.com/RicardoRyn/plotfig/commit/3560d64bf41237cbbc9311eb380665133b803d7b))
* **bar:** 将 `test_method` 的字符串输入标记为即将弃用 ([e56d6d7](https://github.com/RicardoRyn/plotfig/commit/e56d6d7b79104b6079619b73158e21ee284a5304))
* **brain_connection:** reorganize imports and improve gif generation ([790f43b](https://github.com/RicardoRyn/plotfig/commit/790f43be2ffb29f4892d8eea32dcc298e745d55e))
* **circos:** Temporarily disable circos plot ([a96bb09](https://github.com/RicardoRyn/plotfig/commit/a96bb09cc799ce34785146f6bd855631ae1ad73a))
* **color:** rename gen_cmap to gen_white_to_color_cmap for clarity ([a1e17c1](https://github.com/RicardoRyn/plotfig/commit/a1e17c131947f934489df10bb0227f590f424e24))
* **corr/matrix:** function now returns Axes object ([e47cada](https://github.com/RicardoRyn/plotfig/commit/e47cada18a411fe28f7dc8a6ef62dea00acd3888))
* **corr:** change default ax title font size in correlation plots to 12 ([5aab9fe](https://github.com/RicardoRyn/plotfig/commit/5aab9fe082f05894379c90b7e7a4a5a3a4739c49))
* **plotfig:** add validation for single-element data groups and comprehensive tests ([4b72fcc](https://github.com/RicardoRyn/plotfig/commit/4b72fcccd9a5e8a32ab993f92b6e579e6db85315))
* **plotfig:** improve type hints for test_method and x_label_ha parameters ([d6fe349](https://github.com/RicardoRyn/plotfig/commit/d6fe349644a92c7ce89b980c7c67d36fc71ac2e3))
* **plotfig:** reorganize bar plotting modules and extract shared utilities ([db369f1](https://github.com/RicardoRyn/plotfig/commit/db369f1319f9fbe06ac07e0af5cae9841c82f176))
* **plotfig:** update default font sizes and colors in bar and correlation plots ([102f5e8](https://github.com/RicardoRyn/plotfig/commit/102f5e80f7590e480faeefa7ff39c9a8d8b0f94b))
* **plotting:** rename internal utility functions to public API ([5efabad](https://github.com/RicardoRyn/plotfig/commit/5efabadaf4767552f4ff544df39da933429714e1))
* **single_bar:** rename x_tick params ([fed3bfa](https://github.com/RicardoRyn/plotfig/commit/fed3bfaa28b67bf6fd089f3f4af5fb05a2cf6cbb))
* **src:** 重构代码，更加可读，易维护 ([d50e40d](https://github.com/RicardoRyn/plotfig/commit/d50e40d45a20b0c355553f1634eac9bdcca74d39))
* **surface:** Deprecate old functions ([d90dc92](https://github.com/RicardoRyn/plotfig/commit/d90dc927731cd369d2ac1cc0939556b13d54158c))
* **surface:** unify brain surface plotting with new plot_brain_surface_figure ([b566e23](https://github.com/RicardoRyn/plotfig/commit/b566e23cf435197dc4ca4da418f09cdc8641829d))
* **tests:** remove unused tests folder ([b4a2b69](https://github.com/RicardoRyn/plotfig/commit/b4a2b697ed9d5c976bf3cf5858f67d7033cc3aa3))
* **types:** replace Num type alias with explicit int | float ([cb8a179](https://github.com/RicardoRyn/plotfig/commit/cb8a17951759ffee232e50b6ddf76c48d5af8c66))
* **violin:** add dots_color and change default parameter for scatter points ([967ec00](https://github.com/RicardoRyn/plotfig/commit/967ec00585b965ad0e8db4ffb63b44715a1f40f0))

## [2.2.1](https://github.com/RicardoRyn/plotfig/compare/v2.2.0...v2.2.1) (2026-12-14)


### Bug Fixes 🔧

* **bar:** base y-axis range on drawn elements ([db94132](https://github.com/RicardoRyn/plotfig/commit/db9413236d0320aac284429478f25c082d847999))

## [2.2.0](https://github.com/RicardoRyn/plotfig/compare/v2.1.0...v2.2.0) (2026-12-14)


### Features ✨

* **plot:** add configurable interval segment count ([941cfa0](https://github.com/RicardoRyn/plotfig/commit/941cfa0ee8b33d69a6b3bf03ce8b841824bfa1b8))

## [2.1.0](https://github.com/RicardoRyn/plotfig/compare/v2.0.0...v2.1.0) (2026-11-04)


### Features ✨

* **plotfig:** support near-significant markers ([46011d2](https://github.com/RicardoRyn/plotfig/commit/46011d200298c7682abeeac6e2ad219ff0cee92d))

## [2.0.0](https://github.com/RicardoRyn/plotfig/compare/v1.22.1...v2.0.0) (2026-09-01)


### ⚠ BREAKING CHANGES

* **single_bar:** x_tick_fontsize and x_tick_rotation parameters are removed; use labels_fontsize and labels_rotation instead.

### Code Refactoring ♻️

* **single_bar:** rename x_tick params ([fed3bfa](https://github.com/RicardoRyn/plotfig/commit/fed3bfaa28b67bf6fd089f3f4af5fb05a2cf6cbb))

## [1.22.1](https://github.com/RicardoRyn/plotfig/compare/v1.22.0...v1.22.1) (2026-07-14)


### Bug Fixes 🔧

* **plotfig:** update x_label_va default to 'top' ([779a907](https://github.com/RicardoRyn/plotfig/commit/779a907ca2c3d89f3496ac0b20425b6386d9c39b))

## [1.22.0](https://github.com/RicardoRyn/plotfig/compare/v1.21.2...v1.22.0) (2026-07-14)


### Features ✨

* **single_bar:** add x_label_va parameter for vertical alignment ([5ff48a7](https://github.com/RicardoRyn/plotfig/commit/5ff48a79e5b4b1763f2c6d721257c58387c30002))

## [1.21.2](https://github.com/RicardoRyn/plotfig/compare/v1.21.1...v1.21.2) (2026-05-27)


### Code Refactoring ♻️

* **types:** replace Num type alias with explicit int | float ([cb8a179](https://github.com/RicardoRyn/plotfig/commit/cb8a17951759ffee232e50b6ddf76c48d5af8c66))

## [1.21.1](https://github.com/RicardoRyn/plotfig/compare/v1.21.0...v1.21.1) (2026-05-22)


### Code Refactoring ♻️

* **violin:** add dots_color and change default parameter for scatter points ([967ec00](https://github.com/RicardoRyn/plotfig/commit/967ec00585b965ad0e8db4ffb63b44715a1f40f0))

## [1.21.0](https://github.com/RicardoRyn/plotfig/compare/v1.20.0...v1.21.0) (2026-05-20)


### Features ✨

* **single_bar:** add box plot function ([c29009c](https://github.com/RicardoRyn/plotfig/commit/c29009cee4b82423672f1fa086f1a83b2d672008))

## [1.20.0](https://github.com/RicardoRyn/plotfig/compare/v1.19.0...v1.20.0) (2026-05-13)


### Features ✨

* **correlation:** improve type hints and add dots_edgecolor parameter ([4e3707c](https://github.com/RicardoRyn/plotfig/commit/4e3707c7c3cca8a03298eed8edf61b012dead7e0)), closes [#78](https://github.com/RicardoRyn/plotfig/issues/78)
* **single_bar/violin:** add support for custom scatter dot markers ([80145c5](https://github.com/RicardoRyn/plotfig/commit/80145c567b427939e63fea3044231aaf236c8b50)), closes [#76](https://github.com/RicardoRyn/plotfig/issues/76)

## [1.19.0](https://github.com/RicardoRyn/plotfig/compare/v1.18.1...v1.19.0) (2026-05-10)


### Features ✨

* **single_bar/violin:** add dots_alpha parameter for scatter transparency ([aa5eef1](https://github.com/RicardoRyn/plotfig/commit/aa5eef104f74c259b051175832517b5cbe0af562))
* **single_bar:** add errorbar customization and upper-only mode ([57100b3](https://github.com/RicardoRyn/plotfig/commit/57100b302eeb6a5009da33ce296980f71b94b766))

## [1.18.1](https://github.com/RicardoRyn/plotfig/compare/v1.18.0...v1.18.1) (2026-05-07)


### Code Refactoring ♻️

* **plotfig:** improve type hints for test_method and x_label_ha parameters ([d6fe349](https://github.com/RicardoRyn/plotfig/commit/d6fe349644a92c7ce89b980c7c67d36fc71ac2e3))

## [1.18.0](https://github.com/RicardoRyn/plotfig/compare/v1.17.0...v1.18.0) (2026-05-04)


### Features ✨

* **plotfig:** add data-only mode to brain_surface and improve type hints in bar plots ([dc8d039](https://github.com/RicardoRyn/plotfig/commit/dc8d0394b9d43e1cc3cc35f61a9e0054b51954ac))

## [1.17.0](https://github.com/RicardoRyn/plotfig/compare/v1.16.0...v1.17.0) (2026-03-25)


### Features ✨

* **plotfig:** add mean point and median line to single bar plots ([485a1c4](https://github.com/RicardoRyn/plotfig/commit/485a1c494376e5346e802a449b58fe01701d1d35))

## [1.16.0](https://github.com/RicardoRyn/plotfig/compare/v1.15.0...v1.16.0) (2026-03-05)


### Features ✨

* **surface:** add support for plotting only left or right hemisphere ([b128766](https://github.com/RicardoRyn/plotfig/commit/b128766a39b75fae9b3dc9d2b8bd613f77bd7d10))


### Code Refactoring ♻️

* **bar:** enable dots by default and reduce size in single_bar ([487d8c8](https://github.com/RicardoRyn/plotfig/commit/487d8c8d56654b54dbc3321aedaa32500e178172))

## [1.15.0](https://github.com/RicardoRyn/plotfig/compare/v1.14.3...v1.15.0) (2026-01-24)


### Features ✨

* **brain-surface:** add CHARM4 atlas support for macaque species ([ec300f3](https://github.com/RicardoRyn/plotfig/commit/ec300f3613a36fe624a122dfd34808b06616bc47))


### Code Refactoring ♻️

* **plotfig:** add validation for single-element data groups and comprehensive tests ([4b72fcc](https://github.com/RicardoRyn/plotfig/commit/4b72fcccd9a5e8a32ab993f92b6e579e6db85315))

## [1.14.3](https://github.com/RicardoRyn/plotfig/compare/v1.14.2...v1.14.3) (2026-01-19)


### Bug Fixes 🔧

* **deps:** vendor surfplot to lock specific commit 60c5000 ([f9ad75d](https://github.com/RicardoRyn/plotfig/commit/f9ad75dfaa9d2c81c0605e840c4804f00f5c0933))

## [1.14.2](https://github.com/RicardoRyn/plotfig/compare/v1.14.1...v1.14.2) (2026-01-19)


### Bug Fixes 🔧

* **deps:** pin surfplot to 0.3.0rc0 and add uv workspace config ([b6e179f](https://github.com/RicardoRyn/plotfig/commit/b6e179faf878027d983239d14418f8b5ad4d6053))

## [1.14.1](https://github.com/RicardoRyn/plotfig/compare/v1.14.0...v1.14.1) (2026-01-19)


### Bug Fixes 🔧

* **deps:** update surfplot dependency and gitignore ([fc4c04b](https://github.com/RicardoRyn/plotfig/commit/fc4c04bc04dfe5f7c23aebc4566ba2acb87f332f))


### Code Refactoring ♻️

* **plotting:** rename internal utility functions to public API ([5efabad](https://github.com/RicardoRyn/plotfig/commit/5efabadaf4767552f4ff544df39da933429714e1))

## [1.14.0](https://github.com/RicardoRyn/plotfig/compare/v1.13.0...v1.14.0) (2025-12-19)


### Features ✨

* **correlation:** add ci_color parameter and update default y_format ([6070f94](https://github.com/RicardoRyn/plotfig/commit/6070f943051a50fc372f38bbc4184300c8c9fd48))


### Code Refactoring ♻️

* **color:** rename gen_cmap to gen_white_to_color_cmap for clarity ([a1e17c1](https://github.com/RicardoRyn/plotfig/commit/a1e17c131947f934489df10bb0227f590f424e24))
* **plotfig:** reorganize bar plotting modules and extract shared utilities ([db369f1](https://github.com/RicardoRyn/plotfig/commit/db369f1319f9fbe06ac07e0af5cae9841c82f176))
* **plotfig:** update default font sizes and colors in bar and correlation plots ([102f5e8](https://github.com/RicardoRyn/plotfig/commit/102f5e80f7590e480faeefa7ff39c9a8d8b0f94b))

## [1.13.0](https://github.com/RicardoRyn/plotfig/compare/v1.12.1...v1.13.0) (2025-12-08)


### Features ✨

* **bar:** add customizable y_base and interval for significance annotations ([b544985](https://github.com/RicardoRyn/plotfig/commit/b544985ac29208885c9ef24d80c30bd17ce25e05)), closes [#61](https://github.com/RicardoRyn/plotfig/issues/61)

## [1.12.1](https://github.com/RicardoRyn/plotfig/compare/v1.12.0...v1.12.1) (2025-11-24)


### Code Refactoring ♻️

* **brain_connection:** reorganize imports and improve gif generation ([790f43b](https://github.com/RicardoRyn/plotfig/commit/790f43be2ffb29f4892d8eea32dcc298e745d55e))

## [1.12.0](https://github.com/RicardoRyn/plotfig/compare/v1.11.0...v1.12.0) (2025-11-23)


### Features ✨

* **matrix:** add xlabel and ylabel parameters for axis labels ([2bea2b0](https://github.com/RicardoRyn/plotfig/commit/2bea2b0338bbc13a8186592559b11bc081a999e2)), closes [#56](https://github.com/RicardoRyn/plotfig/issues/56)

## [1.11.0](https://github.com/RicardoRyn/plotfig/compare/v1.10.0...v1.11.0) (2025-11-22)


### Features ✨

* **correlation:** add axis limits ([0484b2b](https://github.com/RicardoRyn/plotfig/commit/0484b2bb81018ead5d253ead263dddd7f716291f)), closes [#53](https://github.com/RicardoRyn/plotfig/issues/53)

## [1.10.0](https://github.com/RicardoRyn/plotfig/compare/v1.9.0...v1.10.0) (2025-11-19)


### Features ✨

* **data:** add human and macaque flat brain surface data ([86c56b6](https://github.com/RicardoRyn/plotfig/commit/86c56b6d556f62e087ff37cb515c927596f83afe))
* **surface:** add flat surface support and sulcal data ([fd64707](https://github.com/RicardoRyn/plotfig/commit/fd6470774b83fd97de96fba3fc60e73cc56fa1e0))

## [1.9.0](https://github.com/RicardoRyn/plotfig/compare/v1.8.1...v1.9.0) (2025-11-12)


### Features ✨

* **connection:** add batch image cropping and GIF creation utilities ([f6554aa](https://github.com/RicardoRyn/plotfig/commit/f6554aaac27549428b10646d11a646b93ce389af))

## [1.8.1](https://github.com/RicardoRyn/plotfig/compare/v1.8.0...v1.8.1) (2025-10-29)


### Bug Fixes 🔧

* **bar:** fix the statistic line color not displaying as expected ([25338dd](https://github.com/RicardoRyn/plotfig/commit/25338dd2322b9bb88297b44a22c67a6b0d92a4cf))

## [1.8.0](https://github.com/RicardoRyn/plotfig/compare/v1.7.0...v1.8.0) (2025-09-10)


### Features ✨

* **circos:** add support for changing node label orientation via `node_label_orientation` ([abb7746](https://github.com/RicardoRyn/plotfig/commit/abb77465b33ea91d1a23592436b27d400799995f))


### Bug Fixes 🔧

* **bar:** remove leftover debug print in bar functions ([37f6f4c](https://github.com/RicardoRyn/plotfig/commit/37f6f4cfe55ed7ad0578040838f09f5966ce89cf))

## [1.7.0](https://github.com/RicardoRyn/plotfig/compare/v1.6.1...v1.7.0) (2025-09-09)


### Features ✨

* **bar:** allow single-group bar plots to optionally show dots ([de2a2bb](https://github.com/RicardoRyn/plotfig/commit/de2a2bb5ab846041b380cf6225002575beb0406a))

## [1.6.1](https://github.com/RicardoRyn/plotfig/compare/v1.6.0...v1.6.1) (2025-09-07)


### Bug Fixes 🔧

* **circos:** prevent type warning from type annotations ([b3552da](https://github.com/RicardoRyn/plotfig/commit/b3552dafd21fe72d9a294e0a52b8dc286d6a108e))

## [1.6.0](https://github.com/RicardoRyn/plotfig/compare/v1.5.1...v1.6.0) (2025-09-06)


### Features ✨

* **circos:** Implement a new method for drawing circos plots ([ebf3352](https://github.com/RicardoRyn/plotfig/commit/ebf3352491566817fc6202c1a9323e9f6e8a323a))
* **utils:** Add several utility functions ([b59f2a4](https://github.com/RicardoRyn/plotfig/commit/b59f2a49a6683e8ce942f47a2adc2a79a94e6f84))


### Bug Fixes 🔧

* **bar:** fix bug causing multi_bar plot failure ([a797006](https://github.com/RicardoRyn/plotfig/commit/a797006ed7b0598f65ff14f29d1c4c0280b1d811))
* **connec:** Fix color bug caused by integer values ([b104c1f](https://github.com/RicardoRyn/plotfig/commit/b104c1f985c4aeaf1576c716fc1f0b7725774e26))


### Code Refactoring ♻️

* **circos:** Temporarily disable circos plot ([a96bb09](https://github.com/RicardoRyn/plotfig/commit/a96bb09cc799ce34785146f6bd855631ae1ad73a))
* **corr/matrix:** function now returns Axes object ([e47cada](https://github.com/RicardoRyn/plotfig/commit/e47cada18a411fe28f7dc8a6ef62dea00acd3888))
* **corr:** change default ax title font size in correlation plots to 12 ([5aab9fe](https://github.com/RicardoRyn/plotfig/commit/5aab9fe082f05894379c90b7e7a4a5a3a4739c49))
* **surface:** Deprecate old functions ([d90dc92](https://github.com/RicardoRyn/plotfig/commit/d90dc927731cd369d2ac1cc0939556b13d54158c))

## [1.5.1](https://github.com/RicardoRyn/plotfig/compare/v1.5.0...v1.5.1) (2025-08-11)


### Bug Fixes

* **connec:** fix issue with line_color display under color scale ([83d46d7](https://github.com/RicardoRyn/plotfig/commit/83d46d7031c49a455ab2648a92193ae5278750f4))


### Code Refactoring

* **bar:** Remove the legacy `plot_one_group_violin_figure_old` function ([6d1316d](https://github.com/RicardoRyn/plotfig/commit/6d1316d3050279f849d5c941ff6280c0ce419145))

## [1.5.0](https://github.com/RicardoRyn/plotfig/compare/v1.4.0...v1.5.0) (2025-08-07)


### Features

* **bar:** support combining multiple statistical test methods ([34b6960](https://github.com/RicardoRyn/plotfig/commit/34b6960ff705468154bc5fbf75b9917ba8ac64fd))
* **connec:** Add `line_color` parameter to customize connection line colors ([e4de41e](https://github.com/RicardoRyn/plotfig/commit/e4de41effe495767cde0980ce5e2cee458d8b3a8))


### Code Refactoring

* **bar:** mark string input for `test_method` as planned for deprecation ([e56d6d7](https://github.com/RicardoRyn/plotfig/commit/e56d6d7b79104b6079619b73158e21ee284a5304))

## [1.4.0](https://github.com/RicardoRyn/plotfig/compare/v1.3.3...v1.4.0) (2025-07-30)


### Features

* **bar:** support color transparency adjustment via `color_alpha` argument ([530980d](https://github.com/RicardoRyn/plotfig/commit/530980dc346a338658d8333bb274004fcaac8d7d))

## [1.3.3](https://github.com/RicardoRyn/plotfig/compare/v1.3.2...v1.3.3) (2025-07-29)


### Bug Fixes

* **bar**: handle empty significance plot without error

## [1.3.2](https://github.com/RicardoRyn/plotfig/compare/v1.3.1...v1.3.2) (2025-07-29)


### Bug Fixes

* **deps**: use the correct version of surfplot

## [1.3.1](https://github.com/RicardoRyn/plotfig/compare/v1.3.0...v1.3.1) (2025-07-28)


### Bug Fixes

* **deps**: update surfplot dependency info to use GitHub version

## [1.3.0](https://github.com/RicardoRyn/plotfig/compare/v1.2.1...v1.3.0) (2025-07-28)


### Features

* **bar**: add one-sample t-test functionality


### Bug Fixes

* **bar**: isolate random number generator inside function


### Code Refactoring

* **surface**: unify brain surface plotting with new plot_brain_surface_figure
* **bar**: replace print with warnings.warn
* **bar**: rename arguments in plot_one_group_bar_figure
* **tests**: remove unused tests folder

## [1.2.1](https://github.com/RicardoRyn/plotfig/compare/v1.2.0...v1.2.1) (2025-07-24)


### Bug Fixes

* **bar**: rename `y_lim_range` to `y_lim` in `plot_one_group_bar_figure`

## [1.2.0](https://github.com/RicardoRyn/plotfig/compare/v1.1.0...v1.2.0) (2025-07-24)


### Features

* **violin**: add function to plot single-group violin fig


### Bug Fixes

* **matrix**: changed return value to None

## [1.1.0](https://github.com/RicardoRyn/plotfig/compare/v1.0.0...v1.1.0) (2025-07-21)


### Features

* **corr**: allow hexbin to show dense scatter points in correlation plot
* **bar**: support gradient color bars and now can change border color

## 1.0.0 (2025-07-03)


### Features

* **bar**: support plotting single-group bar charts with statistical tests
* **bar**: support plotting multi-group bars charts
* **corr**: support combined sactter and line correlation plots
* **matrix**: support plotting matrix plots (i.e. heatmaps)
* **surface**: support brain region plots for human, chimpanzee and macaque
* **circos**: support brain connectivity circos plots
* **connection**: support glass brain connectivity plots


### Bug Fixes

* **surface**: fix bug where function did not retrun fig only
* **surface**: fix bug where brain region with zero values were not displayed


### Code Refactoring

* **src**: refactor code for more readability and maintainability
