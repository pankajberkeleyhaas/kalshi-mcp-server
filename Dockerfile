# Kalshi MCP Server & Dashboard Dockerfile
FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml README.md ./
# Add an empty README.md if it doesn't exist
RUN touch README.md

COPY src/ ./src/

RUN pip install --no-cache-dir .

# Expose port for dashboard
ENV PORT=8080
EXPOSE 8080

# Run the web dashboard by default for Cloud Run
CMD ["python", "-m", "kalshi_mcp.web.app"]
