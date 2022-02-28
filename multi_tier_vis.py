import numpy as np
def map_tiers(supply_chain):
    tiers={}
    for node in supply_chain:
        tier=node["tier"]
        if tier not in tiers: tiers[tier]=[]
        tiers[tier].append(node)
    return tiers
def propagate_risk(supply_chain, disrupted_node):
    affected=[]; risk_map={}
    queue=[(disrupted_node,1.0)]
    while queue:
        node_name,risk=queue.pop(0)
        if node_name in risk_map: continue
        risk_map[node_name]=round(risk,3)
        dependents=[n for n in supply_chain if node_name in [s["name"] for s in n.get("suppliers",[])]]
        for dep in dependents:
            n_suppliers=len(dep.get("suppliers",[]))
            propagated_risk=risk*(1/max(n_suppliers,1))*0.8
            if propagated_risk>0.1:
                queue.append((dep["name"],propagated_risk))
                affected.append({"node":dep["name"],"tier":dep["tier"],"risk":round(propagated_risk,3)})
    return {"disrupted":disrupted_node,"affected":affected,"risk_map":risk_map}
if __name__=="__main__":
    sc=[{"name":"RawMat-A","tier":3,"suppliers":[]},
        {"name":"Component-B","tier":2,"suppliers":[{"name":"RawMat-A"}]},
        {"name":"Component-C","tier":2,"suppliers":[{"name":"RawMat-A"}]},
        {"name":"Assembly","tier":1,"suppliers":[{"name":"Component-B"},{"name":"Component-C"}]},
        {"name":"OEM","tier":0,"suppliers":[{"name":"Assembly"}]}]
    r=propagate_risk(sc,"RawMat-A")
    print(f"Disruption at: {r['disrupted']}")
    for a in r["affected"]: print(f"  → {a['node']} (Tier {a['tier']}): risk={a['risk']}")
