from openai import OpenAI

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key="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",
)

completion = client.chat.completions.create(
  model="openai/gpt-5-nano",
  messages=[
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "Hello, who are you?"
        }
      ]
    }
  ]
)
print(completion.choices[0].message.content)