def calculate_cost(input_tokens, output_tokens):
    input_cost = input_tokens * 0.00000015
    output_cost = output_tokens * 0.0000006

    total_cost = input_cost + output_cost

    return total_cost