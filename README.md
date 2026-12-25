# outline-adapter

Outline 团队 Wiki 知识库（从 AXY520/lazycat-autopublish 灰度迁移试点）。

- **商店包名**：`cloud.lazycat.app.outline`
- **上游项目**：https://github.com/outline/outline
- **镜像来源**：`docker.io/outlinewiki/outline:{source_version}`（固定 sidecar: `redis`, `postgres`）
- **发布引擎**：`lazycat-adapter/lazycat-action@v1`（`compat_check: strict`）
