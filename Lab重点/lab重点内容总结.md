这份分布式与云计算 Lab 考试重点知识点整理是基于实验课件截图及录音内容的详细汇总。内容按图片名称顺序排列，重点部分已标注 **⭐**。

---

### Lab 1: MPI 基础

#### lab1-1: MPI 进程 (MPI – Process) ⭐
*   **知识点讲解**：
    
    *   **MPI 通信器 (MPI communicators)**：定义了一组可以相互通信的进程集合，也称为“邻域” (neighbourhoods)。
    *   **Rank**：进程在通信器中的唯一标识符，类似于“家庭住址” (house addresses)。
    *   **MPI_COMM_WORLD**：这是默认的通信器（communicator)，包含应用程序启动时产生的所有 MPI 进程。
    *   用户可以定义自定义通信器，只包含进程的一个子集，用于管理复杂的通信模式。
* **重要示意图**：图片右侧展示了进程组与 Rank 的映射关系图，以及 `MPI_COMM_WORLD` 与子集通信器 (`comm1`, `comm2`) 的层级结构图。

  <img src="./assets/image-20251229190744126.png" alt="image-20251229190744126" style="zoom: 67%;" />

---

### Lab 2: MPI 通信模式

#### lab2-1 至 lab2-6: MPI 通信模式 (MPI Communication Modes) ⭐
*   **知识点讲解**：
    *   **Locality (局部性)**：
        *   **Local (本地)**：过程的完成仅取决于本地进程。
        *   **Non-local (非本地)**：过程的完成需要与其他进程交互(interact with other processes)。
    *   **具体模式**：
        1. **标准模式 (Standard mode)**：由 MPI 决定是否**缓存(buffered)数据**。它是**非本地的**。
        2. **缓存模式 (Buffered mode)**：使用 `MPI_Bsend`。数据**总是拷贝到提供的缓冲区**并**立即返回**，发送由 MPI 在后台完成。它是**本地的**。
        
           ![image-20251229191030596](./assets/image-20251229191030596.png)
        3. **同步模式 (Synchronous mode)**：使用 `MPI_Ssend`。只有当接收方开始接收消息时才返回，需要进程间的“握手” (handshake)。它是**非本地的**。
        
           ![image-20251229191037571](./assets/image-20251229191037571.png)
        4. **就绪模式 (Ready mode)**：使用 `MPI_Rsend`。假设接收方已处于就绪状态，否则会报错。它是**非本地的**。
        
           ![image-20251229191119044](./assets/image-20251229191119044.png)

#### lab2-7 至 lab2-8: 集合通信 (Collective Communication) ⭐
*   **知识点讲解**：
    *   集合通信是指多个进程之间的通信，是分布式系统的“核心” (bread and butter)。
    *   **模式分类**：一对多 (1-N)、多对一 (N-1)、多对多 (N-N)。在 1-N 和 N-1 中，“1” 的进程被称为 **Root**。
    *   **核心函数**：
        *   `MPI_Barrier`：同步锁。
        *   `MPI_Bcast`：广播消息到所有进程。
        *   `MPI_Scatter`：将数据拆分并分发给所有进程。
        *   `MPI_Gather`：从所有进程接收消息并汇总。

---

### Lab 3: 并行算法与高级集合通信

#### lab3-1: 并行化计算 - 归并排序 (Parallelized Merge Sort) ⭐
* **知识点讲解**：归并排序是典型的“分而治之”算法。并行化的核心是将未排序列表分发 (**Scatter**) 到各进程，各进程独立排序后再合并 (**Merge**)。

  ![image-20251229191250103](./assets/image-20251229191250103.png)

#### lab3-2 至 lab3-5: N-N 通信函数
*   **知识点讲解**：
    * **MPI_Reduce**：计算结果汇总到 Root。内置操作包括 `MPI_MAX`, `MPI_MIN`, `MPI_SUM` 等。
    
      <img src="./assets/image-20251229191345812.png" alt="image-20251229191345812" style="zoom:67%;" />
    * **MPI_Allreduce**：计算结果广播给所有进程。
    
      <img src="./assets/image-20251229191356866.png" alt="image-20251229191356866" style="zoom:67%;" />
    * **Scan**：前缀和操作，每个进程获取前 $k$ 项的结果。
    
      <img src="./assets/image-20251229191413857.png" alt="image-20251229191413857" style="zoom:67%;" />
    * **AllToAll**：每个进程向所有其他进程发送/接收数据，本质上是**转置操作 (Transpose operation)**。
    
      <img src="./assets/image-20251229191423736.png" alt="image-20251229191423736" style="zoom:67%;" />
* **重要示意图**：**lab3-5** 包含一张**极其重要的汇总图**，通过方格图演示了上述所有集合通信函数的数据流向。

  ![image-20251229191324883](./assets/image-20251229191324883.png)

---

### Lab 4: API 与微服务

#### lab4-1 至 lab4-2: API 架构模式 ⭐
*   **知识点讲解**：API 是软件组件间通过协议进行通信的机制。
    
    * **RESTful API**：目前 Web 服务**最流行**的架构，基于 HTTP 标准，处理 JSON/XML 数据。
    
      ![image-20251229191758984](./assets/image-20251229191758984.png)

#### lab4-3 至 lab4-6: 微服务 (Microservices) ⭐
*   **知识点讲解**：微服务是一组**松耦合 (Loosely coupled)**、细粒度的服务集合。
    *   **特性**：跨平台/语言支持、**Cloud Ready**（易于封装进容器）。
    
    *   **gRPC**：目前微服务中非常流行的架构。
    
        ![image-20251229191856784](./assets/image-20251229191856784.png)

---

### Lab 5: RPC 与 RMI

#### lab5-1 至 lab5-2: 远程过程调用 (RPC) ⭐
*   **知识点讲解**：
    *   **核心原则**：远程服务 (**serve remotely**)、调用时如同本地调用 (**invoke as if it were local**)。
    *   **组件职责**：
        *   **Client/Server Stub**：负责参数的序列化与反序列化。
        *   **Proxy**：客户端的本地代理。
    
    <img src="./assets/image-20251229192009621.png" alt="image-20251229192009621" style="zoom:67%;" />

---

### Lab 6: 序列化与 gRPC 进阶

#### lab6-1 至 lab6-3: 序列化 (Serialization) ⭐
*   **知识点讲解**：
    *   **文本型**：JSON (键值对)、XML (标签型)。
    *   **二进制型**：**Protobuf (Protocol Buffers)**。优点是存储紧凑、解析快、支持跨语言 IDL 以及代码自动生成。

#### lab6-4 至 lab6-7: gRPC 特性 ⭐
*   **知识点讲解**：基于 **HTTP/2** 传输。
    
    * **流式传输 (Streaming)**：允许在**单个 RPC** 调用中发送**多个消息**（服务端流、客户端流、双向流）。
    
      ![image-20251229192141816](./assets/image-20251229192141816.png)
    * **多路复用 (Multiplexing)**：在**单个 HTTP/2 连接**上并发处理**多个不同的 RPC 调用**。
    
      <img src="./assets/image-20251229192242938.png" alt="image-20251229192242938" style="zoom:67%;" />

---

### Lab 7: REST 架构

#### lab7-1 至 lab7-3: REST 指导原则 ⭐
*   **知识点讲解**：REST 是一种架构风格。
    
    <img src="./assets/image-20251229192409797.png" alt="image-20251229192409797" style="zoom:67%;" />
    
    *   **6 大准则**：最重要的准则是**无状态 (Stateless)**。
        *   Client-Server
        *   **Stateless**
        *   Cacheable
        *   Uniform Interface
        *   Layered System
        *   Code on Demand(Optional)
* **重要示意图**：**lab7-2** 提供了一张 **RESTful API vs. gRPC** 的详细对比表格。

  ![image-20251229192506115](./assets/image-20251229192506115.png)

---

### Lab 8: 代理与其它架构

#### lab8-1 至 lab8-2: 代理 (Proxy)
* **正向代理 (Forward Proxy)**：坐在客户端前面，代表客户端向互联网发请求。

  *   **Why Proxy?** 
      *   Access Control & Security 
      *   Privacy & Anonymity 
      *   Content Caching & Filtering
      *   Monitoring & Logging
      *   Transparency


  <img src="./assets/image-20251229192616190.png" alt="image-20251229192616190" style="zoom:67%;" />

  <img src="./assets/image-20251229192633746.png" alt="image-20251229192633746" style="zoom:67%;" />

* **反向代理 (Reverse Proxy)**：坐在服务器前面，负责**负载均衡 (Load Balancing)** 和安全防御。

  *   **Why Reverse Proxy?**
      *   **Load Balancing**
      *   **Access Control & Security**: e.g. DDos
      *   Content Caching & Filtering
      *   Monitoring & Logging
      *   SSL Encryption Offloading


  <img src="./assets/image-20251229192650203.png" alt="image-20251229192650203" style="zoom: 80%;" />

  <img src="./assets/image-20251229192707391.png" alt="image-20251229192707391" style="zoom:80%;" />

---
#### lab8-3 至 lab8-7: 其它 API 架构（SOAP / GraphQL / WebSocket / Webhook / Summary） ⭐

*   **SOAP**：
    
    *   使用 XML 消息与预定义合同（WSDL），适用于企业级、需要严格接口和类型约束的场景。消息格式冗长且较为复杂。
    *   可通过 Postman 或浏览器在服务 URL 后追加 `?WSDL` 查看接口定义，便于自动生成客户端 Stub。

*   **GraphQL (lab8-4.png)**：
    *   客户端可以在单次请求中精确声明需要的字段，减少网络开销，适合复杂数据需求和前端聚合场景。
    *   由 schema 定义类型与 resolver，典型流程为客户端发送 query -> server 按 schema 返回精确 JSON。
    
*   **WebSocket (lab8-5.png)**：
    *   提供双向、低延迟、持久连接，适用于实时聊天、在线游戏、行情推送等场景。
    *   核心流程为将初始 HTTP 请求升级（Upgrade）为 WebSocket 连接，随后双方可互相 push 数据。
    
*   **Webhook (lab8-6.png)**：
    *   事件驱动的异步回调机制：当外部事件发生时，服务向预先配置的 URL 主动 POST 数据。
    *   常用于 GitHub、CI/CD、第三方服务通知等场景，可以用 `webhook.site` 之类工具进行调试和验证。
    
*   **⭐总结图 (lab8-7.png)**：
    
    ![image-20251229193429112](./assets/image-20251229193429112.png)
    
    *   对比了 Reverse Proxy 的优势（负载均衡、接入控制、缓存、监控、SSL 卸载）并给出不同 API 架构的适用场景对照。
    *   选择合适架构时应权衡：实时性（WebSocket） vs 可组合性与灵活查询（GraphQL） vs 严格契约（SOAP） vs 事件驱动（Webhook）。

---

### Lab 9: Hadoop 与 MapReduce

#### lab9-1: Hadoop 原则 ⭐
*   **核心理念**：**移动计算比移动数据更便宜 (Moving Computation is Cheaper than Moving Data)**。

#### lab9-2 至 lab9-5: HDFS ⭐

  <img src="./assets/image-20251229193534511.png" alt="image-20251229193534511" style="zoom:67%;" />

*   **知识点讲解**：
    *   特性：分布式、容错、**仅限追加 (Append-only)**。
    *   架构：**NameNode**（元数据管理）和 **DataNodes**（数据块存储）。
    * **容错**：通过**心跳 (Heartbeat)** 监测节点故障，并自动进行块复制。

      <img src="./assets/image-20251229193952576.png" alt="image-20251229193952576" style="zoom:67%;" />

    **HDFS vs MPI 对比表**
    
    | 对比维度 | HDFS | MPI |
    |---|---|---|
    | 目标 | 分布式文件存储与高吞吐数据处理 | 进程间消息传递与并行计算协调 |
    | 数据模型 | 文件与块（持久化存储） | 进程 (rank) 与消息（瞬时通信） |
    | 访问/通信方式 | 客户端通过文件系统 API 读写，NameNode 管理元数据 | 点对点与集合通信（MPI_Comm, MPI_Send/MPI_Recv, 集合操作） |
    | 容错机制 | 数据副本（Replication）、定期心跳检测与恢复 | 通常依赖程序级容错（检查点、重启、冗余算法） |
    | 适用场景 | 大规模数据存储、MapReduce、批处理分析 | 高性能计算（HPC）、数值模拟、需低延迟通信的并行应用 |
    | 编程接口 | 文件系统 API / HDFS CLI / Java API | MPI 标准库 API（C/Fortran/Python 等） |
    | 部署与启动 | 常驻集群服务（NameNode/DataNode） | 通过 mpirun/mpiexec 启动并行进程（短期并行作业） |
    | 性能关注 | 吞吐量、数据局部性 | 低延迟、频繁小消息的通信效率 |

<img src="./assets/image-20251229193914285.png" alt="image-20251229193914285" style="zoom:67%;" />

#### lab9-6 至 lab9-11: MapReduce 与 YARN ⭐

*   **知识点讲解**：
    
    * MapReduce 过程：Map -> **Sort/Shuffle** -> Reduce（三阶段详解）：

      - **Map 阶段（Map）**：
        - 输入被划分为若干 input splits（通常按 HDFS block），每个 mapper 处理一个 split。
        - mapper 对每条记录执行 `map(key, value)` 并产生若干中间键值对 `(k, v)`（例如 WordCount 中输出 `(word, 1)`）。
        - mapper 的输出先写入内存缓冲区，当缓冲区满时触发 spill，把数据排序并写成本地中间文件，多个 spill 最终会被合并（merge）。
        - 可选择使用 **Combiner**（本地聚合函数）来在 mapper 端合并中间结果，减少网络传输量。
      - **Shuffle & Sort 阶段（Shuffle/Sort）**：
        - Mapper 按 partitioner（默认基于 key 的哈希）把中间数据分区，每个分区对应一个 reducer。
        - 中间分区通过网络从 mapper 传输到对应的 reducer（这一步就是 shuffle，会产生大量网络 I/O）。
        - Reducer 在接收端对来自不同 mapper 的分区数据进行合并排序（按 key 排序），以便把同一 key 的所有 value 聚集到一起。
        - Shuffle 阶段通常是 MapReduce 作业中最费时且易产生瓶颈的部分，合理设置 partitioner、combiner、以及减轻数据倾斜很重要。
      - **Reduce 阶段（Reduce）**：
        - 对于每个 key，reducer 调用 `reduce(key, list<value>)`，将该 key 的所有值聚合为最终结果（例如求和、连接等）。
        - Reducer 将输出写为一个或多个输出文件（例如 `part-00000`），并最终提交到分布式存储（如 HDFS）。
        - 容错方面：如果某个 mapper 任务失败，Hadoop 会重新调度该 mapper（因为 map 的输出可以从原始输入重新生成）；如果 reducer 失败，可重新拉取 mapper 的输出重算。
          <img src="./assets/image-20251229194032216.png" alt="image-20251229194032216" style="zoom:67%;" />
      
      ![image-20251229194258692](./assets/image-20251229194258692.png)
      
    * **YARN**：Hadoop 的资源管理与调度框架（支持多种计算框架，不只 MapReduce）。
      - **核心角色**：ResourceManager (RM)、NodeManager (NM)、ApplicationMaster (AM)、Container。
      - **简短工作流程**：Client 提交应用 → RM 启动 AM（在 NM 的 container 中） → AM 向 RM 申请 containers（可带数据本地性偏好） → RM（Scheduler）分配 containers → NM 启动容器运行任务 → 任务完成后 AM 注销，RM 标记作业结束。
      
        <img src="./assets/image-20251229195347302.png" alt="image-20251229195347302" style="zoom:80%;" />
      - **Motivation（动机）**：解耦资源管理与应用运行，解决旧 JobTracker 可扩展性差的问题；支持多框架，提高集群利用率与多租户能力。
      - **速记要点**：RM 管分配，NM 管执行，AM 管应用逻辑；Container 是最小资源单元（内存 + vcores）。
    
* **重要示意图**：lab9-9 展示了 WordCount（单词计数）的完整 MapReduce 工作流图。

  <img src="./assets/image-20251229194131731.png" alt="image-20251229194131731" style="zoom:80%;" />

---

### Lab 10: Spark

#### lab10-1 至 lab10-7: Spark 基础 ⭐
*   **定义**：**内存分布式数据处理引擎 (In-memory distributed data processing engine)**。
    *   **Why?** 旨在解决 MapReduce 依赖磁盘 I/O 导致的高延迟问题。
    *   **核心特性**：内存中计算、多语言支持 (Scala/Python/Java)、运行于 JVM。

*   **RDD (Resilient Distributed Dataset)**：
    
    *   **定义**：弹性分布式数据集，Spark 的基本抽象。
    *   **特点**：内存存储 (In-memory)、跨集群分布 (Distributed)、只读/不可变。
    * **优势**：支持 **RDD Caching/Persistence**（避免迭代计算中重复读盘）和 **Lazy execution**。
    
      <img src="./assets/image-20251229201110468.png" alt="image-20251229201110468" style="zoom: 80%;" />
    
      ![image-20251229201204480](./assets/image-20251229201204480.png)
    
*   **Laziness (惰性求值) **：
    
    *   **Transformations (转换)**：**Lazy** 的，不立即执行，只记录逻辑生成 **DAG**（有向无环图）。
        *   例如：`map`, `filter`, `select`, `join`, `groupBy`。
    *   **Actions (动作)**：**触发** 实际计算和执行。
        *   例如：`collect`, `count`, `save`, `show`。
    *   **好处 (Benefits)**：Spark 可分析完整 DAG 从而优化执行计划（如合并操作、尽早过滤数据、跳过冗余步骤）。
    
*   **其他要点**：
    *   **数据获取 (lab10-6.png)**：Spark 无默认文件系统，通常运行在 **HDFS** 上以利用分布式存储。
    *   **组件 (lab10-7.png)**：Spark Core (RDD 定义与基础操作) + Spark SQL (DataFrame 结构与 SQL 查询)。

---

### Lab 12: 虚拟化与容器

#### lab12-1 至 lab12-2: 虚拟化 (Virtualization) ⭐
* **定义**：创建硬件的虚拟表现，支持云服务（IaaS）。

* **Why?** 灵活利用资源、环境隔离、易于恢复。

*   **Hypervisor (VMM)**：
    * **Type 1 (Native/Bare Metal)**：直接运行在硬件上（性能好）。
    
    * **Type 2 (Hosted)**：运行在宿主 OS 上（如 VirtualBox）。
    
      <img src="./assets/image-20251229201507445.png" alt="image-20251229201507445" style="zoom:67%;" />

#### lab12-3 至 lab12-4: Docker 容器化 ⭐
*   **容器 vs VM (lab12-3)**：
    
    *   **Container**：共享宿主 OS 内核，轻量（无 OS 开销）、启动快、可移植。
    *   **VM**：每个 VM 有完整 OS，隔离性强但重。
*   **Docker 核心概念**：
    *   **Registry**：存储镜像的地方（如 Docker Hub）。
    *   **Image**：只读模板（应用 + 依赖）。
    * **Container**：Image 的运行实例。
    
      ![image-20251229201635984](./assets/image-20251229201635984.png)
* **架构 (lab12-4)**：Client (CLI) -> Docker Daemon (Host) -> Registry。

  ![image-20251229201647616](./assets/image-20251229201647616.png)

#### lab12-5 至 lab12-9: Kubernetes (K8s) ⭐

![image-20251229201905538](./assets/image-20251229201905538.png)

*   **定义**：开源容器编排平台，用于自动部署、扩展和管理容器化应用。
*   **Features**：自动装箱(automatic bin packing)、自愈 (Self-healing)、水平扩展(horizontal scaling)、服务发现与负载均衡(service discovery & load balancing)。
*   **组件 (Components) (lab12-7)**：
    
    <img src="./assets/image-20251229202106117.png" alt="image-20251229202106117" style="zoom:67%;" />
    
    *   **Control Plane (控制面)**：
        *   `etcd`：分布式 KV 存储（集群状态），基于 Raft。
        *   `API Server`：核心入口，暴露 API。
        *   `Scheduler`：决定 Pod 跑在哪个节点。
        *   `Controller Manager`：维持系统状态（如副本数）。
    *   **Worker Node (工作节点)**：
        *   `kubelet`：节点代理，管理本机 Pod。
        *   `kube-proxy`：网络代理，处理 Service 网络规则。
        *   `Container Runtime`：运行容器（如 containerd）。
* **资源对象 (Resources)**：

  * **Pod**：最小部署单元（一组容器）。

    <img src="./assets/image-20251229202025690.png" alt="image-20251229202025690" style="zoom:67%;" />

    <img src="./assets/image-20251229201954635.png" alt="image-20251229201954635" style="zoom:67%;" />
  * **ReplicaSet/Deployment**：管理无状态应用副本。
  * **StatefulSet**：有状态应用。
  * **Service**：暴露服务入口。
* **CLI**：`kubectl` 支持命令式 (Imperative) 和声明式 (Declarative) 管理。

---

### Lab 13: K8s 调度策略

#### lab13-1 至 lab13-2: K8s 资源与组件回顾 ⭐
*   **组件 (Components) (lab13-1)**：
    *   **Control Plane**：重点关注 **Scheduler** (将 Pod 调度到节点)。
    *   **Worker Node**：kubelet, kube-proxy, Container Runtime。
    
*   **资源对象 (Resources/Objects) (lab13-2)**：
    *   **Pod**：最小部署单元，容器组 (紧密耦合)。
    *   **ReplicaSet & Deployment**：管理 Pod 副本，用于无状态 (stateless) 负载。
    *   **StatefulSet**：用于有状态应用 (持久存储/网络 ID)。
    *   **Service**：暴露应用后的单一入口。
    *   **AutoScalers**：HPA (Horizontal), VPA (Vertical), Cluster AutoScaler。
    
    <img src="./assets/image-20251229202317530.png" alt="image-20251229202317530" style="zoom:50%;" />

#### lab13-3: Kubernetes Scheduler ⭐
*   **kube-scheduler**：默认调度器，负责将 Pod 匹配到合适的 Node。
*   **调度框架流程 (Scheduling Framework)**：
    1.  **Filtering (过滤)**：筛选出所有“可行”的节点 (Feasible nodes)。
    2.  **Scoring (打分)**：给可行节点打分，选择分数最高的节点 (Most suitable)。
    3.  **Binding (绑定)**：通知 API Server 将 Pod 绑定到该节点。

#### lab13-4 至 lab13-7: 调度约束策略 (Filtering) ⭐
*   **nodeSelector (lab13-4)**：最简单的节点选择约束，基于 Label 精确匹配。
*   **Node Affinity (节点亲和性) (lab13-4)**：比 nodeSelector 更灵活。
    *   支持 `In`, `NotIn`, `Gt`, `Lt` 等操作符。
*   **Pod Affinity / Anti-affinity (Pod 亲和/反亲和) (lab13-5)**：
    *   基于**正在运行的 Pod** 的 Label 来调度（处理 Pod 间的共存或互斥关系）。
    *   例如：Web 和 DB 尽量调度在一起 (Affinity)，两个高负载 Pod 尽量分开 (Anti-affinity)。
    *   **Soft vs Hard**：Required (必须满足) vs Preferred (尽量满足)。
*   **Taints & Tolerations (污点与容忍) (lab13-6)**：
    *   **Taints**：打在 **Node** 上，用于“排斥” Pod (如 `key=value:NoSchedule`)。
    *   **Tolerations**：打在 **Pod** 上，声明可以“忍受”节点的污点。
    *   **用途**：专用节点 (如 GPU)、节点维护、隔离 Master 节点。

---

### Lab 14: 云服务模型

#### lab14-1 至 lab14-2: 云计算模型 ⭐
* **5 大基本特征**：按需自服务、广泛网络访问、资源池化、快速弹性、可计量服务。

  ![image-20251229202519549](./assets/image-20251229202519549.png)

* **服务模式**：

  *   **IaaS**：基础设施即服务（如 Amazon EC2）。
  *   **PaaS**：平台即服务（如 Hadoop）。
  *   **SaaS**：软件即服务（如 Google Docs）。

* **重要示意图**：lab14-2 包含一张**经典的责任划分图**，展示了用户与提供商在不同模型下分别管理的层级。

  <img src="./assets/image-20251229202550022.png" alt="image-20251229202550022" style="zoom:67%;" />

