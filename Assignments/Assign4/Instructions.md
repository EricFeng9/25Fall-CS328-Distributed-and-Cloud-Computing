## 作业 4：探索 Kubernetes

**课程：CS328 - Distributed and Cloud Computing**  
**截止时间：2025 年 12 月 28 日 23:59**

### 1 引言
在本次作业中，你需要使用 Kind 搭建一个本地 Kubernetes（K8s）集群。在该 K8s 集群上，你将配置简单的部署，并体验不同的 Pod 调度方式。你将使用命令行客户端 `kubectl` 与 K8s 集群交互。

### 2 任务概览
共 3 个任务，其中前两个与 K8s 相关，最后一个为云计算的可选加分题。

#### 2.1 任务 0：K8s 部署与服务
1) 复用之前“反向代理-负载均衡”实验中的 RESTful API Python Flask 服务器实现，修改根路径 `/` 的返回内容，包含：
   - Pod 名称
   - Pod IP
   - 节点名称（Pod 所在节点）
2) Flask 服务器需支持优雅停机（graceful shutdown），可参考相关博客。
3) 为修改后的 Flask 服务器编写 Dockerfile，手动构建镜像，并为镜像打版本 tag（如 `1.0.0`）。
4) 使用 Kind 创建 4 节点集群（1 控制平面 + 3 工作节点），将集群配置写入 YAML。
   - 注意：Kind 节点在容器内运行，若需在节点上使用本地 Docker 镜像，需将镜像导入 Kind 集群，可参考官方文档。
5) 使用声明式对象配置编写 YAML，包含：
   - 1 个 K8s Deployment，管理 4 个 Pod 副本（每个副本 1 个 Flask 服务器）
   - 1 个 K8s Service，将部署暴露给集群内节点
   - 应用配置后，在控制平面节点访问该服务，发送多次请求，观察服务如何分发请求
6) 手动删除一个服务器 Pod，使用 `kubectl` 分析发生了什么。
7) 在 Flask 服务器中新增 `greet-with-info` API（如 `/chat/{username}`），重新构建镜像并使用新版本 tag（如 `1.0.1`），通过更新镜像版本滚动升级现有部署。
   - 使用 `kubectl describe` 查看 rollout 事件/操作，结合 `maxUnavailable` 和 `maxSurge` 解释为何如此处理，并验证新 API 已生效。

需提交内容：
- `flask_app/` 目录：
  - 服务器源码：`app.py`
  - 构建上下文：`requirements.txt`、`Dockerfile`
- `t0/` 目录（任务 0）：
  - Kind 集群配置：`kind-config.yaml`
  - K8s 资源配置：`t0.yaml`

报告需简述执行步骤（命令与操作），必要时附截图。

#### 2.2 任务 1：K8s Pod 调度
复用任务 0 中的更新版 Flask 服务器（含 2 个 API）。使用 Kind 创建 6 节点集群（1 控制平面 + 5 工作节点），将配置写入 YAML。节点已预设如下标签与污点：

- 工作节点标签：
  - Worker1: `usage=normal`
  - Worker2: `usage=normal`, `capability=powerful`
  - Worker3: `usage=normal`, `capability=powerful`
  - Worker4: `usage=backup`
  - Worker5: `usage=backup`
- 工作节点污点：
  - Worker1: 无
  - Worker2: 无
  - Worker3: 若 Pod 不容忍 `class=vip`，则不可调度至此
  - Worker4: 无
  - Worker5: 无

使用声明式对象配置编写 YAML，包含：
- 1 个 K8s Deployment（初始副本数设为 1），每个副本 1 个 Flask 服务器
- 1 个 K8s Service，将部署暴露给集群内节点

部署需满足：
1) Pod 反亲和：多个副本不应部署到同一节点  
2) 首选加权节点亲和：若有强性能节点优先部署；否则部署到非备份节点；否则回退到备份节点

应用配置后，从 1 个副本开始，使用 `kubectl scale` 逐步扩容至 5 个，使用 `kubectl get` 和 `kubectl describe` 记录并分析调度结果。在报告中说明当副本数为 5 时是否全部分布到 5 个工作节点；若否，在保持 Kind 配置与原有约束不变的前提下，改进部署配置，使 5 个副本可分布到 5 个不同的工作节点。

需提交内容：
- `t1/` 目录（任务 1）：
  - Kind 集群配置：`kind-config.yaml`
  - K8s 资源配置：`t1.yaml`

报告需简述执行步骤（命令与操作），必要时附截图。

#### 2.3 可选加分：未来云计算实验建议
在报告中为未来的云计算实验集思广益：希望学习哪些主题、想尝试何种实验形式等。内容的连贯性、普遍性与可行性将决定最多 5 分的加分；若总分超过 100 分，加分会按比例折算计入总成绩。

### 3 提交要求
- 提交源代码与报告（使用给定模板）并导出为 PDF。  
- 打包为 `SID_NAME_A4.zip`（SID 为学号，NAME 为拼音，如 `11710106_ZhangSan_A4.zip`）。  
- 所有文本须为英文；严禁抄袭。
