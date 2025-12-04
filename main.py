from pacientes_hijos import PacienteGeneral, PacienteUrgencias, PacienteUCI
from sistema_clinica import SistemaClinica

if __name__ == "__main__":
    print("\U0001F3E5 Bienvenido al Sistema de Facturación Clínica \U0001FA7A")

    sistema = SistemaClinica()

    try:
        # Agregar pacientes de prueba
        p1 = PacienteGeneral("Ana Perez", "123", 150000, 1, "Medicina General", 0.20)
        p2 = PacienteUrgencias("Luis Gómez", "456", 150000, 1, 3)
        p3 = PacienteUCI("Marta Díaz", "789", 150000, 3, True)

        sistema.agregar_paciente(p1)
        sistema.agregar_paciente(p2)
        sistema.agregar_paciente(p3)

        sistema.generar_reporte_costos()

        print("\n🚀 Fin del programa. Gracias por usar el sistema. 👋")

    except Exception as e:
        print(f"❌ Error inesperado en el sistema: {e}")
