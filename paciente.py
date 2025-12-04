from abc import ABC, abstractmethod

class Paciente(ABC):
    TASA_ADM_CLINICA = 0.05  # 5%

    def __init__(self, nombre, identificacion, costo_base_servicio, dias_hospitalizacion):
        self.__nombre = nombre
        self.__identificacion = identificacion
        self.__costo_base_servicio = costo_base_servicio
        self.__dias_hospitalizacion = dias_hospitalizacion

    # Getters
    def get_nombre(self):
        return self.__nombre

    def get_identificacion(self):
        return self.__identificacion

    def get_costo_base_servicio(self):
        return self.__costo_base_servicio

    @abstractmethod
    def calcular_costo_tratamiento(self):
        pass

    def calcular_costo_final(self):
        try:
            costo_tratamiento = self.calcular_costo_tratamiento()
            return costo_tratamiento * (1 + Paciente.TASA_ADM_CLINICA)
        except Exception as e:
            print(f"⚠️ Error al calcular costo final de {self.get_nombre()}: {e}")
            return 0

    @abstractmethod
    def mostrar_informacion(self):
        pass
