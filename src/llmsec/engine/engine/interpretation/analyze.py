from engine.llm.client import call_llm

def analyze(prompt: str):
    response = call_llm(prompt)

    return {
        "input": prompt,
        "response": response,
        "metadata": {
            "input_length": len(prompt),
            "output_length": len(response),
            "word_count": len(response.split())
        }
    }
