from collections import deque
def bfs(graph, start_node):
    visited = set()
    queue = deque([start_node])
    visited_order = []
    visited.add(start_node)
    while queue:
        current_node = queue.popleft()
        visited_order.append(current_node)
        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return visited_order
graph={
    'A':['B','C'],
    'B':['A','D','E'],
    'C':['A','F'],
    'D':['B'],
    'E':['B','F'],
    'F':['C','E']
}
traversal_order=bfs(graph,'A')
print(f"BFS Traversal Order: {traversal_order}")
