incident = {
    "unauthorized reading of a student record": "confidential",
    "chnaging a mark without permission":"interity",
    "A portal outage during registration":"availaiablity"
    }
for incident,goal in incident.items():
    print(f"{incident} ->{goal}")
