# ChatImage Continued

CoGitOwl 维护的 ChatImage 分支，保留 kitUIN 的版权与 MIT 许可证。开发分支为 [`continued/1.19-26.4.1`](https://github.com/cogitowl/ChatImage/tree/continued/1.19-26.4.1)。

Fabric 覆盖 Minecraft Java 1.19–26.4.1，Quilt 覆盖 1.19–26.2。Fabric 26.2、26.3、26.4、26.4.1 使用 kitUIN 上游适配源码。 [上游提交](https://github.com/kitUIN/ChatImage/commit/da9a5fbc6df6000eca342d9905c701135575b3a7)

## 版本与验证

Fabric 有 22 个构建目标，Quilt 有 19 个，共 41 个发行包。详细状态见 [`maintenance/targets.json`](maintenance/targets.json)。

| 安装包中的游戏版本标记 | 选择安装包时使用的游戏版本 |
| --- | --- |
| 1.19、1.19.1、1.19.2、1.19.3、1.19.4 | 各自对应版本 |
| 1.20 | 1.20、1.20.1、1.20.2 |
| 1.20.3 | 1.20.3、1.20.4 |
| 1.20.5 | 1.20.5、1.20.6 |
| 1.21 | 1.21、1.21.1 |
| 1.21.2 | 1.21.2、1.21.3 |
| 1.21.4、1.21.5 | 各自对应版本 |
| 1.21.6 | 1.21.6、1.21.7、1.21.8 |
| 1.21.9 | 1.21.9、1.21.10 |
| 1.21.11、26.1、26.1.1、26.1.2、26.2 | 各自对应版本 |
| 26.3、26.4、26.4.1 | 各自对应版本，适用于 Fabric |

同一包声明多个补丁版本的范围继承自上游，不表示已在每个补丁版本逐一运行。1.19 与 1.19.1 的聊天接口不同，本分支为 1.19 单独生成包，并收窄 1.19.1 的声明范围。

1.19.2、1.19.3、1.19.4 继承的元数据使用较宽的 `~` 版本条件；请仍按表中的精确版本选择包。

Fabric 26.2、26.3、26.4、26.4.1 使用 Fabric Loader 0.20.1 分别重新构建，并通过客户端启动、Mixin 审计、旧版悬浮事件解码、PNG 纹理注册及悬浮图片渲染测试。全版本压缩包复用上一版其余 37 个安装包，并与上一版公布的 SHA-256 核对。

旧版客户端验证记录见 [上一版 Release](https://github.com/cogitowl/ChatImage/releases/tag/v1.4.8-continued.1)。

## 安装

按上表选择游戏版本，再选择文件名以 `+fabric.jar` 或 `+quilt.jar` 结尾的包。每个游戏实例的 `mods` 文件夹只安装一个对应的 ChatImage 包，不能把整个压缩包中的所有 JAR 一起放进去。

1.19–1.20.4 使用 Java 17，1.20.5–1.21.11 使用 Java 21，26.x 使用 Java 25。安装对应游戏版本的 Fabric 或 Quilt Loader；Quilt 验证使用 0.30.1。

Fabric 26.2–26.4.1 需要 Fabric Loader 0.20.1 或更新版本，发行包内置所需的 Fabric API 模块。Fabric 26.1–26.1.2 和 Quilt 26.x 需要单独安装对应游戏版本的完整 Fabric API。旧版内置所需的 Fabric API 模块、ChatImageCode 和 ActionLib。

Mod Menu 为可选配置入口，也可通过 End 键打开设置。不要安装 `-sources.jar`、开发 JAR 或 `ChatImage-smoke-*.jar`。

## 构建与测试

旧版先在仓库根目录使用 Java 21 运行 `bash init.sh` 生成源码，再进入对应的 `fabric/fabric-*` 目录：

```sh
bash gradlew build            # Fabric
bash gradlew build -Pquilt    # Quilt
bash gradlew runSmoke         # Fabric 客户端测试
bash gradlew runSmoke -Pquilt # 实际 Quilt 客户端测试
```

旧版发行包位于 `ChatImage-jar/<模组版本>/`。编译输出按游戏版本使用 Java 17 或 21。

Fabric 26.2–26.4.1 在仓库根目录运行 `bash init.sh` 后，使用 Java 25 进入对应的 `fabric/fabric-<游戏版本>` 目录运行 `bash gradlew build`。发行包位于 `ChatImage-jar/<模组版本>/`。

Fabric 26.1–26.1.2 和 Quilt 26.x 使用 Java 25，进入对应的 `modern/fabric-<游戏版本>` 或 `modern/quilt-<游戏版本>`：

```sh
bash gradlew build
bash gradlew runSmoke
```

这些项目的发行包位于各自的 `build/libs/`。客户端测试结束时写入 `run-smoke/smoke-result.txt`，结果缺失或未以 `OK:` 开头时任务失败。

在仓库根目录使用 `python3 maintenance/collect_artifacts.py --loader fabric --target 26.2` 收集一个可安装包及其 SHA-256；`--loader` 只接受 `fabric`、`quilt`。

完整压缩包可在构建各目标后运行 `python3 maintenance/package_release.py --output dist/ChatImage-Continued-Fabric-Quilt.zip` 生成。该命令按维护清单收集发行包、核对版本声明并附上安装说明和校验文件。

## 后续维护

`version-overlays/fabric-26.x` 放置上游 26.x 的共用代码，各游戏版本目录处理接口差异。`modern/` 保留已有的 Fabric 26.1 系列和 Quilt 26.x 构建项目。

`.github/workflows/continued.yml` 只构建 Fabric / Quilt。上游工作流保存在 `maintenance/upstream-workflows/`，不再执行。当前 fork 的 GitHub Actions 因账号 billing lock 无法启动，需要解除账号限制后才能使用云端构建。

后续正式版通过本次 Codex 任务每周三 10:00（Asia/Shanghai）的维护检查跟进，仅考虑 Fabric / Quilt。发现变化后继续适配和验证，有结果或实质性阻碍时通知。该维护任务依赖本地电脑和应用运行，不保证新游戏正式版发布当天完成适配。
