# 1. 使用 Python 官方版本作為基礎
FROM python:3.11

# 2. 設置環境變數，讓 Python 輸出直接印在螢幕上，方便我們看 Log
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# 3. 安裝 Linux 系統層級的 MySQL 驅動必備工具
RUN apt-get update && apt-get install -y \
    default-libmysqlclient-dev \
    build-essential \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# 4. 設定容器內的工作目錄
WORKDIR /app

# 5. 先把套件清單複製進去並安裝
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# 6. 把目前資料夾的所有程式碼複製進容器
COPY . /app/