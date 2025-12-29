import os
import signal
import socket
import threading
import time
from flask import Flask, jsonify

app = Flask(__name__)

# 使用事件标记“正在关闭”，用于阻止新请求或早返回
shutting_down = threading.Event()

def get_env_or_default(key, default):
    return os.getenv(key, default)

def current_pod_info():
    """
    返回当前 Pod 相关信息。
    优先使用 Downward API 注入的环境变量；若缺失则回退到主机名/IP。
    """
    pod_name = get_env_or_default("POD_NAME", socket.gethostname())
    pod_ip = get_env_or_default("POD_IP", socket.gethostbyname(socket.gethostname()))
    node_name = get_env_or_default("NODE_NAME", "unknown-node")
    return pod_name, pod_ip, node_name

@app.route("/")
def root():
    if shutting_down.is_set():
        # 已进入优雅停机阶段，提示客户端稍后再试
        return jsonify({"status": "shutting_down"}), 503

    pod_name, pod_ip, node_name = current_pod_info()
    return jsonify({
        "message": "Hello from Flask on Kubernetes!",
        "pod_name": pod_name,
        "pod_ip": pod_ip,
        "node_name": node_name
    })

@app.route("/chat/<username>")
def chat(username):
    if shutting_down.is_set():
        return jsonify({"status": "shutting_down"}), 503

    pod_name, pod_ip, node_name = current_pod_info()
    return jsonify({
        "greet": f"Hi, {username}!",
        "pod_name": pod_name,
        "pod_ip": pod_ip,
        "node_name": node_name
    })

def handle_shutdown_signal(signum, frame):
    """
    捕获 SIGTERM/SIGINT：设置事件，等待在途请求完成，再退出。
    """
    shutting_down.set()
    # 等待少许时间让在途请求结束；可依据业务调整
    time.sleep(2)
    # 退出进程，交由 K8s 回收 Pod
    os._exit(0)

def register_signal_handlers():
    signal.signal(signal.SIGTERM, handle_shutdown_signal)
    signal.signal(signal.SIGINT, handle_shutdown_signal)

def main():
    register_signal_handlers()
    # 监听 0.0.0.0 以便容器内外访问；生产可用 WSGI（gunicorn/uwsgi）
    app.run(host="0.0.0.0", port=5000)

if __name__ == "__main__":
    main()