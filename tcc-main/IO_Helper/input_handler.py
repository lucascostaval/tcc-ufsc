import pydot

def load_cfg(dot_filename): 
    with open(dot_filename, 'r', encoding='utf-8') as f:
        dot_content = f.read()
    if dot_content.strip().startswith("subgraph"):
        dot_data = "digraph CFG {\n" + dot_content
        original_graph = pydot.graph_from_dot_data(dot_data)
    else:
        original_graph = pydot.graph_from_dot_file(dot_filename)

    if not original_graph:
        return [], {}

    V = set()
    def find_all_vertex(g):
        for vertex in g.get_nodes():
            vertex_name = vertex.get_name().strip('"')
            V.add(vertex_name)
        for subgraph in g.get_subgraphs():
            find_all_vertex(subgraph)

    find_all_vertex(original_graph[0])
    V = list(V)
    V.sort()
    id_to_original_vertex = [None for _ in range(len(V))]
    vertex_name_to_id = {V[i]: i for i in range(len(V))}

    def map_all_vertex(g):
        for vertex in g.get_nodes():
            vertex_name = vertex.get_name().strip('"')
            vertex_id = vertex_name_to_id[vertex_name]
            id_to_original_vertex[vertex_id] = vertex
        for subgraph in g.get_subgraphs():
            map_all_vertex(subgraph)

    map_all_vertex(original_graph[0])
    adjacency_sets = [set() for _ in range(len(vertex_name_to_id))]
            
    def extract_from_graph(g):
        for edge in g.get_edges():
            u = edge.get_source().split(':')[0].strip('"')
            v = edge.get_destination().split(':')[0].strip('"')
            u_id, v_id = vertex_name_to_id[u], vertex_name_to_id[v]
            style = edge.get_attributes().get('style', '')

            if 'invis' not in style:
                adjacency_sets[u_id].add(v_id)
        for sub in g.get_subgraphs():
            extract_from_graph(sub)

    extract_from_graph(original_graph[0])
    adjacency_list = [sorted(list(neighbors)) for neighbors in adjacency_sets]

    return adjacency_list, id_to_original_vertex
