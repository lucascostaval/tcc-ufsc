import os
import shutil
import subprocess

def prepare_cfg(input_directory="C_code_samples", output_directory="Input_CFG"):
    # Garante que o diretório de saída exista
    os.makedirs(output_directory, exist_ok=True)

    if not os.path.exists(input_directory):
        print(f"[ERRO] O diretório de entrada '{input_directory}' não foi encontrado.")
        return

    c_files = [f for f in os.listdir(input_directory) if f.endswith(".c")]
    if not c_files:
        print(f"ERRO: Sem arquivos no diretório de códigos C")
        return

    print(f"Foram encontrados {len(c_files)} programas escritos em C! Iniciando obtenção de CFGs")

    for c_file in c_files:
        c_path = os.path.join(input_directory, c_file)
        print(f"-> Compilando: {c_file}")

        try:
            # Compila com -fdump-tree-cfg-graph para gerar diretamente o .dot e o .cfg
            subprocess.run(
                ["gcc", "-c", "-fdump-tree-cfg-graph", c_path],
                capture_output=True,
                text=True,
                check=True
            )
        except subprocess.CalledProcessError as e:
            print(f"[ERRO] Falha ao compilar {c_file}:")
            print(e.stderr)
            continue
        except FileNotFoundError:
            print("[ERRO] O compilador 'gcc' não foi encontrado no PATH do sistema.")
            return

    # Varre a raiz do projeto para capturar os arquivos .dot gerados pelo GCC
    print("[*] Movendo os arquivos DOT gerados para o diretório:", output_directory)
    for file in os.listdir("."):
        if ".cfg" in file and file.endswith(".dot"):
            src_dot_path = file
            dest_dot_path = os.path.join(output_directory, file)
            
            if os.path.exists(dest_dot_path):
                os.remove(dest_dot_path)
            shutil.move(src_dot_path, dest_dot_path)

    # Limpeza completa de arquivos temporários (.cfg de texto e .o de objeto) gerados na raiz
    for file in os.listdir("."):
        if file.endswith(".o") or (".cfg" in file and not file.endswith(".dot")):
            try:
                os.remove(file)
            except OSError:
                pass

    print("[*] Processo de preparação dos CFGs concluído com sucesso!")

if __name__ == "__main__":
    prepare_cfg()