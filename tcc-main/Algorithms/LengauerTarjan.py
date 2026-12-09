class LengauerTarjan:
    def __init__(self, adjacency_list):
        self.adjacency_list = adjacency_list
        self.V_size = len(self.adjacency_list)
        self.parent_in_T = [0]*(self.V_size+1)
        self.sdom = [0]*(self.V_size+1)
        self.idom = [0]*(self.V_size+1)
        self.ancestor = [0]*(self.V_size+1)
        self.best = [0]*(self.V_size+1)
        self.bucket = [set() for _ in range(self.V_size+1)]
        self.predecessor = [[] for _ in range(self.V_size+1)]
        self.dfs_count = 0
        self.vertex_name_to_dfs_number = {} 
        self.dfs_number_to_vertex_name = {}

    def dfs(self, v_name):
        self.dfs_count += 1
        identifier_number = self.dfs_count

        self.vertex_name_to_dfs_number[v_name] = identifier_number
        self.dfs_number_to_vertex_name[identifier_number] = v_name

        self.sdom[identifier_number] = identifier_number
        self.best[identifier_number] = identifier_number
        
        for sucessor in self.adjacency_list[v_name]:
            if sucessor not in self.vertex_name_to_dfs_number:
                self.dfs(sucessor)
                self.parent_in_T[self.vertex_name_to_dfs_number[sucessor]] = identifier_number
            
            sucessor_identifier_number = self.vertex_name_to_dfs_number[sucessor]
            self.predecessor[sucessor_identifier_number].append(identifier_number)

    def find(self, v):
        if self.ancestor[v] == 0 or self.ancestor[self.ancestor[v]]:
            return v
        
        root = self.find(self.ancestor[v])
        if self.sdom[self.best[self.ancestor[v]]] < self.sdom[self.best[v]]:
            self.best[v] = self.best[self.ancestor[v]]
        
        self.ancestor[v] = root
        return root

    def eval(self, v):
        if self.ancestor[v] == 0:
            return self.best[v]
        self.find(v)
        return self.best[v]

    def compute(self, start_node):
        self.dfs(start_node)
        
        for i in range(self.dfs_count, 1, -1):
            # Cálculo do semidominador do vértice de número identificador DFS i
            for v_id in self.predecessor[i]:
                u = self.eval(v_id)
                if self.sdom[u] < self.sdom[i]:
                    self.sdom[i] = self.sdom[u]
            
            self.bucket[self.sdom[i]].add(i)
            self.idom[i] = self.sdom[i]
            self.ancestor[i] = self.parent_in_T[i]
            
            # Cálculo parcial dos dominadores imediatos
            parent_id = self.parent_in_T[i]
            for v_idx in list(self.bucket[parent_id]):
                u = self.eval(v_idx)
                self.idom[v_idx] = u if self.sdom[u] < self.sdom[v_idx] else parent_id
            self.bucket[parent_id].clear()

        # Cálculo final dos dominadores imediatos
        for i in range(2, self.dfs_count + 1):
            if self.idom[i] != self.sdom[i]:
                self.idom[i] = self.idom[self.idom[i]]
        
        result = {}
        result[1] = None
        for i in range(2, self.dfs_count + 1):
            node_name = self.dfs_number_to_vertex_name[i]
            dom_name = self.dfs_number_to_vertex_name[self.idom[i]]
            result[node_name] = dom_name
        return result