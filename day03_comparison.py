import time 
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

#two models hosted by Groq
models = {
    "Large model - GPT OSS 120B": "openai/gpt-oss-120b",
    "Small model - GPT OSS 20B": "openai/gpt-oss-20b"
}

#same three prompts for both models
prompts = [
    "Explain generative AI in simple words in three sentences.",
    "Explain Python loops to a complete beginner with one example.",
    "Explain what an ai agent is using a cricket analogy."
]

for model_name, model_id in models.items():

    print("\n" + "=" * 55)
    print(model_name)
    print("=" * 55)

    llm = ChatGroq(
        model=model_id,
        temperature=0.3,
        api_key=api_key
    )

    for i, prompt in enumerate(prompts, start=1):

        start = time.perf_counter()

        response = llm.invoke(prompt)

        end = time.perf_counter()

        elapsed = end - start

        print(f"\nPrompt {i}: {prompt}")
        print(f"Time taken: {elapsed:.2f} seconds")
        print("Answer: ", response.content)