import os
from google import genai

# 1. Import OpenTelemetry classes
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.resources import Resource, SERVICE_NAME
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.google_generativeai import GoogleGenerativeAiInstrumentor

# 2. Setup the Tracer Provider with service name
resource = Resource(attributes={
    SERVICE_NAME: "otel-llm"
})
trace.set_tracer_provider(TracerProvider(resource=resource))

# 3. Setup the OTLP Exporter
# Send traces to the Aspire dashboard via gRPC
otlp_exporter = OTLPSpanExporter(
    endpoint=os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT", "http://aspire:18889"),
    insecure=True
)
trace.get_tracer_provider().add_span_processor(
    BatchSpanProcessor(otlp_exporter)
)

# 4. The Magic Line: Auto-Instrumentation
# This hooks into the Gemini library and automatically captures calls.
GoogleGenerativeAiInstrumentor().instrument()

# --- Your Standard Application Code Below ---

# Create a client using the google-genai SDK (required for instrumentation)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

print("🤖 Asking the model...")
response = client.models.generate_content(
    model="gemini-2.0-flash",
    contents="Explain quantum entanglement in one sentence."
)

print(f"\n💬 Answer: {response.text}")