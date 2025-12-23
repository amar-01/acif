import time

nodes = {}

def update_node(node_id):
    nodes[node_id] = {
        "last_seen": time.time(),
        "status": "ACTIVE"
    }

def get_nodes():
    return nodes
