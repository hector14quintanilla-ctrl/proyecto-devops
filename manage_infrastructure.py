import os
def crear_instancias():
    print("--- Aprovisionando instancias EC2 (Simulación con Docker) ---")
    for i in range(1, 4):
        os.system(f"docker run -d --name ec2_instancia_{i} nginx:alpine")
        print(f"Instancia ec2_instancia_{i} activa.")

def reporte():
    print("\n--- Reporte automático de uso de recursos ---")
    os.system("docker ps --format 'ID: {{.ID}} | Nombre: {{.Names}} | Status: {{.Status}}'")

if __name__ == "__main__":
    crear_instancias()
    reporte()
