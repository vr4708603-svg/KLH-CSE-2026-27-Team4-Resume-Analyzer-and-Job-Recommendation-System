from llm_client import call_ollama
from mongo_logger import log_call
from cost_calculator import calculate_cost


def main():
    prompt = input("Enter your prompt: ")

    result = call_ollama(prompt)

    cost = calculate_cost(
        result["input_tokens"],
        result["output_tokens"]
    )

    log_call({
        "model": "llama3.2",
        "prompt": prompt,
        "response": result["response"],
        "latency": result["latency"],
        "input_tokens": result["input_tokens"],
        "output_tokens": result["output_tokens"],
        "cost": cost,
        "status": "success"
    })

    print("\nAI Response:")
    print(result["response"])

    print("\n--- Monitoring Details ---")
    print("Latency:", round(result["latency"], 2), "seconds")
    print("Input Tokens:", result["input_tokens"])
    print("Output Tokens:", result["output_tokens"])
    print("Estimated Cost:", cost)


if __name__ == "__main__":
    main()