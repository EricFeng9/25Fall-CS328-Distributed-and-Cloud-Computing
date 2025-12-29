FROM python:3.11-slim

#工作目录
WORKDIR /app
#复制依赖文件并安装
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#复制所有 gRPC proto 文件和应用代码
COPY . .

#在容器内部生成 gRPC 客户端
RUN python -m grpc_tools.protoc \
    -I. \
    --python_out=. \
    --grpc_python_out=. \
    db_service.proto logging_service.proto

#暴露FastAPI应用运行的端口
EXPOSE 8000

# 容器的启动命令
# 使用 uvicorn 来运行 FastAPI 应用
# --host 0.0.0.0 让服务可以从容器外部访问
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]