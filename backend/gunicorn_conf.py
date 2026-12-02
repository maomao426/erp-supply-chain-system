"""Gunicorn 生产启动配置.

开发模式 (当前): uvicorn app.main:app --reload
生产模式:
    gunicorn app.main:app \\
        -c gunicorn_conf.py \\
        --access-logfile - \\
        --error-logfile -

worker 数 = (CPU * 2 + 1), 自动取 min(8, 容器 CPU 限额)
"""
import multiprocessing
import os


bind = f"0.0.0.0:{os.getenv('SERVER_PORT', '8000')}"
workers = int(os.getenv("GUNICORN_WORKERS", min(8, multiprocessing.cpu_count() * 2 + 1)))
worker_class = "uvicorn.workers.UvicornWorker"
timeout = 120
keepalive = 5
max_requests = 1000
max_requests_jitter = 50
preload_app = True
