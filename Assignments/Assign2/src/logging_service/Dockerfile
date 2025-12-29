FROM python:3.11-slim

#设置工作目录
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY logging_service.proto .
COPY server.py .

#在容器内部生成gRPC代码
RUN python -m grpc_tools.protoc \
    -I. \
    --python_out=. \
    --grpc_python_out=. \
    logging_service.proto

#暴露gRPC服务的端口50052
EXPOSE 50052

CMD ["python", "server.py"]