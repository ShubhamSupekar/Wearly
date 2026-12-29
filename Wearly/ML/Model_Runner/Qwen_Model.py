import json
from ollama import chat
from prompts import Face_Analysis_Prompt
from AI_output_structure import Face_Analysis_Prompt_Output

response = chat(
    model="qwen3-vl:8b",
    messages=[
        {
            "role": "system",
            "content": Face_Analysis_Prompt
        },
        {
            "role": "user",
            "content": "Analyze the supplied face image.",
            "images": [
                "/Users/shubham/Projects/20241125_152515.jpg"
            ]
        }
    ],
    format=Face_Analysis_Prompt_Output,
    options={
        "num_ctx": 8192,
        "temperature": 0
    }
)

# Parse the JSON response
analysis_result = json.loads(response.message.content)

print(json.dumps(
    analysis_result,
    indent=4,
    ensure_ascii=False
))