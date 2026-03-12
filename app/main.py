from fastapi import FastAPI
from pydantic import BaseModel
from app.config_loader import load_workflows
from app.rule_engine import evaluate_rules
from app.workflow_engine import process_workflow

app = FastAPI()

# store processed requests
processed_requests = {}
audit_logs = []


class WorkflowRequest(BaseModel):
    request_id: str
    workflow: str
    salary: int
    credit_score: int


@app.post("/process_request")
def process_request(request: WorkflowRequest):

    # check duplicate request
    if request.request_id in processed_requests:
        return {
            "message": "Duplicate request",
            "previous_result": processed_requests[request.request_id]
        }

    workflows = load_workflows()

    workflow_config = workflows[request.workflow]

    rules = workflow_config["rules"]

    input_data = {
        "salary": request.salary,
        "credit_score": request.credit_score
    }

    rule_results = evaluate_rules(input_data, rules)

    decision = process_workflow(rule_results, workflow_config)
    audit_logs.append({
        "request_id": request.request_id,
        "rules": rule_results,
        "decision": decision["decision"]
    })

    # store result
    processed_requests[request.request_id] = decision

    return decision

@app.get("/audit_logs")
def get_audit_logs():
    return audit_logs