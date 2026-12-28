risks = [
    ("phishing",4,5),
    ("power laptop",2,4),
    ("lost laptop",3,4)
]
for name, likelihood,impact in risks:
    score = likelihood * impact
    level = "high" if score >= 15 else "medium" if score >=8 else "low"
    print(f"{name}: score={score}, level={level}")
     
    
