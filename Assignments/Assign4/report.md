## CS328 - 分布式与云计算 - Assignment 4 报告（中文）

**2025年12月10日**  
**Junming Feng - 12311031**

---

## 1. 引言
本次作业在本地 Kind 集群上完成 Kubernetes 部署与调度实验，一共有两个任务：  
1、任务0：构建带 Pod/节点信息与优雅停机的 Flask 服务，容器化并在 4 节点 Kind 集群中以 Deployment+Service 方式部署、滚动升级。  
2、任务1：在 6 节点 Kind 集群上验证节点标签/污点、反亲和与加权节点亲和，观察扩容时的调度分布，并通过容忍度使 5 副本落在 5 个节点。  
实验过程和结果均按要求截图，存放于 `results/`，命令与关键输出记录于 `run.md`。

---

## 2. 实验环境与关键配置
- **本地环境**：WSL2 + Docker (29.1.2) + Kind (v0.23.0，node v1.30.0)。  
- **应用代码**：`flask_app/app.py`，根路径返回 Pod/Pod IP/节点名，`/chat/<username>` 问候接口，捕获 SIGTERM/SIGINT 实现优雅停机；`Dockerfile` 基于 `python:3.11-slim`，镜像标签 1.0.0/1.0.1。  
- **任务0集群与资源**：  
  - Kind：`t0/kind-config.yaml`（1 control-plane + 3 worker）。  
  - 部署：`t0/t0.yaml`，4 副本，readiness/liveness 探针，`maxUnavailable=1`、`maxSurge=1`，Service 类型 ClusterIP。  
- **任务1集群与资源**：  
  - Kind：`t1/kind-config.yaml`（1 control-plane + 5 worker）。  
  - 节点标签：worker → `usage=normal`；worker2/3 → `usage=normal, capability=powerful`；worker4/5 → `usage=backup`。  
  - 污点：worker3 `class=vip:NoSchedule`。  
  - 部署：`t1/t1.yaml`，Pod 反亲和（同节点不放多副本），节点亲和加权（powerful > normal > backup），容忍度允许落到带污点节点。

---

## 3. 任务0：部署与滚动升级
### 3.1 负载均衡验证
在控制平面节点内多次 `curl` 服务 ClusterIP，返回中 `pod_name`、`node_name` 交替变化，表明 Service 将请求轮询分发。  
![image](results/1.png)

### 3.2 Pod 自愈手动删除一个 Pod，Deployment 自动补齐副本数，新 Pod 恢复运行。  
![image](results/2.png)

### 3.3 滚动升级到 1.0.1
重建镜像 `flask-k8s-demo:1.0.1`，`kind load` 后 `kubectl set image` 触发滚更；`kubectl describe deployment` 显示按 `maxUnavailable=1`、`maxSurge=1` 逐步替换，服务可用性保持。  新 API `/chat/<username>` 返回正常。 

结果output:
```bash
# 图片在results/3.png、4.png、5.png、6.png
(distributed) lekge@Lekge2025:~/25fall-distributed/Assignments/Assign4$ cd flask_app
(distributed) lekge@Lekge2025:~/25fall-distributed/Assignments/Assign4/flask_app$ DOCKER_BUILDKIT=0 docker build -t flask-k8s-demo:1.0.1 .
DEPRECATED: The legacy builder is deprecated and will be removed in a future release.
            BuildKit is currently disabled; enable it by removing the DOCKER_BUILDKIT=0
            environment-variable.

Sending build context to Docker daemon  6.144kB
Step 1/8 : FROM bash:3.11-slim
 ---> 7cd0079a9bd8
Step 2/8 : ENV bashDONTWRITEBYTECODE=1     bashUNBUFFERED=1
 ---> Using cache
 ---> af296ba48716
Step 3/8 : WORKDIR /app
 ---> Using cache
 ---> 32a462c93603
Step 4/8 : COPY requirements.txt .
 ---> Using cache
 ---> 58b216d1537c
Step 5/8 : RUN pip install --no-cache-dir -r requirements.txt
 ---> Using cache
 ---> c90e1a92d0c7
Step 6/8 : COPY app.py .
 ---> Using cache
 ---> 961c579eeb0d
Step 7/8 : EXPOSE 5000
 ---> Using cache
 ---> 8248d4be15a1
Step 8/8 : CMD ["bash", "app.py"]
 ---> Using cache
 ---> 8c9334ef7daf
Successfully built 8c9334ef7daf
Successfully tagged flask-k8s-demo:1.0.1
(distributed) lekge@Lekge2025:~/25fall-distributed/Assignments/Assign4/flask_app$ cd ..
(distributed) lekge@Lekge2025:~/25fall-distributed/Assignments/Assign4$ kind load docker-image flask-k8s-demo:1.0.1 --name a4-t0
Image: "flask-k8s-demo:1.0.1" with ID "sha256:8c9334ef7daffad79f924f545274111187f414a21d8bdb41e73e779a42fce009" not yet present on node "a4-t0-worker2", loading...
Image: "flask-k8s-demo:1.0.1" with ID "sha256:8c9334ef7daffad79f924f545274111187f414a21d8bdb41e73e779a42fce009" not yet present on node "a4-t0-control-plane", loading...
Image: "flask-k8s-demo:1.0.1" with ID "sha256:8c9334ef7daffad79f924f545274111187f414a21d8bdb41e73e779a42fce009" not yet present on node "a4-t0-worker3", loading...
Image: "flask-k8s-demo:1.0.1" with ID "sha256:8c9334ef7daffad79f924f545274111187f414a21d8bdb41e73e779a42fce009" not yet present on node "a4-t0-worker", loading...
(distributed) lekge@Lekge2025:~/25fall-distributed/Assignments/Assign4$ kubectl set image deployment/flask-demo flask-demo=flask-k8s-demo:1.0.1
(distributed) lekge@Lekge2025:~/25fall-distributed/Assignments/Assign4$ kubectl rollout status deployment/flask-demo
deployment "flask-demo" successfully rolled out
(distributed) lekge@Lekge2025:~/25fall-distributed/Assignments/Assign4$ kubectl describe deployment/flask-demo
Name:                   flask-demo
Namespace:              default
CreationTimestamp:      Wed, 10 Dec 2025 11:07:35 +0800
Labels:                 app=flask-demo
Annotations:            deployment.kubernetes.io/revision: 2
Selector:               app=flask-demo
Replicas:               4 desired | 4 updated | 4 total | 4 available | 0 unavailable
StrategyType:           RollingUpdate
MinReadySeconds:        0
RollingUpdateStrategy:  1 max unavailable, 1 max surge
Pod Template:
  Labels:  app=flask-demo
  Containers:
   flask-demo:
    Image:      flask-k8s-demo:1.0.1
    Port:       5000/TCP (http)
    Host Port:  0/TCP (http)
    Liveness:   http-get http://:http/ delay=5s timeout=1s period=10s #success=1 #failure=3
    Readiness:  http-get http://:http/ delay=3s timeout=1s period=5s #success=1 #failure=3
    Environment:
      POD_NAME:     (v1:metadata.name)
      POD_IP:       (v1:status.podIP)
      NODE_NAME:    (v1:spec.nodeName)
    Mounts:        <none>
  Volumes:         <none>
  Node-Selectors:  <none>
  Tolerations:     <none>
Conditions:
  Type           Status  Reason
  ----           ------  ------
  Available      True    MinimumReplicasAvailable
  Progressing    True    NewReplicaSetAvailable
OldReplicaSets:  flask-demo-95c5995db (0/0 replicas created)
NewReplicaSet:   flask-demo-7754579d9 (4/4 replicas created)
Events:
  Type    Reason             Age   From                   Message
  ----    ------             ----  ----                   -------
  Normal  ScalingReplicaSet  41m   deployment-controller  Scaled up replica set flask-demo-95c5995db to 4
  Normal  ScalingReplicaSet  37m   deployment-controller  Scaled up replica set flask-demo-7754579d9 to 1
  Normal  ScalingReplicaSet  37m   deployment-controller  Scaled down replica set flask-demo-95c5995db to 3 from 4
  Normal  ScalingReplicaSet  37m   deployment-controller  Scaled up replica set flask-demo-7754579d9 to 2 from 1
  Normal  ScalingReplicaSet  37m   deployment-controller  Scaled down replica set flask-demo-95c5995db to 2 from 3
  Normal  ScalingReplicaSet  37m   deployment-controller  Scaled up replica set flask-demo-7754579d9 to 3 from 2
  Normal  ScalingReplicaSet  37m   deployment-controller  Scaled down replica set flask-demo-95c5995db to 1 from 2
  Normal  ScalingReplicaSet  37m   deployment-controller  Scaled up replica set flask-demo-7754579d9 to 4 from 3
  Normal  ScalingReplicaSet  37m   deployment-controller  Scaled down replica set flask-demo-95c5995db to 0 from 1
```

### 3.4 任务0完整命令流程
```bash
# 负载均衡验证（集群内访问）
docker exec -it a4-t0-control-plane sh
curl http://10.96.193.36:5000/  # 多次执行观察不同 pod_name/node_name

# 删除 Pod 观察自愈
kubectl get pods
kubectl delete pod <某个pod名称>
kubectl get pods

# 构建并滚动升级到 1.0.1（本地镜像，导入 Kind，更新 Deployment）
cd flask_app
DOCKER_BUILDKIT=0 docker build -t flask-k8s-demo:1.0.1 .
cd ..
kind load docker-image flask-k8s-demo:1.0.1 --name a4-t0
kubectl set image deployment/flask-demo flask-demo=flask-k8s-demo:1.0.1
kubectl rollout status deployment/flask-demo
kubectl describe deployment/flask-demo
```

---

## 4. 任务1：调度策略与扩容观察
### 4.1 初始与逐步扩容
- 依次扩容副本数 1→2→3→4→5，观察节点分布：  
  - 1 副本：落在 powerful 节点。  
  - 2 副本：分布在 powerful + normal。  
  - 3 副本：加入 backup 节点。  
  - 4 副本：覆盖 powerful/normal/backup 组合。  
  - 5 副本（未加容忍度时）：因 worker3 污点且无容忍度，第 5 副本 Pending。  
  ![image](results/7.png)  
  ![image](results/8.png)  
  ![image](results/8-1.png)  
  ![image](results/8-2.png)  
  ![image](results/9.png)

### 4.2 加容忍度后的五节点分布
在 Deployment Pod 模板添加容忍度 `class=vip:NoSchedule`，再次扩容到 5 副本，5 个 Pod 分布到 worker、worker2、worker3、worker4、worker5，各 1 个，反亲和生效。  
![image](results/10.png)

### 4.3 任务1完整命令流程
```bash
# 加载镜像到集群
kind load docker-image flask-k8s-demo:1.0.1 --name a4-t1

# 应用配置并查看初始 1 副本
kubectl apply -f t1/t1.yaml
kubectl get pods -o wide

# 扩容 2 副本
kubectl scale deployment flask-demo --replicas=2
kubectl get pods -o wide

# 扩容 3 副本
kubectl scale deployment flask-demo --replicas=3
kubectl get pods -o wide

# 扩容 4 副本
kubectl scale deployment flask-demo --replicas=4
kubectl get pods -o wide

# 扩容 5 副本
kubectl scale deployment flask-demo --replicas=5
kubectl get pods -o wide

# 让 5 副本落到 5 节点：在 Deployment 的 spec.template.spec 添加容忍度
# （已在 t1.yaml 添加）
kubectl apply -f t1/t1.yaml
kubectl scale deployment flask-demo --replicas=5
kubectl get pods -o wide
```

### 4.4 现象与原因
- 为什么反亲和：不想把多个副本挤在同一台节点上，降低单点故障风险。
- 为什么节点亲和加权：调度器会“先挑好的”，优先 powerful，其次 normal，最后才去 backup。
- 为什么要容忍度：worker3 有污点 `class=vip`，不加容忍度就进不去，加上后才能把第 5 个副本也落进去，凑满 5 个不同节点。

---

## 5. Bonus：未来云计算实验建议
- 实验意义：在个人电脑上实践“小型 LLM/多模态推理服务”，把分布式与云计算的关键概念（服务化接口、资源调度、并发与观测、弹性策略）映射到 AI 工作负载，感受云原生在 AI 场景下的落地。
- 实验目标：用极低成本跑通一个可用的推理服务，同时支持批量与流式接口，并能采集和分析性能数据（QPS、延迟、资源占用），做出简单调优。
- 具体实验设计（单机即可）：  
  1) 模型与运行时：选 1B~3B 量化 LLM（如 Phi-3-mini 或 Qwen2.5-1.5B 4bit），多模态可用轻量 VLM（如 Phi-3.5-vision/llava-phi 4bit）；运行时用 `ollama` 或 `llama.cpp`，CPU 可跑，6~8GB 入门 GPU 更稳。  
  2) 服务接口：用 Flask/FastAPI 作为代理层，暴露 `/v1/chat`（单条）、`/v1/batch`（JSON 列表批量）、`/v1/stream`（SSE/WebSocket 流式）三类入口，后端调用本地模型进程。  
  3) 批量与流式处理：批量接口做简单合批，记录吞吐、批处理延迟；流式接口输出 token/段落，关注首 token 延迟与流式稳定性（是否卡顿、断流）。  
  4) 性能观测：在 Flask/FastAPI 中用 `prometheus_client` 暴露指标（QPS、首 token 延迟、整体耗时、CPU/内存/显存占用）。
  5) 压测与调优：用 `hey`/`ab` 压单条与批量接口，尝试 batch size=1/4/8、并发=1/4/8，记录延迟-吞吐曲线，找“可接受延迟下的最大 QPS”；对比 CPU 与（若有）GPU 模式的差异。  
  6) 测试集：准备 10~50 条多轮对话样例，覆盖短/长文本，既测正确性，也测性能和稳定性。

 

