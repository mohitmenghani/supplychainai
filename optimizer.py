def choose(scenarios):
 best=max(scenarios,key=lambda s:0.4*s["service"]-0.3*s["cost"]/10000-0.3*s.get("risk",0)); return best
