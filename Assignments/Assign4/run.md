# Task 0：
验证负载均衡（多次请求看分发）：
```bash
docker exec -it a4-t0-control-plane sh
# 在节点内执行：
curl http://10.96.193.36:5000/
# 重复多次，观察 pod_name 和 node_name 是否不同
```
![image](results/1.png)


删除 Pod 观察自愈：
```bash
docker exec -it a4-t0-control-plane sh
# 在节点内执行：
kubectl get pods
kubectl delete pod <某个pod名称>
kubectl get pods
# 验证是否有新节点的被创建
```
![image](results/2.png)

验证新 API：
```bash
# 图片在results/3.png、4.png、5.png、6.png
# 确保 /chat API 已在代码中（已存在）
cd flask_app
DOCKER_BUILDKIT=0 docker build -t flask-k8s-demo:1.0.1 .
cd ..
kind load docker-image flask-k8s-demo:1.0.1 --name a4-t0
kubectl set image deployment/flask-demo flask-demo=flask-k8s-demo:1.0.1
kubectl rollout status deployment/flask-demo
kubectl describe deployment/flask-demo  # 查看 rollout 事件
```
结果output:
```bash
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


# Task1
```bash
# 加载镜像到集群
kind load docker-image flask-k8s-demo:1.0.1 --name a4-t1

# 应用配置
kubectl apply -f t1/t1.yaml

# 查看初始状态（1个副本）
kubectl get pods -o wide
```
![image](results/7.png)

```bash
# 扩容到 2 个副本
kubectl scale deployment flask-demo --replicas=2
kubectl get pods -o wide
```
![image](results/8.png)

```bash
# 扩容到 3 个副本
kubectl scale deployment flask-demo --replicas=3
kubectl get pods -o wide
```
![image](results/8-1.png)

```bash
# 扩容到 4 个副本
kubectl scale deployment flask-demo --replicas=4
kubectl get pods -o wide
```
![image](results/8-2.png)

```bash
# 扩容到 5 个副本（关键测试）
kubectl scale deployment flask-demo --replicas=5
kubectl get pods -o wide
```
![image](results/9.png)


## 让五个副本落在五个节点：
在 t1/t1.yaml 的 Deployment spec.template.spec 下添加容忍度
```
tolerations:
  - key: class
    operator: Equal
    value: vip
    effect: NoSchedule
```
运行

```bash
kubectl apply -f t1/t1.yaml
# 扩容到 5 个副本
kubectl scale deployment flask-demo --replicas=5
kubectl get pods -o wide
```
![image](results/10.png)