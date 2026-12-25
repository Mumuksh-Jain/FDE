def group_by_orders(work_orders):
    groups={}
    for wo in work_orders:
        groups.setdefault(wo["priority"],[]).append(wo["id"])
    return groups    


work_orders = [
    {"id": "WO101", "priority": "high"},
    {"id": "WO102", "priority": "low"},
    {"id": "WO103", "priority": "high"},
    {"id": "WO104", "priority": "medium"},
    {"id": "WO105", "priority": "low"}
]
print(group_by_orders(work_orders))

team_a = {"Rahul": 5, "Aman": 8, "Priya": 6}
team_b = {"Rahul": 3, "Aman": 4, "Neha": 7}
def merge_teams(team_a,team_b):
    result=team_a.copy()
    for name,count in team_b.items():
        result[name] = result.get(name, 0) + count
    return result    

print(merge_teams(team_a,team_b))