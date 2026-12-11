from anthropic import AnthropicBedrock

# Endpoint bedrock-runtime, Region eu-west-1
client = AnthropicBedrock(aws_region="eu-west-1")

# Profilo di inferenza geografico EU: la richiesta resta in Europa
MODEL_ID = "eu.anthropic.claude-sonnet-4-6"

message = client.messages.create(
    model=MODEL_ID,
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
)

for block in message.content:
    if block.type == "text":
        print(block.text)

# FinOps: i token sono l'unita' di costo
print("---")
print(f"Model:         {MODEL_ID}")
print(f"Input tokens:  {message.usage.input_tokens}")
print(f"Output tokens: {message.usage.output_tokens}")