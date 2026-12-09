import os
import time
import statistics
import sys
import threading

from IO_Helper.input_handler import load_cfg
from IO_Helper.output_handler import save_result
from Algorithms.LengauerTarjan import LengauerTarjan
from Algorithms.AllenCocke import AllenCocke
from Algorithms.CooperHarveyKennedy import CooperHarveyKennedy

def execute_algorithm_with_timeout(algorithm, adjacency_list, starting_node, timeout_limit):
    result = {"dominator_tree": None}
    def target():
        solver = algorithm(adjacency_list)
        result["dominator_tree"] = solver.compute(starting_node)

    thread = threading.Thread(target=target)
    thread.start()
    thread.join(timeout=timeout_limit)

    if thread.is_alive(): return None, "TIMEOUT"
    return result["dominator_tree"], "SUCCESS"

def run():
    sys.setrecursionlimit(2**31-1)
    input_directory = "Input_CFG"
    output_directory = "Output_Tree"

    name_to_algorithm = {
        "Lengauer-Tarjan": LengauerTarjan,
        "Allen-Cocke": AllenCocke,
        "Cooper-Harvey-Kennedy": CooperHarveyKennedy
    }

    number_of_executions = 5
    starting_node = 0
    timeout_limit = 60
    dot_files = [file for file in os.listdir(input_directory) if file.endswith(".dot")]
    
    if not dot_files:
        print(f"ERRO: Nenhum DOT encontrado para processar!")
        return

    print(f"Foram encontrados {len(dot_files)} CFGs! \nIniciando testes com {number_of_executions} execuções por algoritmo.\n")

    data = []
    for dot_file in dot_files:
        dot_path = os.path.join(input_directory, dot_file)
        base_name = os.path.splitext(dot_file)[0]
        
        print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
        print(f"Processando o CFG {dot_file}")
        print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
        
        adjacency_list, id_to_original_vertex = load_cfg(dot_path)
        if not adjacency_list:
            print(f"ERRO: {dot_file} não pode ser carregado!")
            continue

        number_of_vertex = len(adjacency_list)
        number_of_edges = sum(len(neighbor) for neighbor in adjacency_list)
        graph_density = number_of_edges/number_of_vertex
        sum_of_elements = number_of_vertex+number_of_edges

        print("=====================================================================")
        print(f"Número de vértices: {number_of_vertex}")
        print(f"Número de arestas: {number_of_edges}")
        print(f"Densidade do Grafo: {graph_density:7.5f}")
        print(f"|V|+|E|: {sum_of_elements}")
        print("=====================================================================")

        for algorithm_name, algorithm in name_to_algorithm.items():
            execution_delays = []
            dominator_tree = None
            timeout_fail = False
            for _ in range(number_of_executions):
                if number_of_vertex < 200:
                    solver = algorithm(adjacency_list)
                    t_start = time.perf_counter()
                    dominator_tree, status = solver.compute(starting_node), "SUCCESS"
                    t_end = time.perf_counter()
                else:
                    t_start = time.perf_counter()
                    dominator_tree, status = execute_algorithm_with_timeout(algorithm, 
                                                                            adjacency_list, 
                                                                            starting_node, 
                                                                            timeout_limit)
                    t_end = time.perf_counter()

                if status == "TIMEOUT":
                    timeout_fail = True
                    break

                execution_delays.append((t_end - t_start) * 1000.0)


            if timeout_fail:
                data.append({
                    "file": dot_file,
                    "algorithm": algorithm_name,
                    "status": "TIMEOUT"
                })
                continue
            mean = statistics.mean(execution_delays)
            median = statistics.median(execution_delays)
            variance = statistics.variance(execution_delays) if len(execution_delays) > 1 else 0.0

            print(f" {algorithm_name:<25} | Média: {mean:10.5f} ms | Mediana: {median:10.5f} ms | Variância: {variance:.6f}")

            algorithm_output_name = algorithm_name.lower()
            out_dot_filename = os.path.join(output_directory, f"{base_name}_{algorithm_output_name}_dom_tree.dot")
            save_result(dominator_tree, id_to_original_vertex, out_dot_filename)

            data.append({
                "file": dot_file,
                "algorithm": algorithm_name,
                "mean": mean,
                "median": median,
                "variance": variance,
                "runs": execution_delays,
                "status": "SUCCESS"
            })

        print("\n")

    print(data)

if __name__ == "__main__":
    run()