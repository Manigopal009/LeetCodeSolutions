from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # 1. Assign each ungrouped item (-1) its own unique group ID
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
        
        # 2. Build item-level and group-level dependency graphs
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id
        
        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                
                # Add a group dependency only if the two items are in different groups
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1
        
        # Helper function for Kahn's Algorithm (Topological Sort)
        def topological_sort(graph, indegree, total_nodes):
            queue = deque([node for node in range(total_nodes) if indegree[node] == 0])
            order = []
            
            while queue:
                node = queue.popleft()
                order.append(node)
                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
                        
            return order if len(order) == total_nodes else []
        
        # 3. Topologically sort both groups and items
        group_order = topological_sort(group_graph, group_indegree, group_id)
        item_order = topological_sort(item_graph, item_indegree, n)
        
        if not group_order or not item_order:
            return []
        
        # 4. Group the sorted items together, then arrange by sorted group order
        ordered_items_by_group = defaultdict(list)
        for item in item_order:
            ordered_items_by_group[group[item]].append(item)
            
        result = []
        for grp in group_order:
            result.extend(ordered_items_by_group[grp])
            
        return result