# Lab 5: Instrumenting LLMs with OpenTelemetry

This lab demonstrates how to add observability to LLM applications using OpenTelemetry and Google's Gemini API.

## Overview

| File | Description |
|------|-------------|
| `app.py` | Basic Gemini API call without instrumentation |
| `instrumented.py` | Gemini API with full OpenTelemetry tracing |
| `docker-compose.yml` | Container setup with Aspire dashboard integration |

## Prerequisites

- Docker & Docker Compose
- Gemini API key ([Get one here](https://aistudio.google.com/apikey))
- Aspire dashboard running on `aspire-network`

## Quick Start

### 1. Start the Aspire Dashboard

```bash
docker network create aspire-network

docker run -d --name aspire \
  --network aspire-network \
  -p 18888:18888 \
  -p 18889:18889 \
  -p 18890:18890 \
  mcr.microsoft.com/dotnet/aspire-dashboard:latest
```

### 2. Run the Instrumented App

```bash
docker compose run --rm python python instrumented.py
```

### 3. View Traces

Open the Aspire dashboard at **http://localhost:18888** to see your GenAI traces.

## Configuration

| Environment Variable | Description | Default |
|---------------------|-------------|---------|
| `GEMINI_API_KEY` | Your Gemini API key | Required |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | OTLP collector endpoint | `http://aspire:18889` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | Capture prompt/response content | `false` |

> ⚠️ **Privacy Note**: Setting `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT=true` will record your prompts and LLM responses in telemetry. Only enable in development.

## What Gets Traced

With `GoogleGenerativeAiInstrumentor`, you'll see:
- **Span**: `gemini generate_content` with model, token usage, and latency
- **Events**: Input prompts and output responses (when content capture is enabled)
- **Attributes**: Model name, finish reason, token counts

## Tech Stack

- **LLM**: Google Gemini (`google-genai` SDK)
- **Observability**: OpenTelemetry SDK + OTLP exporter
- **Instrumentation**: `opentelemetry-instrumentation-google-generativeai`
- **Dashboard**: .NET Aspire Dashboard
