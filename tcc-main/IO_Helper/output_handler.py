import pydot

def save_result(dominator_tree, id_to_original_vertex, output_filename):

    result_DOT = pydot.Dot(graph_type='digraph', label="Árvore de Dominadores", rankdir="TB")
    for vertex_id in dominator_tree.keys():
        original_vertex = id_to_original_vertex[vertex_id]
        
        node_name = original_vertex.get_name()
        node_label = original_vertex.get_attributes().get('label', f'\"Bloco {vertex_id}\"')
        node_shape = original_vertex.get_attributes().get('shape', 'record')
        node_style = original_vertex.get_attributes().get('style', 'filled')
        node_fillcolor = original_vertex.get_attributes().get('fillcolor', 'lightgrey')
        
        pydot_node = pydot.Node(
            node_name, 
            shape=node_shape, 
            style=node_style, 
            fillcolor=node_fillcolor, 
            label=node_label
        )
        result_DOT.add_node(pydot_node)

    for vertex_id, parent_id in dominator_tree.items():
        if parent_id is not None:
            child_vertex = id_to_original_vertex[vertex_id]
            parent_vertex = id_to_original_vertex[parent_id]
            
            edge = pydot.Edge(
                parent_vertex.get_name(), 
                child_vertex.get_name(), 
                color="black", 
                penwidth="2.0",
                style="solid"
            )
            result_DOT.add_edge(edge)

    result_DOT.write(output_filename, encoding='utf-8')