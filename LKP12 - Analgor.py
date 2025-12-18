import heapq

# Format: (weight, node1, node2)
edges = [
    (4, 'A', 'C'), (2, 'A', 'B'), (7, 'A', 'G'),
    (5, 'C', 'D'), (4, 'C', 'B'),
    (6, 'B', 'E'), (4, 'B', 'F'),
    (2, 'D', 'E'),
    (3, 'E', 'I'), (3, 'E', 'F'), (6, 'E', 'H'),
    (8, 'F', 'G'), (5, 'F', 'H'),
    (9, 'G', 'H'),
    (1, 'H', 'I')
]

vertices = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']

# --- ALGORITMA KRUSKAL ---
def kruskal(edges, vertices):
    parent = {v: v for v in vertices}
    
    def find(item):
        if parent[item] == item:
            return item
        else:
            parent[item] = find(parent[item])
            return parent[item]
            
    def union(set1, set2):
        root1 = find(set1)
        root2 = find(set2)
        parent[root1] = root2
        
    sorted_edges = sorted(edges) # Sort by weight
    mst = []
    total_cost = 0
    
    for weight, u, v in sorted_edges:
        if find(u) != find(v):
            union(u, v)
            mst.append((u, v, weight))
            total_cost += weight
            
    return mst, total_cost

# --- ALGORITMA PRIM ---
def prim(edges, start_node, all_nodes):
    # Convert edge list to adjacency list
    adj = {node: [] for node in all_nodes}
    for w, u, v in edges:
        adj[u].append((w, v))
        adj[v].append((w, u))
        
    mst = []
    total_cost = 0
    visited = set([start_node])
    min_heap = [(w, start_node, neighbor) for w, neighbor in adj[start_node]]
    heapq.heapify(min_heap)
    
    while min_heap:
        weight, u, v = heapq.heappop(min_heap)
        if v not in visited:
            visited.add(v)
            mst.append((u, v, weight))
            total_cost += weight
            for next_w, next_node in adj[v]:
                if next_node not in visited:
                    heapq.heappush(min_heap, (next_w, v, next_node))
                    
    return mst, total_cost

print("--- HASIL ALGORITMA KRUSKAL ---")
mst_kruskal, cost_kruskal = kruskal(edges, vertices)
for u, v, w in mst_kruskal:
    print(f"Edge: {u}-{v}, Cost: {w}")
print(f"Total Cost Kruskal: {cost_kruskal}\n")

print("--- HASIL ALGORITMA PRIM ---")
mst_prim, cost_prim = prim(edges, 'A', vertices)
for u, v, w in mst_prim:
    print(f"Edge: {u}-{v}, Cost: {w}")
print(f"Total Cost Prim: {cost_prim}")