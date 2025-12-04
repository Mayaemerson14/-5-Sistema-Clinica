from paciente import Paciente

class SistemaClinica:
    def __init__(self):
        self.lista_pacientes = []

    def agregar_paciente(self, paciente):
        try:
            self.lista_pacientes.append(paciente)
            print(f"✅ Paciente {paciente.get_nombre()} agregado correctamente.")
        except Exception as e:
            print(f"⚠️ Error al agregar paciente: {e}")

    def generar_reporte_costos(self):
        print("\n📋 === REPORTE DE FACTURACIÓN CLÍNICA ===")
        total_facturacion = 0
        conteo_tipos = {}

        for p in self.lista_pacientes:
            try:
                print(p.mostrar_informacion())
                total_facturacion += p.calcular_costo_final()
                tipo = p.tipo_paciente()
                conteo_tipos[tipo] = conteo_tipos.get(tipo, 0) + 1
            except Exception as e:
                print(f"⚠️ Error al procesar paciente: {e}")

        total_ingresos_admin = total_facturacion * Paciente.TASA_ADM_CLINICA

        print("---------------------------------------")
        print(f"💵 TOTAL FACTURACIÓN CLÍNICA: ${total_facturacion:,.0f}")
        print(f"\U0001F3E8 TOTAL INGRESOS por Tasa Administrativa (5%): ${total_ingresos_admin:,.0f}")
        print("\U0001F3E5 PACIENTES POR TIPO:")
        for tipo, cantidad in conteo_tipos.items():
            print(f"   • {tipo}: {cantidad}")
        print("✅ Reporte generado exitosamente.")
