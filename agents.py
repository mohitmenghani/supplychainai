class RiskAgent:
    def assess(self,forecast,inventory,lead_time,disruption=False,delay=0):
        coverage=inventory/max(forecast,1); score=0
        if coverage<lead_time: score+=50
        if disruption: score+=30
        score+=min(delay*5,20)
        return {"coverage_days":round(coverage,2),"risk_score":score,"risk_level":"HIGH" if score>=70 else "MEDIUM" if score>=30 else "LOW"}
