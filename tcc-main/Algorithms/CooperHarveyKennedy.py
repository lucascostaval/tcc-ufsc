class CooperHarveyKennedy:
    def __init__(self, adjacency_list):
        self.adjacency_list = adjacency_list
        self.V_size = len(adjacency_list)

    def compute(self, v_name):
        V = list(range(self.V_size))

        predecessors = [[] for _ in range(self.V_size)]
        for u in range(self.V_size):
            for v in self.adjacency_list[u]:
                predecessors[v].append(u)

        # Calcula a ordem reverso pós-fixada (RPO) via DFS
        visited = set()
        post_order = []
        def dfs(u):
            visited.add(u)
            for v in self.adjacency_list[u]:
                if v not in visited:
                    dfs(v)
            post_order.append(u)

        dfs(v_name)
        rpo = list(reversed(post_order))

        # Parece redundante, mas caso o CFG tenha blocos inalcançáveis, isto evita um erro na execução do programa.
        for v in V:
            if v not in rpo:
                rpo.append(v)

        vertex_to_rpo_number = {vertex: i for i, vertex in enumerate(rpo)}
        idom = {v: None for v in V}
        idom[v_name] = v_name  # Apenas temporário, dado que idom[v] deve dominar estritamente v, para qualquer v

        # Função de intersecção rápida
        def intersect(b1, b2):
            finger1 = b1
            finger2 = b2
            while finger1 != finger2:
                while vertex_to_rpo_number[finger1] > vertex_to_rpo_number[finger2]:
                    finger1 = idom[finger1]
                while vertex_to_rpo_number[finger2] > vertex_to_rpo_number[finger1]:
                    finger2 = idom[finger2]
            return finger1

        # Iteração de Ponto Fixo
        changed = True
        while changed:
            changed = False
            # Percorre todos os nós em ordem RPO, exceto a raiz
            for v in rpo:
                if v == v_name:
                    continue
                
                preds = predecessors[v]
                # Filtra apenas predecessores que já possuem um idom válido computado
                processed_preds = [p for p in preds if idom[p] is not None]
                if not processed_preds:
                    continue

                # Pega o primeiro predecessor processado como base
                new_idom = processed_preds[0]
                
                # Faz a interseção com os outros predecessores
                for p in processed_preds[1:]:
                    if p != new_idom:
                        new_idom = intersect(p, new_idom)

                if idom[v] != new_idom:
                    idom[v] = new_idom
                    changed = True

        del idom[0]    
        idom = {vertex: idom[vertex] for vertex in sorted(idom.keys())}
        return idom