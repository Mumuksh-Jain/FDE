from validations import valid_status,valid_priority
def create_work_order(work_orders, order_id, customer, equipment, description, priority, status):
    valid_priority(priority)
    valid_status(status)
    if order_id in work_orders:
        raise ValueError(f"Work order {order_id} already exists")
    work_orders[order_id] = {
    "customer": customer,
    "equipment": equipment,
    "description": description,
    "priority": priority,
    "status": status,
     }
    return work_orders[order_id]
def get_work_order(work_orders,order_id):
    return work_orders.get(order_id)
def list_work_orders(work_orders):
    return list(work_orders.items())    
def update_priority(work_orders,order_id,new_priority):
    valid_priority(new_priority)
    order=work_orders.get(order_id)
    if order is None:
        raise ValueError(f"Unknown ID:{order_id}")
    order["priority"]=new_priority
    return order
def update_status(work_orders,order_id,new_status):
    valid_status(new_status)
    order =work_orders.get(order_id)
    if order is None:
        raise ValueError(f"Unknown ID:{order_id}")
    order["status"]=new_status
    return order
def delete_work_order(work_orders, order_id):
    removed = work_orders.pop(order_id, None)
    if removed is None:
        raise ValueError(f"Work order {order_id} not found")
    return removed
def filter_work_orders(work_orders,status=None,priority=None):
    return [
        (oid, rec) for oid, rec in work_orders.items()
        if (status is None or rec["status"] == status)
        and (priority is None or rec["priority"] == priority)
    ]
