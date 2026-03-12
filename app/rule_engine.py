def evaluate_rules(data, rules):
    results = []

    for rule in rules:
        field = rule["field"]
        operator = rule["operator"]
        value = rule["value"]

        input_value = data.get(field)

        passed = False

        if operator == ">":
            passed = input_value > value

        elif operator == "<":
            passed = input_value < value

        elif operator == "==":
            passed = input_value == value

        results.append({
            "rule": rule["name"],
            "input": input_value,
            "result": "pass" if passed else "fail"
        })

    return results