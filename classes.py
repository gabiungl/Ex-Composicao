class Processador:
    def __init__(self, modelo, velocidade_ghz):
        self.__modelo = modelo
        self.__velocidade_ghz = velocidade_ghz

    def get_modelo(self):
        return self.__modelo
    
    def get_velocidade_ghz(self):
        return self.__velocidade_ghz

    def __str__(self):
        return f"Processador: {self.__modelo}, {self.__velocidade_ghz}GHz"


class MemoriaRAM:
    def __init__(self, capacidade_gb, tipo):
        self.__capacidade_gb = capacidade_gb
        self.__tipo = tipo

    def get_capacidade_gb(self):
        return self.__capacidade_gb
    
    def get_tipo(self):
        return self.__tipo

    def __str__(self):
        return f"Memória RAM: {self.__capacidade_gb}GB, Tipo: {self.__tipo}"


class Armazenamento:
    def __init__(self, tipo, capacidade_gb):
        self.__tipo = tipo
        self.__capacidade_gb = capacidade_gb

    def get_tipo(self):
        return self.__tipo
    
    def get_capacidade_gb(self):
        return self.__capacidade_gb

    def __str__(self):
        return f"Armazenamento: {self.__capacidade_gb}GB {self.__tipo}"


class Computador:
    def __init__(self, marca, modelo, proc_modelo, proc_velocidade, ram_capacidade, ram_tipo, arm_tipo, arm_capacidade):
        self.__marca = marca
        self.__modelo = modelo
        self.__processador = Processador(proc_modelo, proc_velocidade)
        self.__memoria_ram = MemoriaRAM(ram_capacidade, ram_tipo)
        self.__armazenamento = Armazenamento(arm_tipo, arm_capacidade)

    def get_marca(self):
        return self.__marca
    
    def get_modelo(self):
        return self.__modelo
    
    def get_processador(self):
        return self.__processador
    
    def get_memoria_ram(self):
        return self.__memoria_ram
    
    def get_armazenamento(self):
        return self.__armazenamento

    def ligar(self):
        print(f"Ligando o computador {self.get_marca()} {self.get_modelo()}")
        print(self.get_processador())
        print(self.get_memoria_ram())
        print(self.get_armazenamento())
        return self 

    def __str__(self):
        return (f"Computador: {self.__marca} {self.__modelo}\n"
                f"{self.__processador}\n"
                f"{self.__memoria_ram}\n"
                f"{self.__armazenamento}")
