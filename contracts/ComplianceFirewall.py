# v0.2.16
# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
from genlayer import *
import json
class ComplianceFirewall(gl.Contract):
    has_resolved: bool
    policy_url: str
    submitted_content: str
    decision: str
    overall_risk: u256
    confidence: u256
    legal_score: u256
    financial_score: u256
    policy_score: u256
    safety_score: u256
    reputation_score: u256
    triggered_rules: str
    summary: str
    def __init__(self):
        self.has_resolved=False; self.policy_url=""; self.submitted_content=""
        self.decision="UNKNOWN"; self.overall_risk=u256(0); self.confidence=u256(0)
        self.legal_score=u256(0); self.financial_score=u256(0)
        self.policy_score=u256(0); self.safety_score=u256(0)
        self.reputation_score=u256(0); self.triggered_rules="[]"; self.summary=""
    @gl.public.write
    def validate(self,content:str,rules_url:str):
        if self.has_resolved: raise gl.vm.UserError("Already validated")
        def perform_validation():
            rules=gl.nondet.web.render(rules_url,mode="text")
            task=f'Return JSON compliance assessment for rules:{rules} content:{content}'
            return json.loads(gl.nondet.exec_prompt(task).replace("```json","").replace("```",""))
        result=gl.eq_principle.strict_eq(perform_validation)
        self.has_resolved=True; self.policy_url=rules_url; self.submitted_content=content
        self.decision=str(result.get("decision","REVIEW"))
        self.overall_risk=u256(int(result.get("overall_risk",100)))
        self.confidence=u256(int(result.get("confidence",0)))
        self.legal_score=u256(int(result.get("legal_score",0)))
        self.financial_score=u256(int(result.get("financial_score",0)))
        self.policy_score=u256(int(result.get("policy_score",0)))
        self.safety_score=u256(int(result.get("safety_score",0)))
        self.reputation_score=u256(int(result.get("reputation_score",0)))
        self.triggered_rules=json.dumps(result.get("triggered_rules",[]))
        self.summary=str(result.get("summary",""))
        return {"decision":self.decision,"risk":self.overall_risk}
    @gl.public.view
    def get_result(self):
        return {"validated":self.has_resolved,"policy_url":self.policy_url,"decision":self.decision,
        "overall_risk":self.overall_risk,"confidence":self.confidence,
        "legal_score":self.legal_score,"financial_score":self.financial_score,
        "policy_score":self.policy_score,"safety_score":self.safety_score,
        "reputation_score":self.reputation_score,
        "triggered_rules":json.loads(self.triggered_rules),"summary":self.summary}
