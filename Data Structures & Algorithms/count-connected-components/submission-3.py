class Solution:
    def wrapper(self,edges,n):
        graph={p:[] for p in range(n)}
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        return graph
    def counte(self,graph,src,visited):
        stack=[src]
        while stack:
            curr=stack.pop()
            if curr in visited:continue
            visited.add(curr)
            for neighbour in graph[curr]:
                if neighbour not in visited:
                    stack.append(neighbour)
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph=self.wrapper(edges,n)
        keys=graph.keys()
        visited=set()
        count=0
        for node in keys:
            if node not in visited:
                self.counte(graph,node,visited)
                count+=1
        return count
        