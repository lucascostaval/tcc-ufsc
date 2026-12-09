class AllenCocke:
    def __init__(self, adjacency_list):
        self.adjacency_list = adjacency_list
        self.V_size = len(adjacency_list)

    def compute(self, v_name):
        V = list(range(self.V_size))

        predecessors = [[] for _ in range(self.V_size)]
        for u in range(self.V_size):
            for v in self.adjacency_list[u]:
                predecessors[v].append(u)

        # Calcula a ordem reverso pós-fixada (RPO) via DFS para acelerar a convergência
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


        # Exceto o primeiro bloco, todos os blocos começam assumindo que todos os outros podem ser dominadores.
        # Como v_name é 0 (raiz do CFG), o único dominador dele é ele mesmo.
        dom = {}
        dom[v_name] = {v_name}
        for v in V:
            if v != v_name:
                dom[v] = set(V)

        # Iteração de Ponto Fixo
        changed = True
        while changed:
            changed = False
            for v in rpo:
                if v == v_name:
                    continue
                preds = predecessors[v]
                if not preds:
                    continue
                
                # Intersecção dos dominadores de todos os predecessores
                dominator_intersection = set(V)
                for p in preds:
                    dominator_intersection = dominator_intersection.intersection(dom[p])
                
                new_dom = {v} | dominator_intersection
                if new_dom != dom[v]:
                    dom[v] = new_dom
                    changed = True

        # Cálculo final dos dominadores imediatos
        idom = {}
        for v in V:
            if v == v_name:
                idom[v] = None
                continue
            
            strict_doms = dom[v] - {v}
            candidate = None
            for u in strict_doms:
                is_idom = True
                for w in strict_doms:
                    if w == u:
                        continue
                    # u é idom se não dominar estritamente nenhum outro dominador estrito w de v
                    if u in (dom[w] - {w}):
                        is_idom = False
                        break
                if is_idom:
                    candidate = u
                    break
            idom[v] = candidate
        del idom[0]
        idom = {vertex: idom[vertex] for vertex in sorted(idom.keys())}
        return idom