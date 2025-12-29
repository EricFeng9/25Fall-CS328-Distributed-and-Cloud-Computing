# 复习笔记

## L1

根据课程录音（Recording）和第一章课件（Characterisation of Distributed Systems），我为你整理了按照PPT顺序排列的考试重点知识点。

教授在录音中明确提到，考试重点在于**概念（Concepts）**和**定义（Definitions）**，要求能够解释这些术语。

### 1. 分布式系统的定义 (Definition of Distributed Systems)

这是最基础的定义，考试可能会要求你解释什么是分布式系统。

- **定义**：分布式系统是其组件位于联网计算机上，仅通过**消息传递（Passing messages）**来通信和协调其动作的系统。
- **核心动力**：**资源共享（Sharing of resources）**。

### 2. 计算机网络与分布式系统的区别 (Computer Network vs. Distributed System)

教授提到需要掌握概念间的区别与定义。

- **计算机网络 (Computer Network)**：由互连的自主计算机组成的集合，具有通用性（Generality），不针对特定应用优化。

- **分布式系统 (Distributed System)**：是运行在计算机网络之上的**软件系统（Software system）**。

- **关键区别**：**透明性（Transparency）**是分布式系统区别于普通网络的核心特征。

  ![image-20251229111722052](./assets/image-20251229111722052.png)

### 3. 网络分层架构中的接口 (Interfaces in Layered Architecture)

录音强调了“定义”和“解释这些东西是什么”。在分层架构中，每一层必须提供服务：

- **服务接口 (Service interface)**：定义了一层向其上层提供的**原语/操作（Primitives/Operations）**。

  > defines the primitives  (operations) that a layer provides to the layer above it

- **对等接口 (Peer-to-peer interface)**：定义了对等实体之间交换消息的形式和类型（属于间接通信）。

  > defines the form and types of messages  exchanged between peers (indirect  communication)

### 4. 分布式系统的挑战 (Challenges)

这些属于教授提到的“列表类概念”，需要能够解释每个术语的含义：

- **异构性 (Heterogeneity)**：处理不同硬件、操作系统和编程语言的差异。
- **开放性 (Openness)**：系统是否容易扩展和重新实现。
- **安全性 (Security)**：包括拒绝服务攻击（DoS）和移动代码安全。
- **可伸缩性 (Scalability)**：当系统规模扩大时，如何保持性能和资源成本的平衡。
- **故障处理 (Failure)**：包括故障的检测、掩盖、容错及恢复。
- **并发性 (Concurrency)**：保证多个进程同时操作共享资源时的一致性。
- **透明性 (Transparency)**：对用户隐藏系统的分布特性。

### 5. 透明性的分类 (Types of Transparencies)

这是第一章最重要的概念列表，录音中强调了要理解这些定义：

- **访问透明性 (Access transparency)**：使用相同的操作访问本地和远程资源。

  > enables local and remote resources to be accessed using identical operations

- **位置透明性 (Location transparency)**：访问资源时无需知道其物理或网络位置（如 IP 地址）。

  > enables resources to be accessed without knowledge of their  physical or network location (for example, which building or IP address)

- **并发透明性 (Concurrency transparency)**：多个进程并发共享资源且互不干扰。

  >  enables several processes to operate concurrently using shared  resources without interference between them

- **复制透明性 (Replication transparency)**：为了增加可靠性而使用多个资源副本，但用户无需知晓。

  >  enables multiple instances of resources to be used to increase  reliability and performance without knowledge of the replicas by users or application  programmers

- **故障透明性 (Failure transparency)**：掩盖故障，使用户在硬件或软件故障时仍能完成任务。

  > enables the concealment of faults, allowing users and application  programs to complete their tasks despite the failure of hardware or software components. 

- **移动透明性 (Mobility transparency)**：允许系统内资源和客户端移动而不影响操作。

  > allows the movement of resources and clients within a system  without affecting the operation of users or programs.

- **性能透明性 (Performance transparency)**：允许根据负载变化重新配置系统以提高性能。

  >  allows the system to be reconfigured to improve performance as  loads vary

- **伸缩透明性 (Scaling transparency)**：允许系统和应用在不改变结构或算法的情况下扩展规模。

  > allows the system and applications to expand in scale without change  to the system structure or the application algorithms.

## L2

根据课程录音（Recording）和第二章课件《System Models》，以下是按照 PPT 页面顺序整理的考试重点知识点。教授在录音中强调，考试重点在于**基本概念（Basic concepts）**、**定义（Definitions）以及课件中出现的列表（Lists）**。

### 1. 软件架构定义 (Software Architecture)

- **架构 (Architecture)**：指系统根据特定的、分离的组件所构成的结构。

- **层 (Layers)**：架构可能存在于设计者的逻辑构思中，通过划分为表现层、应用逻辑层和数据层来实现。

  <img src="./assets/image-20251229122456950.png" alt="image-20251229122456950" style="zoom:67%;" />

### 2. 三层架构及其组件 (Three Tier Architecture)

教授在录音中提到“概念”和“列表”是核心，此处的层级划分是典型考点：

- 表现层 (Presentation Layer)：

  - **作用**：促进与用户（人类或软件）的交互。

    > Facilitate interaction with the user (human or  software)

  - **示例**：价格查询服务、货币转换器。

  - **边界**：该层与客户端的边界可能很薄（如 Java Applet）。

- 应用逻辑层 (Application Logic Layer, ALL)：

  - **作用**：在交付结果前进行必要的数据处理；实现表现层客户端所需的信息。

    > Before the delivery of the result some data processing  is required

  - **别名**：也称为业务流程（Business process）或业务逻辑（Business logic）。

- 三层架构 (Three Tier)：将表现层、逻辑层和数据层物理或逻辑上分离。

  <img src="./assets/image-20251229122741057.png" alt="image-20251229122741057" style="zoom:67%;" />

  - **中间件 (Middleware)**：支持应用逻辑层（ALL）开发的底层基础设施。

### 3. 中间件 (Middleware)

这是本章最重要的概念之一：

- **⭐定义**：Infrastructure that supports the  development of ALL is called a middleware
- 核心功能：
  - **屏蔽异构性 (Mask heterogeneity)**：隐藏底层硬件、网络和操作系统的差异。
  - **提供编程模型 (Programming model)**：为开发者提供统一的开发框架。
  - **提供构建模块 (Provides building blocks)**：如远程调用（RPC, RMI）和消息服务（JMS）。

### 4. 架构模型分类 (Architectural Models)

考试可能要求解释组件的放置及其相互关系：

- 客户端-服务器模型 (The Client-Server Model)：

  - **服务器 (Server)**：接受请求并做出响应的进程。

  - **客户端 (Client)**：发起调用（Remote invocation）的进程。

  - **注意**：服务器也可以是其他服务器的客户端（例如 Web 服务器访问 DNS 服务器）。

    ![image-20251229123047684](./assets/image-20251229123047684.png)

- 代理服务器与缓存 (Proxy Servers and Caches)：

  - **缓存 (Cache)**：比原始对象距离更近的最近使用数据存储。

  - **代理服务器 (Proxy server)**：跨站点共享的 Web 资源缓存，常用于穿透防火墙。

    ![image-20251229123137893](./assets/image-20251229123137893.png)

    * **正向代理 (Forward Proxy)**：坐在客户端前面，代表客户端向互联网发请求。

      *   **Why Proxy?** 
          *   Access Control & Security 
          *   Privacy & Anonymity 
          *   Content Caching & Filtering
          *   Monitoring & Logging
          *   Transparency

      <img src="./Lab重点/assets/image-20251229192616190.png" alt="image-20251229192616190" style="zoom:67%;" />

      <img src="./Lab重点/assets/image-20251229192633746.png" alt="image-20251229192633746" style="zoom:67%;" />

    * **反向代理 (Reverse Proxy)**：坐在服务器前面，负责**负载均衡 (Load Balancing)** 和安全防御。

      *   **Why Reverse Proxy?**
          *   **Load Balancing**
          *   **Access Control & Security**: e.g. DDos
          *   Content Caching & Filtering
          *   Monitoring & Logging
          *   SSL Encryption Offloading

      <img src="./Lab重点/assets/image-20251229192650203.png" alt="image-20251229192650203" style="zoom: 80%;" />

      <img src="./Lab重点/assets/image-20251229192707391.png" alt="image-20251229192707391" style="zoom:80%;" />

- **对等进程 (Peer processes)**：所有进程扮演相似角色，协作完成分布式活动，旨在减少服务器瓶颈（Server bottlenecks）。

  <img src="./assets/image-20251229123229046.png" alt="image-20251229123229046" style="zoom:80%;" />

### 5. 设计要求 (Design Requirements)

录音提到“列表”是复习重点，此处包含了判断架构优劣的标准：

- 性能 (Performance)：
  - **响应性 (Responsiveness)**：通过缓存（caching）和复制（Replication）提高交互速度。
  - **吞吐量 (Throughput)**：取决于服务器速度和数据传输速率。
  - **负载均衡 (Load balancing)**：使用 Applets 或多服务器(multiple servers)分担压力。
- 服务质量 (Quality of Service, QoS)：用户体验到的非功能性属性。
  - **截止时间属性 (Deadline properties)**：分为硬截止时间（Hard deadlines）和软截止时间（Soft deadlines）。
    - **hard deadlines - ** (must be met within T time units)
    - **soft deadlines - ** (there is a 90% chance that the video frame will  be delivered within T time units)
  - **适应性(Adaptability):**  ability to adapt to changing system configuration
- **可靠性 (Dependability)**：
  - **正确性 (Correctness) - **correct behavior wrt specification
  - **容错性 (Fault-tolerance)**（利用冗余恢复）- ability to tolerate/recover from faults
  - **安全性 (Security) - ** ability to withstand malicious attack

### 6. 基本模型 (Fundamental Models)

教授在录音中明确指出了这三大模型类别：

- 交互模型 (Interaction Model)：

  - **通信性能**：涉及延迟（Latency）、带宽（Bandwidth）和抖动（Jitter）。

  - **同步系统 (Synchronous)**：计算、通信和时钟漂移均在已知上下限内。

    > Computation, communication and clock drifts within known  lower and upper bounds

  - **异步系统 (Asynchronous)**：具有非确定性（Non-deterministic），无时间边界假设。

- 故障模型 (Failure Model)：

  - **遗漏故障 (Omission failures)**：进程或通道未能执行应有的动作（如消息在缓冲区丢失）。
  - **任意故障/拜占庭故障 (Arbitrary/Byzantine failures)**：最严重的故障，进程或通道表现出任意行为，如发送错误消息或不按步骤操作。
  - **时序故障 (Timing failures)**：仅发生在同步系统中，如时钟漂移超出范围或性能超出步进限制。

- **安全模型 (Security Model)**：涉及抵御恶意攻击的能力。

### 7. 计算考点建议 (Calculations)

录音提到会有涉及加减乘除的计算题。在本章中，计算可能出现在：

- **通信通道性能计算**：计算端到端延迟（Latency）或带宽（Bandwidth）对性能的影响。
- **时序边界判断**：在**同步系统 (Synchronous)** 中根据已知的漂移上限判断事件发生的时序。

> 根据课程录音和课件中提到的“基本数学运算”要求，以下是针对第二章核心概念设计的两道计算例题：
>
> **例题 1：通信通道性能计算 (Performance of Communication Channels)**
>
> **背景**：课件提到通信性能受延迟 (Latency) 和带宽 (Bandwidth) 的影响。 
>
> **题目**： 一个进程需要向远程服务器发送一个大小为 **2 MB** 的数据包。已知网络**带宽 (Bandwidth)** 为 **10 Mbps**，**端到端延迟 (Latency)** 为 **10 ms**。请计算接收方完整收到该消息所需的总时间。
>
> **解析与计算**：
>
> 1. **单位换算**：将数据大小转换为位 (bits)：$2\ MB = 2 \times 8 = 16\ Mb$。
> 2. **传输延迟 (Transmission Delay)**：使用除法计算：$16\ Mb \div 10\ Mbps = 1.6\ s = 1600\ ms$。
> 3. **总时间**：使用加法结合端到端延迟：$1600\ ms (传输) + 10\ ms (延迟) = 1610\ ms$。
>
> ------
>
> **例题 2：同步系统时序边界判断 (Timing in Synchronous Systems)**
>
> **背景**：同步系统假设处理时间、通信时间和时钟漂移 (Clock drift) 都在已知的上下限内。 
>
> **题目**： 在一个同步系统中，已知时钟的最大**漂移率 (Drift rate)** 为 $10^{-5}$ 秒/秒。如果两个时钟在 $t=0$ 时刻完全同步，请问在经过 **10,000 秒**后，这两个时钟之间可能出现的**最大时间偏差**是多少？
>
> **解析与计算**：
>
> 1. **单个时钟最大偏差**：使用乘法计算：$10,000\ s \times 10^{-5} = 0.1\ s$。
> 2. **两时钟间最大偏差**：考虑到一个时钟可能最快，另一个最慢，使用乘法或加法：$0.1\ s \times 2 = 0.2\ s$。 *如果计算结果超过了系统定义的边界，则会触发**时序故障 (Timing failure)**。

## L3

根据课程录音（Recording）及第三章课件《Interprocess Communication》，以下是按照 PPT 顺序整理的考试重点。教授在录音中强调，考试主要考察**基本概念（Basic concepts）**、**定义（Definitions）以及幻灯片中的列表（Lists）**。

### 1. 网络架构与分层 (Network Architecture & Layering)

- **网络架构 (Network Architecture)**：设计和实现网络的框架。
- **分层目的 (Purpose of layering)**：每一层的目的是为其上层提供通信服务。
- 双重接口 (Two interfaces)：录音提到需要解释概念定义：
  - **对等接口 (Peer-to-peer interface)**：定义对等实体间交换消息的形式和类型（属于间接通信）。
  - **服务接口 (Service interface)**：定义了一层向其上层提供的**原语/操作 (Primitives/Operations)**。

### 2. 协议与服务 (Protocols vs. Services)

- **协议 (Protocol)**：指封装在每一层内的功能，包括抽象接口及其实现对象。
- **区别**：**服务 (Service)** 是提供给上层的原语集；**协议 (Protocol)** 定义了这些原语的实现。
  -  Service is the **set of primitives** provided to the higher layer
  -  Protocol defines the **implementation** of these **primitives**

### 3. 通信模型 (Communication Models)

这是录音中提到的“理论问题/概念”核心：

- **同步通信 (Synchronous communications)**：特征是**阻塞 (Blocking)**。
- 异步通信 (Asynchronous communications)：
  - **发送 (Send)** 通常是非阻塞的。
  - **接收 (Receive)** 可以是阻塞或非阻塞的。

### 4. 可靠性 (Reliability)

录音强调了定义的准确性：

- **有效性 (Validity)**：即使发生丢包，消息也保证能送达。

  > messages are guaranteed to be delivered despite of packets being lost

- **完整性 (Integrity)**：消息必须未受损且无重复地送达。

  > messages must arrive uncorrupted and without duplication

### 5. 套接字与端口 (Sockets and Ports)

- **套接字 (Sockets)**：进程间通信的抽象端点。

  > Sockets provide an abstract endpoint for inter-process  communication

- **端口 (Port)**：计算机内部的消息目的地，以整数表示。

- **绑定规则**：套接字必须绑定到本地端口和互联网地址；一个端口通常不能共享（**多播 Multicast** 除外）。

### 6. 请求-回复协议 (The Request-Reply Protocol)

![image-20251229130543643](./assets/image-20251229130543643.png)

这是录音中提到的“不同协议”考点之一：

- 核心操作：
  - **doOperation**：客户端发送请求并等待回复。
  - **getRequest**：服务器获取客户端请求。
  - **sendReply**：服务器向客户端发送回复消息。
- **面临的问题 (Issues)**：录音提到的“列表”类考点，包括**超时 (**Timeouts**)、重复请求消息 (**Duplicate request messages**)、丢失回复消息 (**Lost reply messages**) 等。

### 7. UDP 与 TCP 套接字抽象 (Socket Abstractions)

- UDP 套接字：
  - 非阻塞发送，阻塞接收。
  - Java 类：**DatagramPacket**（封装消息数据、地址、端口）和 **DatagramSocket**（负责发送/接收操作）。
- TCP 套接字：
  - 提供**字节流 (Stream of bytes)** 抽象，隐藏了消息大小、丢包、流控制和排序等细节。
  - Java 类：**ServerSocket**（服务器监听请求）和 **Socket**（客户端连接及双方通信）。

### 8. 组通信 (Group Communication)

- **多播 (Multicast)**：一种将单条消息从一个进程发送到一组进程中每个成员的操作。

  >  an operation that **sends a single message from one process to each of the members of a group of processes**

- **应用场景**：容错（Fault tolerance based on replicated services）、自动发现服务器(Finding the discovery servers in spontaneous  networking)、提升性能（数据副本 replicated data）及事件传播(Propagation of event notifications)。

- **IP 多播**：由 **D 类互联网地址 (Class D Internet address)** 指定，成员资格是动态的。

------

**复习提示**：录音特别提到，实验室内容（如 MPI 或特定的 IPC 实验）会占两道大题。

### Lab Supplement: MPI & Collective Communication

#### Lab 1: MPI 基础 (MPI – Process) ⭐
*   **知识点讲解**：
    
    *   **MPI 通信器 (MPI communicators)**：定义了一组可以相互通信的进程集合，也称为“邻域” (neighbourhoods)。
    *   **Rank**：进程在通信器中的唯一标识符，类似于“家庭住址” (house addresses)。
    *   **MPI_COMM_WORLD**：这是默认的通信器（communicator)，包含应用程序启动时产生的所有 MPI 进程。
    *   用户可以定义自定义通信器，只包含进程的一个子集，用于管理复杂的通信模式。
* **重要示意图**：图片右侧展示了进程组与 Rank 的映射关系图，以及 `MPI_COMM_WORLD` 与子集通信器 (`comm1`, `comm2`) 的层级结构图。

  <img src="./Lab重点/assets/image-20251229190744126.png" alt="image-20251229190744126" style="zoom: 67%;" />

#### Lab 2: MPI 通信模式 (MPI Communication Modes) ⭐
*   **知识点讲解**：
    *   **Locality (局部性)**：
        *   **Local (本地)**：过程的完成仅取决于本地进程。
        *   **Non-local (非本地)**：过程的完成需要与其他进程交互(interact with other processes)。
    *   **具体模式**：
        1. **标准模式 (Standard mode)**：由 MPI 决定是否**缓存(buffered)数据**。它是**非本地的**。
        2. **缓存模式 (Buffered mode)**：使用 `MPI_Bsend`。数据**总是拷贝到提供的缓冲区**并**立即返回**，发送由 MPI 在后台完成。它是**本地的**。
        
           ![image-20251229191030596](./Lab重点/assets/image-20251229191030596.png)
        3. **同步模式 (Synchronous mode)**：使用 `MPI_Ssend`。只有当接收方开始接收消息时才返回，需要进程间的“握手” (handshake)。它是**非本地的**。
        
           ![image-20251229191037571](./Lab重点/assets/image-20251229191037571.png)
        4. **就绪模式 (Ready mode)**：使用 `MPI_Rsend`。假设接收方已处于就绪状态，否则会报错。它是**非本地的**。
        
           ![image-20251229191119044](./Lab重点/assets/image-20251229191119044.png)

#### Lab 2 & 3: 集合通信 (Collective Communication) ⭐
*   **知识点讲解**：
    *   集合通信是指多个进程之间的通信，是分布式系统的“核心” (bread and butter)。
    *   **模式分类**：一对多 (1-N)、多对一 (N-1)、多对多 (N-N)。在 1-N 和 N-1 中，“1” 的进程被称为 **Root**。
    *   **核心函数**：
        *   `MPI_Barrier`：同步锁。
        *   `MPI_Bcast`：广播消息到所有进程。
        *   `MPI_Scatter`：将数据拆分并分发给所有进程。
        *   `MPI_Gather`：从所有进程接收消息并汇总。

#### Lab 3: 并行算法与高级集合通信

* **知识点讲解**：归并排序是典型的“分而治之”算法。并行化的核心是将未排序列表分发 (**Scatter**) 到各进程，各进程独立排序后再合并 (**Merge**)。

  ![image-20251229191250103](./Lab重点/assets/image-20251229191250103.png)

*   **N-N 通信函数**：
    * **MPI_Reduce**：计算结果汇总到 Root。内置操作包括 `MPI_MAX`, `MPI_MIN`, `MPI_SUM` 等。
    
      <img src="./Lab重点/assets/image-20251229191345812.png" alt="image-20251229191345812" style="zoom:67%;" />
    * **MPI_Allreduce**：计算结果广播给所有进程。
    
      <img src="./Lab重点/assets/image-20251229191356866.png" alt="image-20251229191356866" style="zoom:67%;" />
    * **Scan**：前缀和操作，每个进程获取前 $k$ 项的结果。
    
      <img src="./Lab重点/assets/image-20251229191413857.png" alt="image-20251229191413857" style="zoom:67%;" />
    * **AllToAll**：每个进程向所有其他进程发送/接收数据，本质上是**转置操作 (Transpose operation)**。
    
      <img src="./Lab重点/assets/image-20251229191423736.png" alt="image-20251229191423736" style="zoom:67%;" />
* **重要示意图**：**lab3-5** 包含一张**极其重要的汇总图**，通过方格图演示了上述所有集合通信函数的数据流向。

  ![image-20251229191324883](./Lab重点/assets/image-20251229191324883.png)

 ## L4

根据课程录音（Recording）和第四章课件（Distributed Objects and Remote Invocation），教授强调考试重点在于讲义中的**概念（Concepts）**、**定义（Definitions）**、**列表（Lists以及基础计算（Calculations）**。

以下是按照 PPT 顺序整理的 Lecture 4 考试要点：

### 1. 本地对象模型 (The local object model)

- **对象 (Objects)**：封装了数据（属性）和方法（操作）。对象的**状态 (State)** 是指其属性的值。
- **接口 (Interfaces)**：定义了方法的参数类型和异常，是访问对象的唯一手段。
- **垃圾回收 (Garbage collection)**：在 Java 等语言中实现自动、无错的内存管理。

### 2. 分布式对象模型 (Distributed Object Model)

![image-20251229132518155](./assets/image-20251229132518155.png)

该模型在本地模型基础上增加了三个核心要素：

- 远程对象引用 (Remote object reference)：

  - **定义**：分布式系统中的对象标识符。

    > object identifiers in a distributed system

  - **核心特征（列表点）**：

    - 在空间和时间上必须是**唯一 (Unique)** 的；

    - 如果尝试访问已删除的对象会报错

      > error returned if accessing a deleted object

    - 支持对象迁移(relocation)（如 CORBA）。

- 远程接口 (Remote interfaces)：

  - **核心特征**：
  - 指定可被外部访问的方法(Interfaces specify externally accessed)
    - variables and procedures
    - **没有直接的变量引用 (No direct references to variables)**
    - local interface separate
  - **Parameters **
    - input, output or both
    - instead of call by value, call by reference
  - **没有指针 (No pointers)**
  - **没有构造函数 (No constructors)**。

- **远程方法调用 (Remote Method Invocation, RMI)**：允许一个进程调用另一个进程中对象的方法。

![image-20251229133043323](./assets/image-20251229133043323.png)

### 3. 处理远程对象 (Handling remote objects)

- **异常 (Exceptions)**：**远程调用(remote invocation)**可能因为**网络故障或服务器崩溃(server crashed or too busy)**而产生异常(e.g. timeouts)，客户端必须进行处理。
- **分布式垃圾回收 (Distributed garbage collection)**：通常结合 local and distributed collector 与**引用计数 (Reference counting)** 机制（如 Java）。

### 4. 调用语义 (Invocation Semantics) —— **重点列表考点**

录音提到“列表”是核心考点。针对故障容错，有三种语义：

- **Maybe**：调用不保证执行（无重传、无过滤）。
- **至少一次 (At-least-once)**：通过**重传请求保证执行**，但可能导致方法被多次执行（Sun RPC 使用）。
- **至多一次 (At-most-once)**：通过**重传请求(Retransmit request  message)**、**重复过滤 (Duplicate filtering)** 和**重传回复(retransmit reply)**，确保方法仅被执行一次（Java RMI, CORBA 使用）。

### 5. RMI 的实现组件 (Implementation of RMI) —— **重点概念解释**

![image-20251229133501113](./assets/image-20251229133501113.png)

教授要求能解释讲义中的这些术语：

- **代理 (Proxy)**：对客户端**透明 (Transparent)**。它表现得像本地对象，但不执行逻辑，而是将调用信息打包发送给服务器。

  > makes RMI transparent to clients by behaving like a local object to the invoker.  **Instead of executing an invocation, it sends a message**

- **远程引用模块 (Remote reference module)**：负责在本地和远程对象引用之间进行转换，维护**远程对象表 (Remote object table)**。

  > **translates** between local and remote object references and **creates** remote object references and proxies
  >
  > * **Remote object table:** entries for all remote objects held by the process and entries for all  local proxies

- **服务对象 (Servant)**：在服务器进程中真正提供方法实现的对象实例。

  > an instance of a class which provides the body of a remote object.  This  eventually handles the remote requests passed on by the corresponding  skeleton. Lives in a server process.

- **分派器 (Dispatcher)**：接收请求并根据 **methodId** 选择骨架(skeleton)中的对应方法。

- **骨架 (Skeleton)**：实现远程接口(implements the methods in the  remore interface)。负责**解编 (Unmarshall)** 请求中的参数，调用服务对象(invokes the corresponding  method in the servant)，并将结果返回给代理。

### 6. 绑定与激活 (Binding and Activation)

- **绑定程序 (The binder)**：提供从**文本名称 (Textual names)** 到**远程对象引用(remote object references)**的映射(map)，供客户端进行查找（如 Java RMIregistry）。

  > used by clients as a look-up service

- **激活 (Activation)**：将**被动对象 (Passive objects)**（存储在磁盘上）实例化为运行中的**主动对象 (Active objects)**。

  > * objects active (within running process) and passive  (=implementation of methods + marshalled state)
  > * activation = create new instance of class + initialise from  stored state

### 7. 远程过程调用 (Remote Procedure Call, RPC)

- **定义**：在请求-回复协议之上实现的早期分布式通信方式，可看作 RMI 的受限形式。

- **架构**：包含客户端存根 (Client stub)、分派器和服务器存根 (Server stub)。

  <img src="./assets/image-20251229134314438.png" alt="image-20251229134314438" style="zoom: 80%;" />

### 8. Java RMI 命名类 (The Naming class)

- 常用操作（列表点）：
  - `rebind(name, obj)`：注册远程对象。
  - `bind(name, obj)`：注册对象，若重名则报异常。
  - `lookup(name)`：客户端查找远程对象并获取引用。

------

**复习提示**：录音特别提到计算题可能涉及加减乘除。在这一章，请注意**语义逻辑中的计算**（例如重传次数或消息 ID 递增）以及**Java 代码示例中的版本号更新**（如 `version++`）。

> **例题 1：语义逻辑与重传计算 (Invocation Semantics & Retransmission)**
>
> **背景**：在分布式系统中，通信模块为每条消息分配唯一的递增整数 **messageId**。为了实现 **At-least-once (至少一次)** 语义，客户端会在超时后重传请求。
>
> **题目**： 某客户端当前的起始 `messageId` 为 **500**。该客户端需要连续完成 **3 次** 逻辑上的远程调用（Call A, Call B, Call C）。
>
> 1. 在 Call B 执行过程中，由于网络丢包，客户端在第 1 次发送后未收到回复，随后进行了 **2 次** 重传才最终成功收到回复。
> 2. Call A 和 Call C 均一次性成功。
>
> **请计算：**
>
> 1. 客户端在完成这 3 次调用过程中，通信模块总共发出了多少条请求消息？
> 2. 假设重传不分配新 ID（以便服务器进行重复过滤），完成所有调用后，下一个待分配的 `messageId` 是多少？
>
> **答案解析：**
>
> 1. 总请求数：Call A (1条) + Call B (1条原始 + 2条重传) + Call C (1条) = **5 条**。
> 2. `messageId`：只有新的逻辑调用才会递增 ID。Call A(500), Call B(501), Call C(502)。下一个 ID 为 **503**。
>
> ------
>
> **例题 2：Java 代码版本更新计算 (Java RMI Versioning)**
>
> **背景**：在白板（Whiteboard）示例中，服务器类 `ShapeListServant` 维护一个 `version` 变量。每当通过 `newShape` 方法添加新图形时，会执行 `version++` 操作并赋值给新图形。
>
> **题目**： 参考 `ShapeListServant` 类，假设服务器启动时 `version` 初始值为 **10**。
>
> 1. 客户端 A 调用了 **4 次** `newShape` 方法。
> 2. 随后客户端 B 调用了 **1 次** `allShapes()` 获取列表，然后紧接着调用了 **1 次** `newShape`。
>
> **请回答：**
>
> 1. 客户端 B 调用的那次 `newShape` 所生成的 Shape 对象，其内部记录的 `version` 编号是多少？
> 2. 此时服务器端 `ShapeListServant` 成员变量 `version` 的最终数值是多少？
>
> **答案解析：**
>
> 1. 客户端 A 的 4 次调用将 `version` 从 10 增加到 14（10+4）。客户端 B 再次调用 `newShape` 时，执行 `version++`，因此 B 获得的 Shape 版本号为 **15**。
> 2. 服务器端 `version` 经过 5 次累加，最终值为 **15**。

### Lab Supplement: Modern APIs, Microservices & gRPC

#### Lab 4: API 与微服务
*   **API 架构模式**：API 是软件组件间通过协议进行通信的机制。
    
    * **RESTful API**：目前 Web 服务**最流行**的架构，基于 HTTP 标准，处理 JSON/XML 数据。
    
      ![image-20251229191758984](./Lab重点/assets/image-20251229191758984.png)

*   **微服务 (Microservices)**：微服务是一组**松耦合 (Loosely coupled)**、细粒度的服务集合。
    *   **特性**：跨平台/语言支持、**Cloud Ready**（易于封装进容器）。
    
    *   **gRPC**：目前微服务中非常流行的架构。
    
        ![image-20251229191856784](./Lab重点/assets/image-20251229191856784.png)

#### Lab 5: RPC 与 RMI
*   **远程过程调用 (RPC)**：
    *   **核心原则**：远程服务 (**serve remotely**)、调用时如同本地调用 (**invoke as if it were local**)。
    *   **组件职责**：
        *   **Client/Server Stub**：负责参数的序列化与反序列化。
        *   **Proxy**：客户端的本地代理。
    
    <img src="./Lab重点/assets/image-20251229192009621.png" alt="image-20251229192009621" style="zoom:67%;" />

#### Lab 6: 序列化与 gRPC 进阶
*   **序列化 (Serialization)**：
    *   **文本型**：JSON (键值对)、XML (标签型)。
    *   **二进制型**：**Protobuf (Protocol Buffers)**。优点是存储紧凑、解析快、支持跨语言 IDL 以及代码自动生成。

*   **gRPC 特性**：基于 **HTTP/2** 传输。
    
    * **流式传输 (Streaming)**：允许在**单个 RPC** 调用中发送**多个消息**（服务端流、客户端流、双向流）。
    
      ![image-20251229192141816](./Lab重点/assets/image-20251229192141816.png)
    * **多路复用 (Multiplexing)**：在**单个 HTTP/2 连接**上并发处理**多个不同的 RPC 调用**。
    
      <img src="./Lab重点/assets/image-20251229192242938.png" alt="image-20251229192242938" style="zoom:67%;" />

#### Lab 7: REST 架构
*   **REST 指导原则**：REST 是一种架构风格。
    
    <img src="./Lab重点/assets/image-20251229192409797.png" alt="image-20251229192409797" style="zoom:67%;" />
    
    *   **6 大准则**：最重要的准则是**无状态 (Stateless)**。
        *   Client-Server
        *   **Stateless**
        *   Cacheable
        *   Uniform Interface
        *   Layered System
        *   Code on Demand(Optional)
* **重要示意图**：**lab7-2** 提供了一张 **RESTful API vs. gRPC** 的详细对比表格。

  ![image-20251229192506115](./Lab重点/assets/image-20251229192506115.png)

## L5

根据课程录音（Recording）和第五章课件《Indirect Communication》，教授强调考试重点在于讲义中的**概念 (Concepts)**、**定义 (Definitions)** 以及**列表 (Lists)**。

以下是按照 PPT 顺序整理的第五章考试要点：

### 1. 空间与时间耦合 (Space and Time Coupling)

这是本章最核心的理论基础，需掌握四种组合的定义：

- **空间耦合 (Space coupling)**：发送者必须知道接收者的身份（如 IP 地址/端口）。
- **时间耦合 (Time coupling)**：发送者和接收者必须在通信时刻同时在线。
- **空间解耦 (Space uncoupling)**：发送者不需要知道接收者的身份，通常通过中介（如多播或中介者）通信。
- **时间解耦 (Time uncoupling)**：发送者和接收者的生命周期可以独立，消息可以被存储并在接收者准备好时投递。

![image-20251229135443449](./assets/image-20251229135443449.png)

### 2. 组通信类型 (Group Communication Types)

<img src="./assets/image-20251229135536389.png" alt="image-20251229135536389" style="zoom:67%;" />

- **封闭组 (Closed group)**：只有组内成员可以向该组发送消息。
- **开放组 (Open group)**：非组成员也可以向该组发送消息。

### 3. 可靠性与顺序 (Reliability and Ordering)

录音强调这些属于需要准确解释的“概念”：

- 可靠性属性 (Reliability)：
  - **完整性 (Integrity)**：送达的消息必须与发送的一致，无损坏、无重复。
  - **有效性 (Validity)**：如果消息被发出，它最终一定会被送达。
  - **一致性 (Agreement)**：所有正确的进程都必须送达同一组消息。
- 排序模式 (Ordering)：
  - **FIFO 顺序**：来自同一发送者的消息按发送顺序送达。
  - **因果顺序 (Causal ordering)**：如果消息 A 导致了消息 B，则 A 必须在 B 之前送达。
  - **全序 (Total ordering)**：所有成员以相同的顺序收到所有消息。

### 4. 组管理系统 (Group Management Service, GMS)

这是一个典型的“列表 (List)”考点，GMS 的职责包括：

- 提供**加入 (Join)** 和**离开 (Leave)** 的成员变更接口。

  > Providing an interface for group membership changes

- **故障检测 (Failure detection)**：监控成员是否失效。

- **通知成员 (Notifying members)**：当组成员发生变化时通知所有剩余成员。

- **组地址扩展 (Group address expansion)**

<img src="./assets/image-20251229135750730.png" alt="image-20251229135750730" style="zoom:67%;" />

### 5. 发布-订阅范式 (Publish-Subscribe Paradigm)

<img src="./assets/image-20251229141148099.png" alt="image-20251229141148099" style="zoom:67%;" />

- **定义**：发布者发布事件，订阅者通过过滤器表达兴趣，系统负责匹配并通知。
- 订阅模型分类 (Subscription model)：
  - **基于主题 (Topic based)**：按预定义的频道分类。
  - **基于内容 (Content based)**：根据消息内部属性（如 `price < 100`）过滤。
  - **基于类型 (Type based)**：根据事件的类或结构过滤。

### 6. 发布-订阅架构组件 (Architecture)

<img src="./assets/image-20251229141239904.png" alt="image-20251229141239904" style="zoom:67%;" />

- **事件路由 (Event routing)**：包括洪泛 (Flooding)、过滤 (Filtering) 和约会点 (Rendezvous) 机制。
- **叠加网络 (Overlay networks)**：建立在物理网络之上的逻辑拓扑。

### 7. 消息队列 (Message Queues)

<img src="./assets/image-20251229141347656.png" alt="image-20251229141347656" style="zoom:80%;" />

- **定义**：一种提供**时间解耦 (Time-uncoupled)** 的点对点通信方式。
- **通信模式**：通常是 **1 对 1 (1-to-1)** 的模式。

### 8. 分布式共享内存与元组空间 (DSM & Tuple Space)

- **分布式共享内存 (Distributed shared memory, DSM)**：提供物理分布但逻辑统一的内存抽象。

  ![image-20251229141453974](./assets/image-20251229141453974.png)

- 元组空间 (Tuple space)：

  - **关联访问 (Associative access)**：根据**内容**而非地址查找数据。
  - **操作 (Operations)**：包含 `write`（写入）、`read`（读取副本）和 `take`（读取并移除）。

  <img src="./assets/image-20251229141554790.png" alt="image-20251229141554790" style="zoom:67%;" />

### 9. 间接通信样式总结表 (Summary Table)

<img src="./assets/image-20251229141629244.png" alt="image-20251229141629244" style="zoom:80%;" />

录音提到要关注 Slides 中的对比和总结。请务必对照 PPT 最后一页的表格，掌握各模式在以下维度的差异：

- **空间/时间解耦 (Space/Time uncoupled)**：哪些是必须满足的（如 Message Queues, DSM, Tuple spaces 均满足时间解耦）。
- **通信模式 (Communication pattern)**：1 对多 vs 1 对 1。

**计算题提示**：在本章中，计算可能出现在**可靠性分析**中。例如：计算在给定丢包率下，为了满足 **Validity (有效性)** 需要重传的次数。

> 根据录音中提到的考试要求，老师希望看到学生能够通过基本数学运算（加减乘除）来展示对概念的理解。在第五章“间接通信”中，关于**可靠性 (Reliability)** 的三个核心定义——**有效性 (Validity)**、**完整性 (Integrity)** 和**一致性 (Agreement)** 是理论重点。
>
> **模拟例题：组通信系统的有效性分析**
>
> **背景**： 在一个分布式组通信系统中，发送者向一个包含多个成员的**组 (Group)** 发送消息。该系统的通信通道是不稳定的，单次发送消息的**丢失率 (Loss rate)** 为 $P_{loss} = 0.15$（即 15%）。为了满足**有效性 (Validity)** 的定义（即发出的消息最终必须送达接收者），系统采用了自动重传机制。
>
> **题目**：
>
> 1. 如果系统规定对每条消息最多尝试发送 **3 次**（1 次原始发送 + 2 次重传），请计算该消息最终**未能送达**接收者的概率是多少？
> 2. 为了保证系统的**送达成功率**（即满足有效性的概率）达到 **99.9%** 以上，系统至少需要设置多少次总发送次数 $n$？
>
> ------
>
> 解析与计算步骤：
>
> **第一问：计算失败概率**
>
> - **知识点解释**：只有当所有尝试全部丢失时，才判定为违反了有效性。
> - 计算逻辑：使用乘法
>   - 3 次全部丢失的概率 = $0.15 \times 0.15 \times 0.15$
>   - 计算结果：$0.15^3 = 0.003375$ (即 **0.3375%**)。
>
> **第二问：计算达标所需的发送次数**
>
> - **知识点解释**：送达成功率等于 $1 - \text{失败概率}$。我们需要 $1 - (0.15)^n \ge 0.999$。
>
> - 计算逻辑：使用
>
>   减法与除法/对数思维
>
>   （或逐步相乘测试）。
>
>   - 我们需要 $(0.15)^n \le 0.001$。
>   - 当 $n=2$ 时：$0.15^2 = 0.0225$（未达标）。
>   - 当 $n=3$ 时：$0.15^3 = 0.003375$（未达标）。
>   - 当 $n=4$ 时：$0.15^4 = 0.00050625$。
>   - **结论**：由于 $0.00050625 < 0.001$，所以系统至少需要设置 **4 次** 总发送次数才能满足 99.9% 的有效性要求。

### Lab Supplement: Other API Architectures

#### Lab 8: 其它 API 架构（SOAP / GraphQL / WebSocket / Webhook） ⭐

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
    
    ![image-20251229193429112](./Lab重点/assets/image-20251229193429112.png)
    
    *   对比了 Reverse Proxy 的优势（负载均衡、接入控制、缓存、监控、SSL 卸载）并给出不同 API 架构的适用场景对照。
    *   选择合适架构时应权衡：实时性（WebSocket） vs 可组合性与灵活查询（GraphQL） vs 严格契约（SOAP） vs 事件驱动（Webhook）。

## L6

根据课程录音（Recording）和第六章课件《Operating System Support》，教授强调考试将集中于讲义中的**基本概念 (Basic concepts)**、**定义 (Definitions)**、**列表 (Lists)** 以及**计算题 (Calculations)**。

以下是按照 PPT 顺序整理的 Lecture 6 考试重点：

### 1. 分布式系统分层 (System Layers)

![image-20251229142934002](./assets/image-20251229142934002.png)

![image-20251229142925088](./assets/image-20251229142925088.png)

- **知识点讲解**：理解分布式系统在计算机硬件之上的层级结构。
- **重点内容**：操作系统包含**内核 (Kernel)**、库和服务器。每一层（如中间件 Middleware）都为上层提供服务，而 OS 位于最底层，直接管理硬件。

### 2. 操作系统的核心任务 (Why Operating Systems?)

- **知识点讲解**：操作系统在分布式环境中的必要性。
- 重点列表：
  - I/O 管理与内存管理 (**I/O management, memory management**)。
  - 运行并发进程 (**Running concurrent processes**)。
  - Multiuser : more than one user can access the computer at the same time
  - File ownership
  - 安全与保护 (**Security, protection of processes**)。
  - 通信支持 (**Communication**) e.g. sockets ...

### 3. 操作系统的核心组件 (Core OS Components) —— **重点定义/列表**

<img src="./assets/image-20251229143247441.png" alt="image-20251229143247441" style="zoom:67%;" />

录音提到“解释这些是什么”是核心考点。你需要掌握以下五个组件及其职责：

- **进程管理器 (Process manager)**：负责进程的创建和操作，进程等于“空间 + 线程” (**processes = space + threads**)。
- **线程管理器 (Thread manager)**：负责线程的创建、同步和调度 (**Thread creation, synchronisation, scheduling**)。
- **通信管理器 (Communication manager)**：负责线程间的通信，涉及套接字和信号量 (**communication between threads, sockets, semaphores**)。
- **内存管理器 (Memory manager)**：管理物理内存（RAM）和虚拟内存（磁盘）。
- **监控器 (Supervisor)**：硬件抽象层(hardware abstraction)，处理中断、异常和缓存 (**hardware abstraction, interrupts, exceptions, caches**)。

### 4. 进程与线程的定义 (Program, Process, Thread)

- **进程 (Process)**：正在执行的程序 (**a program that is currently executing**)。
- **线程 (Thread)**：OS 对活动的抽象，是程序中的代码执行路径 (**a path of code execution**)。
- **关系**：**进程 = 执行环境 + 一个或多个线程 (Process = execution environment + one or more thread)**。

### 5. 执行环境与地址空间 (Execution Environment & Address Space)

- **执行环境 (Execution Environment)**：同一进程内的线程共享此环境。

  > Threads within the same process share the execution  environment

- **组成部分 (List)**：地址空间 (**Address space**)、同步机制(thread synchronisation mechanism)、通信接口communication interface (Socket) 以及高层资源high level resources（文件/窗口）。

- 地址空间 (Address space)：虚拟内存的单位，包含三个关键区域：

  ![image-20251229150127949](./assets/image-20251229150127949.png)

  - **代码区 (Text)**：存储程序。
  - **栈 (Stack)**：存储局部变量、程序计数器 (PC) 和返回地址。
  - **堆 (Heap)**：存储动态分配的内存。

### 6. 进程与线程的区别 (Processes vs Threads)

- **上下文切换 (Context switching)**：进程切换需要保存/恢复整个执行环境(execution environment)（寄存器、PC等），开销极大。线程切换更便宜，因为它们共享执行环境。
- **资源共享**：线程共享资源更高效，但缺乏进程间的保护机制，容易互相干扰 (**less protection from interference**)。

### 7. 多线程服务器吞吐量计算 (Server Threads and Throughput) —— **重点计算考点**

录音明确提到会有加减乘除计算题。此处的公式是典型考点：

![image-20251229150449392](./assets/image-20251229150449392.png)

> 分子中的 **1000** 代表 **1000 毫秒 (ms)**，即 **1 秒**

- **单线程服务器**：$\text{Max requests} = 1000 / (\text{CPU时间} + \text{I/O时间})$。
- 多线程（带磁盘缓存）：$\text{Mean Max requests} = 1000 / (\text{Hit Rate} \times \text{缓存时间} + \text{Miss Rate} \times \text{I/O时间})$。
  - *注意：如果考虑 CPU 开销，实际估算值会略低于理论值。*

### 8. 多线程服务器架构 (Multi-threaded Server Architectures) —— **重点列表考点**

需能解释每种架构的优缺点：

- **工作线程池 (Worker pool)**：固定大小的池，不可灵活变动，但可处理优先级。

- **每请求一线程 (Thread-per-request)**：为每个请求生成新线程，完成后销毁。**最大吞吐量**，但创建/销毁开销大。

  <img src="./assets/image-20251229151338399.png" alt="image-20251229151338399" style="zoom:67%;" />

- **每连接一线程 (Thread-per-connection)**：为每个连接创建线程，开销较低，但负载可能不均衡。

  <img src="./assets/image-20251229151348723.png" alt="image-20251229151348723" style="zoom:67%;" />

- **每对象一线程 (Thread-per-object)**：为每个对象创建新线程。

  <img src="./assets/image-20251229151402618.png" alt="image-20251229151402618" style="zoom:67%;" />



## L7

根据课程录音（Recording）、Final Review 标注重点以及第七章课件（Time and Global States），以下是按 PPT 顺序整理的考试重点：

### 1. 时间服务的需求 (Time service – why needed?)

- **用途列表**：分布式系统需要时间服务来测量组件间的延迟(delays)、同步音视频流（Synchronise streams）以及建立**事件顺序 (Event ordering)**。
- **因果与认证**：确定事件间的**因果顺序 (Causal ordering)**；为商业交易、数据库**串行化 (Serializability)** 和安全协议提供准确的时间戳。

### 2. 时钟偏移与漂移 (Clock skew and drift) —— **重点定义**

- **时钟偏移 (Clock skew)**：指两个时钟在同一时刻读数(readings)之间的差异。

- **时钟漂移 (Clock drift)**：指一个时钟相对于名义上完美的参考时钟，在单位时间内的读数差异。典型漂移率约为 $10^{-6}$ 秒/秒。

  > difference in reading between a clock and a nominal perfect  reference clock per unit of time of the reference clock

### 3. 时间源 (Sources of time)

- **协调世界时 (UTC)**：基于原子时(Atomic Time)，但会插入闰秒以保持与天文时间同步。它是分布式系统通过广播（无线电、GPS）进行同步的基础。

### 4. 时钟同步分类 (Clock synchronisation) —— **重点定义**

- **外部同步 (External synchronisation)**：时钟与权威外部时间源(authoritative source of time)（如 UTC）同步，确保在同步间隔内误差范围不超过 D。

  >  synchronise with authoritative source of time

- **内部同步 (Internal synchronisation)**：系统内部时钟相互同步，使它们之间的差异在 D 以内，但读数不一定与 UTC 一致。

  > synchronise clocks with each other

### 5. 时钟补偿与校正 (Clock compensation) —— **计算考点**

- **重同步频率计算**：假设两个时钟的漂移率均为 R，则最大差异率为 2R。为了使偏差保持在 D 以内，必须每隔 **$D/2R$** 秒进行一次重同步。
- **校正原则**：**时间绝不能倒流 (Time must never run backwards)**。若本地时钟快了，应通过软件减慢其增加速率，而非直接拨回过去。

### 6. 同步系统中的同步 (Synchronous systems case) —— **计算考点**

- 在已知消息延迟边界 [MIN, MAX] 的同步系统中，接收方收到发送时间为 $t$ 的消息后，将时钟设为 **$t + (MAX+MIN)/2$**。
- 此时的最大**偏移 (Skew)** 为 **$(MAX-MIN)/2$**。

### 7. Cristian 算法 (Cristian’s algorithm) —— **计算考点**

![image-20251229155601959](./assets/image-20251229155601959.png)

- **原理**：客户端通过请求-回复测量往返时间。估计传播时间为 **$p = (T1 - T0 - h) / 2$**（其中 h 是中断处理时间），时钟设为 **$UTC + p$**。
- **局限性**：存在单点故障和瓶颈问题；可能受到故障服务器或伪造服务器的影响。

### 8. Berkeley 算法 (The Berkeley algorithm) —— **重点列表**

![image-20251229155656502](./assets/image-20251229155656502.png)

- **运行逻辑**：由**协调者 (Master)** 轮询从属服务器（Slaves）获取时间；Master 通过往返时间估计 Slaves 的时间，计算所有读数的**平均值 (Average)**（忽略偏差过大的时钟）；最后向各 Slave 发送所需的时钟**调整值 (Adjustment)**。
- **容错性**：能够消除故障时钟的影响。

### 9. 网络时间协议 (Network Time Protocol, NTP)

<img src="./assets/image-20251229160348712.png" alt="image-20251229160348712" style="zoom: 80%;" />

- **层级结构**：主服务器（一级）连接 UTC，二级服务器与一级同步，以此类推，支持大规模扩展。
- **同步模式**：包括多播（LAN 使用）、过程调用（类似 Cristian 算法）和**对称协议 (Symmetric protocol)**（精度最高）。

### 10. 逻辑时间与事件顺序 (Logical time & Event ordering) —— **重点概念**

- **Happens-before 关系 ($\to$)**：定义为同一进程内的先后顺序，或消息发送与接收的顺序。
- **并发 (Concurrent, $a || b$)**：两个事件之间不存在因果关系（既不是 $a \to b$ 也不是 $b \to a$）。

![image-20251229160447667](./assets/image-20251229160447667.png)

### 11. Lamport 逻辑时钟 (Logical clocks) —— **重点列表/计算**

![image-20251229160601744](./assets/image-20251229160601744.png)

- 更新规则：

  1. 进程发送消息前，逻辑时钟 L 递增。

     > Note a -> b implies T(a) < T(b)

  2. 接收方收到带有时间戳 $t$ 的消息后，将其时钟设为 **$max(L_Q, t) + 1$**。

- **全序 (Total order)**：若逻辑时间戳相等，通过进程 ID 排序：$(T(a), pid) < (T(b), qid)$。

### 12. 向量时钟 (Vector clocks)

- **定义**：每个进程维护一个包含 N 个时钟的数组（N 为进程数）。
- **核心优势**：向量时间戳可以准确判断事件是因果相关还是并发的（例如 $VT(b) < VT(c)$ 则 $b \to c$）。

![image-20251229160852444](./assets/image-20251229160852444.png)

> 在分布式系统的**向量时钟（Vector Timestamps）**算法中，每个进程都维护一个长度为 $N$（进程总数）的向量。在这个例子中有 3 个进程，$p_1, p_2, p_3$，所以向量的格式是 $(p_1, p_2, p_3)$。
>
> 事件 $e$ 的坐标是 $(0, 0, 1)$，原因如下：
>
> **1. 向量时钟的更新规则**
>
> - **初始状态：** 所有进程的向量都从 $(0, 0, 0)$ 开始。
> - **本地事件：** 当进程 $p_i$ 发生一个事件时，它会将自己对应位置的数值 **+1**。
> - **接收消息：** 当进程收到消息时，它会将自己对应位置 **+1**，并对向量中其他位置取“本地值”与“收到值”的**最大值（Max）**。
>
> **2. 分析事件 $e$**
>
> 观察图中 $p_3$ 这一行：
>
> - **它是 $p_3$ 的第一个事件：** 按照规则，$p_3$ 需要在向量的第 3 个位置加 1。
> - **没有外部依赖：** 在事件 $e$ 发生之前，**没有任何箭头（消息）**指向 $e$。这意味着 $p_3$ 在此时还没有收到来自 $p_1$ 或 $p_2$ 的任何信息。
> - **计算过程：**
>   - 初始：$(0, 0, 0)$
>   - $p_3$ 发生本地事件 $e$：第三位加 1。
>   - 结果：$(0, 0, 1)$。
>
> ------
>
> ### 对比理解
>
> 为了让你更清楚，我们可以对比一下事件 **$c$**：
>
> - $c$ 是 $p_2$ 的第一个事件，本该是 $(0, 1, 0)$。
> - 但 $c$ 接收了来自 $p_1$ 的消息 $m_1$，消息携带的向量是 $(2, 0, 0)$。
> - 所以 $c$ 的值是 $\max((0, 1, 0), (2, 0, 0)) = (2, 1, 0)$。
>
> **总结：** $e$ 之所以是 $(0, 0, 1)$，是因为它纯粹是 $p_3$ 的自主行为，在那个时间点，它还没“听说”过 $p_1$ 或 $p_2$ 发生的任何事情。



## L8

根据课程录音（Recording）、Final Review 标注重点及 PPT 讲义，以下是按照 PPT 逻辑顺序整理的 Lecture 8《协调与共识》（Coordination and Agreement）考试重点：

### 1. 协调的必要性与困难 (Why Coordination?)

- **用途列表**：
  - 用于**for resource sharing 资源共享**（records in a database/files/a shared bulletin board）
  - **to agree on actions 动作达成一致**（如事务的提交/中止）
  - **to dynamically re-assign the role of master 动态分配主节点角色**（如主时间服务器崩溃后选出新主节点）。
- **困难原因**：**中心化方案 (Centralised solutions)** 会造成瓶颈；**固定主从结构(Fixed master-slave arrangements )**无法应对崩溃；必须容忍**链路故障和进程崩溃(Failures must be tolerated if possible)**; **Varying network topologies**;  **Impossibility results**

### 2. 故障假设与检测 (Failure Assumptions & Detection)

- **故障检测服务 (Failure detection service)**：进程通过每隔 T 秒发送“P is here”消息来让检测器记录存活状态。
- **故障观察状态**：**怀疑 (Suspected)**（通信缓慢）、**未怀疑 (Unsuspected)**（无保证）和**已故障 (Failed)**（确定已崩溃）。

### 3. 分布式互斥 (Distributed Mutual Exclusion, DME)

为了执行**临界区 (Critical Section, CS)**，必须满足以下需求：

- **ME1 (Safety)**：同一时间最多只有一个进程在 CS 中。

- **ME2 (Liveness)**：进入和退出 CS 的请求最终会被准许。

- **ME3 (Ordering)**：可选需求，按**因果顺序 (Causal order)** 准许进入。

- 中心化服务 (Centralised service)：

  <img src="./assets/image-20251229171007553.png" alt="image-20251229171007553" style="zoom:67%;" />

  - 由单一服务器发放令牌。
  - **缺点**：服务器是性能瓶颈，且存在**单点故障**（服务器崩溃）风险。

### 4. 基于环的算法 (Ring-based algorithm)

<img src="./assets/image-20251229171022560.png" alt="image-20251229171022560" style="zoom:67%;" />

- **逻辑环**：进程组成逻辑环并传递**令牌 (Token)**。
- **特点**：无中心瓶颈；但持续消耗网络带宽，且进入延迟取决于环的大小；不满足 ME3 顺序。

### 5. Ricart-Agrawala 算法

<img src="./assets/image-20251229171201165.png" alt="image-20251229171201165" style="zoom:67%;" />

- **原理**：基于**组播通信 (Multicast communication)** 和 **Lamport 逻辑时钟**。

<img src="./assets/image-20251229171238359.png" alt="image-20251229171238359" style="zoom:67%;" />

- 流程：
  - 状态分为 **RELEASED**（释放）、**WANTED**（想要）和 **HELD**（持有）。
  - 请求进入时发送带时间戳的组播，当收到所有其他进程的回复后方可进入。
  - **冲突解决**：同时请求时，时间戳小的优先。该算法满足强化的 ME3 属性。

### 6. 选举算法 (Leader Election)

![image-20251229171337825](./assets/image-20251229171337825.png)

- **目标**：选出唯一的**主协调者 (Master co-ordinator)**。
- 需求：
  - **LE1**：每个进程都知道唯一的 Leader 标识符（通常是最大的 UID）。
  - **LE2**：所有进程最终都能发现 Leader。

### 7. Chang & Roberts 算法 ?

- **场景**：单向环、异步模型。状态分为**参与者 (Participant)** 和**非参与者 (Non-participant)**。
- **选举消息 (Election message)**：非参与者收到消息后，转发自身 UID 与收到 UID 中的较大者，并变为参与者。
- **当选消息 (Elected message)**：当发起者收到自己的 UID 时成为 Leader，并发送当选消息。
- **性能**：最坏情况下需要 **3 次往返 (3 round-trips)** 才能完成选举和通告。

### 8. 共识/一致性 (Consensus/Agreement)

- **核心逻辑**：进程从**未决状态 (Undecided)** 开始，交换提议值，最终进入**已决定状态 (Decided)**。

  <img src="./assets/image-20251229171735456.png" alt="image-20251229171735456" style="zoom:50%;" />

- Why?

  - used when it is necessary to agree on actions
    -  in transaction processing
    -  mutual exclusion
    - in control systems

- 需求 (Requirements)：

  - **终止性 (Termination)**：所有正确进程最终都会设置其决定值。
  - **一致性 (Agreement)**：任意两个正确进程的决定值必须相同。
  - **完备性 (Integrity)**：如果所有正确进程提议相同值，则决定值必须是该值。

### 9. 拜占庭将军问题 (Byzantine generals)

- **定义**：处理**任意/拜占庭故障 (Arbitrary/Byzantine failures)**，即进程可能撒谎或提供矛盾信息。
- **完备性**：如果指挥官是正确的，则所有正确的副官必须决定指挥官发送的值。

### 10. 同步与异步系统中的共识 (Consensus Systems)

- 同步系统 (Synchronous)：
  - 可容忍进程崩溃。
  - **计算考点**：为了容忍 $f$ 个进程崩溃，至少需要 **$f+1$ 轮 (f+1 rounds)** 交换。
  - **拜占庭限制**：在同步系统中，若无数字签名，当 **$N \le 3f$** 时无法达成共识；必须满足 **$N \ge 3f + 1$**。
- 异步系统 (Asynchronous)：
  - **FLP 不可能性**：即使只有一个进程故障，也无法保证一定达成共识。

> 针对这两项核心限制，以下是根据讲义和录音逻辑设计的两道模拟计算题：
>
> **例题 1：同步系统崩溃容错计算（$f+1$ 轮限制）**
>
> **背景**：在一个同步分布式系统中，进程通过多轮组播交换提议值。为了确保在存在进程崩溃（Crash failures）的情况下达成共识，算法必须运行足够的轮次，以便所有正确的进程都能获得相同的值集,。
>
> **题目**： 某系统包含 **12 个进程**，根据评估，该系统在运行过程中最多可能有 **5 个进程** 因故障崩溃。
>
> 1. 为了满足一致性（Agreement）要求，该算法至少需要执行多少轮（Rounds）？
> 2. 在最后一轮结束后，进程应该如何决定最终的共识值？
>
> **答案解析**：
>
> 1. **计算**：容忍 $f$ 个崩溃故障需要 **$f+1$** 轮,。这里 $f=5$，所以需要 $5 + 1 = \mathbf{6}$ **轮**。
> 2. **决策**：在第 $f+1$ 轮结束时，每个进程从其收集到的所有值集中选择**最小值（Minimum）**作为决策值,。
>
> ------
>
> **例题 2：拜占庭故障容错计算（$3f+1$ 限制）**
>
> **背景**：在处理任意/拜占庭故障（Arbitrary/Byzantine failures）时，故障进程可能会发送伪造或矛盾的信息。在不使用数字签名的同步系统中，共识的达成对进程总数 $N$ 与故障数 $f$ 有严格的比例限制,。
>
> **题目**： 一个分布式防御网络由 **16 个节点** 组成。该网络需要通过共识协议来决定是否启动防御程序。
>
> 1. 如果该网络中存在表现出恶意行为（发送矛盾信息）的“叛徒”节点，该系统最多能容忍多少个（$f$）这样的故障节点？
> 2. 如果故障节点的数量增加到 **6 个**，此时系统还能保证达成一致的决定吗？请简述原因。
>
> **答案解析**：
>
> 1. 计算：在拜占庭问题中，必须满足 $N \ge 3f + 1$才能达成共识。
>    - $16 \ge 3f + 1 \Rightarrow 15 \ge 3f \Rightarrow f \le 5$。
>    - 因此，最多能容忍 **5 个** 故障节点。
> 2. **结论与原因**：**不能**。因为当 $N \le 3f$ 时（此处 $16 \le 3 \times 6$），正确进程无法通过多数投票区分真实信息与谎言，从而违反一致性原则,。
>
> ------
>
> **复习提示**：教授在录音中提到，考试中的计算通常就是这种基础的代数运算，重点在于通过计算展示你对“$f+1$”和“$3f+1$”这些核心概念的理解。



## L9-12

根据录音 和期末复习指南，教授强调考试重点在于讲义中的**基本概念 (Basic concepts)**、**定义 (Definitions)** 以及**列表 (Lists)**。教授明确表示，考试不会超出讲义范围。

以下是 Lecture 9-12 的考试重点整理：

### Lecture 9: 云计算基础 (Cloud Fundamentals)

- **云计算定义 (Definition)**：云是一种分布式系统，由互联且**虚拟化 (Virtualized)** 的计算机组成，根据服务水平协议 (SLA) 动态提供统一的计算资源。
- **传统计算 vs. 云计算**：传统模式是“购买并拥有”，具有高额**资本支出 (High CapEx)**；云模式是“订阅并使用”，采用**按需付费 (Pay as you go)** 模式。
- 云部署模型 (Deployment Models)**三种类型**：
  - **公有云 (Public Clouds)**：由第三方提供，向公众开放。
  - **私有云 (Private Clouds)**：企业内部数据中心，供内部使用。
  - **混合云 (Hybrid Clouds)**：私有云容量不足时，通过 **Cloudbursting** 租用公有云资源。
- 服务参考模型 (Reference Model)：
  - **SaaS (Software as a Service)**：面向终端用户，如 Google Docs, Facebook。
  - **PaaS (Platform as a Service)**：提供开发与运行环境，如 Google AppEngine, Hadoop。
  - **IaaS (Infrastructure as a Service)**：提供虚拟化服务器、存储和网络，如 Amazon EC2。

* **5 大基本特征**：按需自服务、广泛网络访问、资源池化、快速弹性、可计量服务。

  ![image-20251229202519549](./Lab重点/assets/image-20251229202519549.png)

* **重要示意图**：lab14-2 包含一张**经典的责任划分图**，展示了用户与提供商在不同模型下分别管理的层级。

  <img src="./Lab重点/assets/image-20251229202550022.png" alt="image-20251229202550022" style="zoom:67%;" />

### Lecture 10: 云架构 (Cloud Architectures)

- **面向服务计算 (Service Oriented Computing)**：服务封装了功能组件，边界明确且具有自治性。

- **SOA 参考模型**：强调**互操作性 (Interoperability)**、**松耦合 (Loose coupling)**、**抽象化 (Abstraction)** 和**可重用性 (Reusability)**。

- **Web 服务 (Web Services)**：实现 SOA 的主流技术，基于 HTTP, SOAP, XML, WSDL 等标准。

- **PaaS 的角色**：提供**运行时框架 (Runtime Framework)**、自动化应用部署和资源管理。

  ![image-20251229175100635](./assets/image-20251229175100635.png)

### Lab Supplement: Big Data (Hadoop & Spark)

#### Lab 9: Hadoop 与 MapReduce
*   **Hadoop 原则**：**移动计算比移动数据更便宜 (Moving Computation is Cheaper than Moving Data)**。

*   **HDFS (Hadoop Distributed File System)**：
    
    <img src="./Lab重点/assets/image-20251229193534511.png" alt="image-20251229193534511" style="zoom:67%;" />
    
    *   **知识点讲解**：
        *   特性：分布式、容错、**仅限追加 (Append-only)**。
        *   架构：**NameNode**（元数据管理）和 **DataNodes**（数据块存储）。
        * **容错**：通过**心跳 (Heartbeat)** 监测节点故障，并自动进行块复制。
    
      <img src="./Lab重点/assets/image-20251229193952576.png" alt="image-20251229193952576" style="zoom:67%;" />
    
    *   **HDFS vs MPI 对比表**
        | 对比维度 | HDFS | MPI |
        |---|---|---|
        | 目标 | 分布式文件存储与高吞吐数据处理 | 进程间消息传递与并行计算协调 |
        | 数据模型 | 文件与块（持久化存储） | 进程 (rank) 与消息（瞬时通信） |
        | 访问/通信方式 | 客户端通过文件系统 API 读写，NameNode 管理元数据 | 点对点与集合通信（MPI_Comm, MPI_Send/MPI_Recv, 集合操作） |
        | 容错机制 | 数据副本（Replication）、定期心跳检测与恢复 | 通常依赖程序级容错（检查点、重启、冗余算法） |
        | 适用场景 | 大规模数据存储、MapReduce、批处理分析 | 高性能计算（HPC）、数值模拟、需低延迟通信的并行应用 |
    
    <img src="./Lab重点/assets/image-20251229193914285.png" alt="image-20251229193914285" style="zoom:67%;" />

*   **MapReduce 与 YARN**：
    
    * **MapReduce 过程**：Map -> **Sort/Shuffle** -> Reduce（三阶段详解）：
      - **Map 阶段（Map）**：输入被划分为若干 input splits，mapper 对每条记录执行 `map(key, value)`。输出先写内存，满后 spill 到磁盘。
      - **Shuffle & Sort 阶段（Shuffle/Sort）**：Mapper 按 partitioner 分区，中间数据传输到 Reducer（Shuffle），Reducer 进行合并排序。
      - **Reduce 阶段（Reduce）**：Reducer 调用 `reduce(key, list<value>)`，输出到分布式存储。
      
      <img src="./Lab重点/assets/image-20251229194032216.png" alt="image-20251229194032216" style="zoom:67%;" />
      
      ![image-20251229194258692](./Lab重点/assets/image-20251229194258692.png)
      
    * **YARN**：Hadoop 的资源管理与调度框架。
      - **核心角色**：ResourceManager (RM)、NodeManager (NM)、ApplicationMaster (AM)、Container。
      - **工作流程**：RM 启动 AM -> AM 申请 Container -> RM 分配 -> NM 运行任务。
      
        <img src="./Lab重点/assets/image-20251229195347302.png" alt="image-20251229195347302" style="zoom:80%;" />

    * **重要示意图**：lab9-9 展示了 WordCount（单词计数）的完整 MapReduce 工作流图。

      <img src="./Lab重点/assets/image-20251229194131731.png" alt="image-20251229194131731" style="zoom:80%;" />

#### Lab 10: Spark
*   **定义**：**内存分布式数据处理引擎 (In-memory distributed data processing engine)**。
    *   **Why?** 旨在解决 MapReduce 依赖磁盘 I/O 导致的高延迟问题。
    *   **核心特性**：内存中计算、多语言支持 (Scala/Python/Java)、运行于 JVM。

*   **RDD (Resilient Distributed Dataset)**：
    *   **定义**：弹性分布式数据集，Spark 的基本抽象。
    *   **特点**：内存存储 (In-memory)、跨集群分布 (Distributed)、只读/不可变。
    * **优势**：支持 **RDD Caching/Persistence**（避免迭代计算中重复读盘）和 **Lazy execution**。
    
      <img src="./Lab重点/assets/image-20251229201110468.png" alt="image-20251229201110468" style="zoom: 80%;" />
    
      ![image-20251229201204480](./Lab重点/assets/image-20251229201204480.png)
    
*   **Laziness (惰性求值) **：
    *   **Transformations (转换)**：**Lazy** 的，不立即执行，只记录逻辑生成 **DAG**（有向无环图）。
    *   **Actions (动作)**：**触发** 实际计算和执行。
    *   **好处 (Benefits)**：Spark 可分析完整 DAG 从而优化执行计划。

### Lecture 11: 云虚拟化 (Cloud Virtualisation) —— **核心考点**

- **虚拟化层级 (Levels of Virtualisation)**：包括硬件级、操作系统（OS)级、编程语言级和应用 这四个level。

- 敏感指令分类 (Sensitive Instructions)：

  - **行为敏感 (Behavior-sensitive)**：读特权状态（privileged state)的指令。
  - **控制敏感 (Control-sensitive)**：写特权状态的指令。

- 虚拟机管理器 (Hypervisor) 类型：

  - **Type I (Native)**：直接运行在硬件上。

    ![image-20251229175338837](./assets/image-20251229175338837.png)

  - **Type II (Hosted)**：运行在宿主操作系统上。

    ![image-20251229175351076](./assets/image-20251229175351076.png)

- 硬件虚拟化技术分类：

  - **全虚拟化 (Full Virtualization)**：通过二进制翻译拦截特权指令，客户机无需修改（如 VMware）。
  - **准虚拟化 (Paravirtualization)**：非透明，客户机操作系统需修改以通过 **Hypercalls** 与 VMM 协作（如 Xen）。
  - **硬件辅助虚拟化 (Hardware-Assisted)**：利用硬件支持（如 Intel VT）实现隔离。
  - **paritial虚拟化**： 不允许guest OS在完全隔离的环境下执行，只支持部分OS的功能

### Lab Supplement: Containers & Kubernetes

#### Lab 12: 虚拟化与容器
*   **虚拟化 (Virtualization)**：
    * **定义**：创建硬件的虚拟表现，支持云服务（IaaS）。
    * **Hypervisor (VMM)**：
        * **Type 1 (Native)**：直接运行在硬件上（性能好）。
        * **Type 2 (Hosted)**：运行在宿主 OS 上（如 VirtualBox）。
    
      <img src="./Lab重点/assets/image-20251229201507445.png" alt="image-20251229201507445" style="zoom:67%;" />

*   **Docker 容器化**：
    *   **容器 vs VM**：
        *   **Container**：共享宿主 OS 内核，轻量（无 OS 开销）、启动快、可移植。
        *   **VM**：每个 VM 有完整 OS，隔离性强但重。
    *   **Docker 核心概念**：
        *   **Registry**：存储镜像的地方（如 Docker Hub）。
        *   **Image**：只读模板（应用 + 依赖）。
        * **Container**：Image 的运行实例。
        
          ![image-20251229201635984](./Lab重点/assets/image-20251229201635984.png)
    * **架构**：Client (CLI) -> Docker Daemon (Host) -> Registry。
    
      ![image-20251229201647616](./Lab重点/assets/image-20251229201647616.png)

#### Lab 12 & 13: Kubernetes (K8s)
*   **定义**：开源容器编排平台，用于自动部署、扩展和管理容器化应用。
*   **Features**：自动装箱、自愈、水平扩展、服务发现与负载均衡。

*   **K8s 组件 (Components)**：
    
    <img src="./Lab重点/assets/image-20251229202106117.png" alt="image-20251229202106117" style="zoom:67%;" />
    
    *   **Control Plane (控制面)**：
        *   `etcd`：分布式 KV 存储（集群状态），基于 Raft。
        *   `API Server`：核心入口，暴露 API。
        *   `Scheduler`：决定 Pod 跑在哪个节点。
        *   `Controller Manager`：维持系统状态。
    *   **Worker Node (工作节点)**：
        *   `kubelet`：节点代理，管理本机 Pod。
        *   `kube-proxy`：网络代理，处理 Service 网络规则。
        *   `Container Runtime`：运行容器。

*   **资源对象 (Resources)**：
    *   **Pod**：最小部署单元（一组容器）。
    *   **ReplicaSet/Deployment**：管理无状态应用副本。
    *   **StatefulSet**：有状态应用。
    *   **Service**：暴露服务入口。
    
    <img src="./Lab重点/assets/image-20251229202025690.png" alt="image-20251229202025690" style="zoom:67%;" />
    <img src="./Lab重点/assets/image-20251229201954635.png" alt="image-20251229201954635" style="zoom:67%;" />

#### Lab 13: K8s 调度策略
*   **Kubernetes Scheduler**：
    *   **调度框架流程**：Filtering (过滤) -> Scoring (打分) -> Binding (绑定)。

*   **调度约束策略 (Filtering)**：
    *   **nodeSelector**：基于 Label 精确匹配。
    *   **Node Affinity (节点亲和性)**：支持 `In`, `NotIn`, `Gt`, `Lt` 等操作符，比 nodeSelector 灵活。
    *   **Pod Affinity / Anti-affinity (Pod 亲和/反亲和)**：基于**正在运行的 Pod** 的 Label 调度（如 Web 和 DB 亲和，高负载互斥）。
    *   **Taints & Tolerations (污点与容忍)**：
        *   **Taints** (Node)：排斥 Pod。
        *   **Tolerations** (Pod)：忍受污点。
        *   **用途**：专用节点、隔离 Master。

  

