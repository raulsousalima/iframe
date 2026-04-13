import json

with open('figma_node.json', 'r') as f:
    data = json.load(f)

node_id = "5059:193399"
target_node = None

def find_node(node):
    if node.get('id') == node_id:
        return node
    for child in node.get('children', []):
        result = find_node(child)
        if result:
            return result
    return None

# The response from Figma API nodes endpoint is usually { "nodes": { "id": { "document": ... } } }
root_nodes = data.get('nodes', {})
for nid, node_data in root_nodes.items():
    doc = node_data.get('document')
    if doc:
        target_node = find_node(doc)
        if target_node:
            break

if target_node:
    with open('target_node_extracted.json', 'w') as f:
        json.dump(target_node, f, indent=2)
    print(f"Extracted node {node_id} to target_node_extracted.json")
else:
    print(f"Node {node_id} not found")
