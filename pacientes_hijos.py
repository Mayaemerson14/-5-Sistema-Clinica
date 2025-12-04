from paciente import Paciente

class PacienteGeneral(Paciente):
    def __init__(self, nombre, identificacion, costo_base_servicio, dias_hospitalizacion, tipo_consulta, descuento_eps):
        super().__init__(nombre, identificacion, costo_base_servicio, dias_hospitalizacion)
        self.__tipo_consulta = tipo_consulta
        self.__descuento_eps = descuento_eps

    def calcular_costo_tratamiento(self):
        try:
            return self.get_costo_base_servicio() * (1 - self.__descuento_eps)
        except Exception as e:
            print(f"⚠️ Error en el cálculo del tratamiento (General): {e}")
            return 0

    def mostrar_informacion(self):
        return f"🩺 {self.tipo_paciente()} | {self.get_nombre()} ({self.__tipo_consulta}) -> 💰 Costo Final: ${self.calcular_costo_final():,.0f}"

    def tipo_paciente(self):
        return "Paciente General"


class PacienteUrgencias(Paciente):
    RECARGO_URGENCIAS = 50000

    def __init__(self, nombre, identificacion, costo_base_servicio, dias_hospitalizacion, prioridad):
        super().__init__(nombre, identificacion, costo_base_servicio, dias_hospitalizacion)
        self.__prioridad = prioridad

    def calcular_costo_tratamiento(self):
        try:
            return self.get_costo_base_servicio() + PacienteUrgencias.RECARGO_URGENCIAS
        except Exception as e:
            print(f"⚠️ Error en el cálculo del tratamiento (Urgencias): {e}")
            return 0

    def mostrar_informacion(self):
        return f"\U0001F691 {self.tipo_paciente()} | {self.get_nombre()} (Prioridad {self.__prioridad}) -> 💰 Costo Final: ${self.calcular_costo_final():,.0f}"

    def tipo_paciente(self):
        return "Paciente de Urgencias"


class PacienteUCI(Paciente):
    COSTO_DIA_UCI = 800000

    def __init__(self, nombre, identificacion, costo_base_servicio, dias_hospitalizacion, soporte_vital):
        super().__init__(nombre, identificacion, costo_base_servicio, dias_hospitalizacion)
        self.__soporte_vital = soporte_vital

    def calcular_costo_tratamiento(self):
        try:
            return self.get_costo_base_servicio() + (self._dias_hospitalizacion * PacienteUCI.COSTO_DIA_UCI)
        except Exception as e:
            print(f"⚠️ Error en el cálculo del tratamiento (UCI): {e}")
            return 0

    def mostrar_informacion(self):
        soporte = "🫀 Con Soporte Vital" if self.__soporte_vital else "Sin Soporte"
        return f"\U0001F3E8 {self.tipo_paciente()} | {self.get_nombre()} ({self._dias_hospitalizacion} días, {soporte}) -> 💰 Costo Final: ${self.calcular_costo_final():,.0f}"

    def tipo_paciente(self):
        return "Paciente de UCI"
