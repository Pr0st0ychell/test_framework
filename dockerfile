FROM python:3.10

WORKDIR /app

ENV PATH="/root/.local/bin:${PATH}"

# Установка UV
RUN curl -LsSf https://astral.sh/uv/install.sh | sh && uv --version

# Копируем файл зависимостей и исходный код
COPY pyproject.toml .
COPY src ./src

# Установка зависимостей (без dev-зависимостей)
RUN uv pip install --system .

EXPOSE 8000

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
