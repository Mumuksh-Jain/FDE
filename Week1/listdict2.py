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

users = {
    "Rahul": "admin",
    "Aman": "technician",
    "Priya": "admin",
    "Neha": "technician",
    "Karan": "manager"
}
def reverse_dict(users):
    result={}
    for user,role in users.items():
        result.setdefault(role, []).append(user)
    return result

sales = {
    "Rahul": [
        {"product": "keyboard", "amount": 1500},
        {"product": "mouse", "amount": 700}
    ],
    "Aman": [
        {"product": "monitor", "amount": 12000},
        {"product": "mouse", "amount": 700}
    ],
    "Priya": [
        {"product": "keyboard", "amount": 1500}
    ]
}
def total_sales(sales):
    totals = {}
    for customer, items in sales.items():
        total = 0
        for sale in items:
            total += sale["amount"]
        totals[customer] = total
    return totals

print(reverse_dict(users))
print(total_sales(sales))
