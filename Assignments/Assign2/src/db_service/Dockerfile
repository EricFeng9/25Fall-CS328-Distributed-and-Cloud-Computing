#选择一个基础镜像
FROM python:3.11-slim

#在容器内创建一个工作目录 /app
WORKDIR /app

#将依赖文件复制到容器的/app目录下
COPY requirements.txt .

#安装Python依赖。--no-cache-dir可以减小镜像体积
RUN pip install --no-cache-dir -r requirements.txt

#复制proto文件和服务器代码到容器中
COPY db_service.proto .
COPY server.py .

# 在容器内部，根据proto文件生成gRPC代码
RUN python -m grpc_tools.protoc \
    -I. \
    --python_out=. \
    --grpc_python_out=. \
    db_service.proto

#暴露gRPC服务监听的端口（50051）
EXPOSE 50051

#容器启动时自动运行
CMD ["python", "server.py"]
