wo=[1,23,4,5]
wo[0]=56
print(wo)
wo={
    
    "Age":18
}
print(wo.get("name","Nitin"))
def get_work_orders(work_orders,order_id):
    return work_orders.get(order_id)
def count_by_status(work_orders):
    counts={}
    for it in work_orders:
        status=it["status"]
        counts[status]=counts.get(status,0)+1

    return counts     
def update_work_order(work_order, field, value):
    if field not in ("priority", "status"):
        raise ValueError("Not found")
    work_order.update({field:value})
    return work_order

work_orders_list = [
    {"id": "WO101", "status": "open"},
    {"id": "WO102", "status": "completed"},
    {"id": "WO103", "status": "open"},
    {"id": "WO104", "status": "in_progress"},
    {"id": "WO105", "status": "open"},
]
work_order = {
    "id": "WO101",
    "customer": "ABC",
    "priority": "low",
    "status": "open"
}
work_orders = {
    "WO101": {"customer": "ABC", "status": "open"},
    "WO102": {"customer": "XYZ", "status": "completed+"},
    "WO103": {"customer": "PQR", "status": "in_progress"}
}
print(get_work_orders(work_orders,"WO101"))
print(count_by_status(work_orders_list))
print(update_work_order(work_order, "priority", "high"))
# expect {'id': 'WO101', 'customer': 'ABC', 'priority': 'high', 'status': 'open'}
products = {
    "keyboard": 1500,
    "mouse": 700,
    "monitor": 12000,
    "headphones": 2500
}
def max_value(products):
    if not products:
        return None
    return max(products.items(),key=lambda pair:pair[1])

name,price=max_value(products)
print(f"{name}: {price}")
sentence = "python is great and python is powerful"
def freq(sentence):
    counts={}
    for word in sentence.split():
        word=word.strip().lower()
        if word:
            counts[word]=counts.get(word,0)+1
    return counts        
print(freq(sentence))