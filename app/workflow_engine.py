import random


def verify_external_dependency():
    # simulate random failure
    if random.random() < 0.5:
        raise Exception("External service failed")

    return True

def retry_external_check(max_retries=3):

    for attempt in range(max_retries):
        try:
            verify_external_dependency()
            return "verified"

        except Exception:
            if attempt == max_retries - 1:
                return "manual_review"

def process_workflow(rule_results, workflow_config):

    success_state = workflow_config["success_state"]
    failure_state = workflow_config["failure_state"]

    # if any rule fails → reject
    for result in rule_results:
        if result["result"] == "fail":
            return {
                "decision": failure_state,
                "rule_trace": rule_results
            }

    # simulate external dependency
    dependency_status = retry_external_check()

    if dependency_status == "manual_review":
        return {
            "decision": "manual_review",
            "rule_trace": rule_results
        }

    return {
        "decision": success_state,
        "rule_trace": rule_results
    }

