from app.rule_engine import evaluate_rules

def test_rule_engine_pass():

    rules = [
        {"name": "salary_check", "field": "salary", "operator": ">", "value": 50000}
    ]

    data = {"salary": 60000}

    result = evaluate_rules(data, rules)

    assert result[0]["result"] == "pass"