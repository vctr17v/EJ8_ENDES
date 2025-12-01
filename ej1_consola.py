"""
Ejercicio 1: Aplicación de consola - Simulador de Batalla Naval
Utiliza las clases del ejercicio anterior (copiadas aquí para independencia)
"""

# ============ CLASES COPIADAS DEL EJERCICIO ANTERIOR ============

class SistemaArmas:
    def __init__(self, numCanones=2, numMisiles=8, numTorpedos=0):
        self.numCanones = numCanones
        self.numMisiles = numMisiles
        self.numTorpedos = numTorpedos

    def seleccionarObjetivo(self, idObjetivo: int):
        print(f"  [SistemaArmas] Objetivo seleccionado: {idObjetivo}")
        return idObjetivo

    def dispararArma(self, tipo: str):
        if tipo.lower() == 'misil' and self.numMisiles > 0:
            self.numMisiles -= 1
            print(f"  [SistemaArmas] ¡Disparado misil! Misiles restantes: {self.numMisiles}")
            return True
        if tipo.lower() == 'torpedo' and self.numTorpedos > 0:
            self.numTorpedos -= 1
            print(f"  [SistemaArmas] ¡Disparado torpedo! Torpedos restantes: {self.numTorpedos}")
            return True
        if tipo.lower() == 'canon' and self.numCanones > 0:
            print(f"  [SistemaArmas] ¡Disparado cañón!")
            return True
        print(f"  [SistemaArmas] No hay arma del tipo '{tipo}' o munición insuficiente.")
        return False


class SistemaSensores:
    def __init__(self, tieneRadar=True, tieneSonar=False, rangoDeteccionKm=20.0):
        self.tieneRadar = tieneRadar
        self.tieneSonar = tieneSonar
        self.rangoDeteccionKm = rangoDeteccionKm

    def escanearSuperficie(self):
        if self.tieneRadar:
            print(f"  [SistemaSensores] Escaneando superficie hasta {self.rangoDeteccionKm} km...")
            return True
        print("  [SistemaSensores] No dispone de radar para escanear superficie")
        return False

    def escanearSubmarino(self):
        if self.tieneSonar:
            print(f"  [SistemaSensores] Escaneando subsuperficie (sonar) hasta {self.rangoDeteccionKm} km...")
            return True
        print("  [SistemaSensores] No dispone de sonar para detección submarina")
        return False


class PlataformaNaval:
    def __init__(self, nombre: str, pais: str, eslora: float, desplazamiento: float, velocidadMaxima: float,
                 sistema_armas: SistemaArmas = None, sistema_sensores: SistemaSensores = None):
        self.nombre = nombre
        self.pais = pais
        self.eslora = eslora
        self.desplazamiento = desplazamiento
        self.velocidadMaxima = velocidadMaxima
        self.sistema_armas = sistema_armas if sistema_armas is not None else SistemaArmas()
        self.sistema_sensores = sistema_sensores if sistema_sensores is not None else SistemaSensores()
        self._integridad = 100
        self.capitan = None

    def navegar(self, rumbo: float, velocidad: float):
        velocidad_real = min(velocidad, self.velocidadMaxima)
        print(f"  [{self.nombre}] Navegando rumbo {rumbo}° a {velocidad_real} nudos")

    def detenerse(self):
        print(f"  [{self.nombre}] Maniobra: detenerse. Velocidad a 0 nudos")

    def recibirDanio(self, puntos: int):
        self._integridad -= puntos
        if self._integridad < 0:
            self._integridad = 0
        print(f"  [{self.nombre}] ¡Ha recibido {puntos} puntos de daño! Integridad={self._integridad}%")

    def estaOperativa(self):
        op = self._integridad > 0
        estado = "OPERATIVA" if op else "DESTRUIDA"
        print(f"  [{self.nombre}] Estado: {estado} (Integridad: {self._integridad}%)")
        return op

    def info(self):
        """Imprime información completa de la plataforma"""
        print(f"\n{'='*70}")
        print(f"PLATAFORMA: {self.nombre}")
        print(f"{'='*70}")
        print(f"  País: {self.pais}")
        print(f"  Eslora: {self.eslora} m")
        print(f"  Desplazamiento: {self.desplazamiento} t")
        print(f"  Velocidad máxima: {self.velocidadMaxima} nudos")
        print(f"  Integridad: {self._integridad}%")
        if self.capitan:
            print(f"  Capitán: {self.capitan.nombre} (Rango: {self.capitan.rango}, Exp: {self.capitan.aniosExperiencia} años)")
        else:
            print(f"  Capitán: (sin asignar)")
        print(f"\n  SISTEMA DE ARMAS:")
        print(f"    - Cañones: {self.sistema_armas.numCanones}")
        print(f"    - Misiles: {self.sistema_armas.numMisiles}")
        print(f"    - Torpedos: {self.sistema_armas.numTorpedos}")
        print(f"\n  SISTEMA DE SENSORES:")
        print(f"    - Radar: {'SÍ' if self.sistema_sensores.tieneRadar else 'NO'}")
        print(f"    - Sonar: {'SÍ' if self.sistema_sensores.tieneSonar else 'NO'}")
        print(f"    - Rango detección: {self.sistema_sensores.rangoDeteccionKm} km")


class Fragata(PlataformaNaval):
    def __init__(self, *args, misilesAntiaereos=8, helicopterosEmb=1, rolPrincipal='Escolta', **kwargs):
        super().__init__(*args, **kwargs)
        self.misilesAntiaereos = misilesAntiaereos
        self.helicopterosEmb = helicopterosEmb
        self.rolPrincipal = rolPrincipal

    def dispararMisilAA(self):
        if self.misilesAntiaereos > 0 and self.sistema_armas.dispararArma('misil'):
            self.misilesAntiaereos -= 1
            print(f"  [{self.nombre}] ¡DISPARADO MISIL ANTIAÉREO! Misiles AA restantes: {self.misilesAntiaereos}")
            return True
        print(f"  [{self.nombre}] No hay misiles AA disponibles")
        return False

    def despegarHelicoptero(self):
        if self.helicopterosEmb > 0:
            print(f"  [{self.nombre}] ¡Despegando helicóptero desde cubierta!")
            return True
        print(f"  [{self.nombre}] No hay helicópteros embarcados")
        return False

    def info(self):
        super().info()
        print(f"\n  ESPECIFICIDADES FRAGATA:")
        print(f"    - Rol principal: {self.rolPrincipal}")
        print(f"    - Misiles antiaéreos: {self.misilesAntiaereos}")
        print(f"    - Helicópteros embarcados: {self.helicopterosEmb}")
        print(f"{'='*70}")


class Corbeta(PlataformaNaval):
    def __init__(self, *args, misilesAntibuque=4, autonomiaDias=10, **kwargs):
        super().__init__(*args, **kwargs)
        self.misilesAntibuque = misilesAntibuque
        self.autonomiaDias = autonomiaDias

    def dispararMisilAntibuque(self):
        if self.misilesAntibuque > 0 and self.sistema_armas.dispararArma('misil'):
            self.misilesAntibuque -= 1
            print(f"  [{self.nombre}] ¡DISPARADO MISIL ANTIBUQUE! Restan: {self.misilesAntibuque}")
            return True
        print(f"  [{self.nombre}] No hay misiles antibuque disponibles")
        return False

    def realizarPatrulla(self, costera: bool):
        t = 'costera' if costera else 'de alta mar'
        print(f"  [{self.nombre}] Realizando patrulla {t}...")

    def info(self):
        super().info()
        print(f"\n  ESPECIFICIDADES CORBETA:")
        print(f"    - Misiles antibuque: {self.misilesAntibuque}")
        print(f"    - Autonomía: {self.autonomiaDias} días")
        print(f"{'='*70}")


class Submarino(PlataformaNaval):
    def __init__(self, *args, profundidadMaxima=300, tipoPropulsion='diesel-eléctrico', tubosLanzatorpedos=4, **kwargs):
        super().__init__(*args, **kwargs)
        self.profundidadMaxima = profundidadMaxima
        self.tipoPropulsion = tipoPropulsion
        self.tubosLanzatorpedos = tubosLanzatorpedos
        self.profundido = False

    def sumergirse(self, profundidad: int):
        if profundidad <= self.profundidadMaxima:
            self.profundido = True
            print(f"  [{self.nombre}] ¡Sumergiéndose a {profundidad} m!")
            return True
        print(f"  [{self.nombre}] Profundidad solicitada excede la máxima ({self.profundidadMaxima} m)")
        return False

    def emerger(self):
        if self.profundido:
            self.profundido = False
            print(f"  [{self.nombre}] ¡Emergiendo a superficie!")
            return True
        print(f"  [{self.nombre}] Ya está en superficie")
        return False

    def lanzarTorpedo(self):
        if self.tubosLanzatorpedos > 0 and self.sistema_armas.dispararArma('torpedo'):
            self.tubosLanzatorpedos -= 1
            print(f"  [{self.nombre}] ¡TORPEDO LANZADO! Tubos disponibles: {self.tubosLanzatorpedos}")
            return True
        print(f"  [{self.nombre}] No hay torpedos disponibles")
        return False

    def info(self):
        super().info()
        print(f"\n  ESPECIFICIDADES SUBMARINO:")
        print(f"    - Tipo de propulsión: {self.tipoPropulsion}")
        print(f"    - Profundidad máxima: {self.profundidadMaxima} m")
        print(f"    - Tubos lanzatorpedos: {self.tubosLanzatorpedos}")
        print(f"    - Estado: {'SUMERGIDO' if self.profundido else 'EN SUPERFICIE'}")
        print(f"{'='*70}")


class Flota:
    def __init__(self, nombre: str, zonaOperacion: str):
        self.nombre = nombre
        self.zonaOperacion = zonaOperacion
        self.plataformas = []

    def agregarPlataforma(self, p: PlataformaNaval):
        if p not in self.plataformas:
            self.plataformas.append(p)
            print(f"  [Flota {self.nombre}] Plataforma '{p.nombre}' agregada a la flota")

    def retirarPlataforma(self, p: PlataformaNaval):
        if p in self.plataformas:
            self.plataformas.remove(p)
            print(f"  [Flota {self.nombre}] Plataforma '{p.nombre}' retirada de la flota")

    def ordenarAtaque(self):
        print(f"\n  [Flota {self.nombre}] ¡ORDEN DE ATAQUE EN ZONA {self.zonaOperacion}!")
        for p in self.plataformas:
            if isinstance(p, Fragata):
                p.dispararMisilAA()
            elif isinstance(p, Corbeta):
                p.dispararMisilAntibuque()
            elif isinstance(p, Submarino):
                p.lanzarTorpedo()

    def mostrarInfoFlota(self):
        print(f"\n{'*'*70}")
        print(f"FLOTA: {self.nombre}")
        print(f"Zona de operación: {self.zonaOperacion}")
        print(f"Plataformas: {len(self.plataformas)}")
        print(f"{'*'*70}")
        for i, p in enumerate(self.plataformas, 1):
            print(f"\n{i}. {p.nombre} ({type(p).__name__})")
            print(f"   País: {p.pais}, Integridad: {p._integridad}%")
            print(f"   Capitán: {p.capitan.nombre if p.capitan else 'Sin asignar'}")
        print(f"{'*'*70}\n")


class Capitan:
    def __init__(self, nombre: str, rango: str, aniosExperiencia: int):
        self.nombre = nombre
        self.rango = rango
        self.aniosExperiencia = aniosExperiencia
        self.plataforma = None

    def darOrden(self, orden: str):
        print(f"  [Capitán {self.nombre}] Orden: {orden}")

    def asumirMando(self, plataforma: PlataformaNaval):
        if self.plataforma is not None:
            print(f"  [Capitán {self.nombre}] Cambiando mando de {self.plataforma.nombre} a {plataforma.nombre}")
        self.plataforma = plataforma
        plataforma.capitan = self
        print(f"  [Capitán {self.nombre}] Asumido mando de {plataforma.nombre}")


# ============ PROGRAMA PRINCIPAL ============

def main():
    print("\n" + "="*70)
    print("SIMULADOR DE BATALLA NAVAL - EJERCICIO 1 (CONSOLA)")
    print("="*70 + "\n")

    # ========== 1. CREAR PLATAFORMAS ==========
    print("[1] CREAR PLATAFORMAS NAVALES")
    print("-" * 70)

    fragata = Fragata(
        nombre="F-101 Almirante Cervera",
        pais="España",
        eslora=140.5,
        desplazamiento=4500,
        velocidadMaxima=28.0,
        misilesAntiaereos=6,
        helicopterosEmb=1,
        rolPrincipal="AA"
    )

    corbeta = Corbeta(
        nombre="C-201 Descubierta",
        pais="España",
        eslora=85.0,
        desplazamiento=1500,
        velocidadMaxima=25.0,
        misilesAntibuque=4,
        autonomiaDias=15
    )

    submarino = Submarino(
        nombre="S-301 Isaac Peral",
        pais="España",
        eslora=70.0,
        desplazamiento=2200,
        velocidadMaxima=20.0,
        profundidadMaxima=400,
        tipoPropulsion="nuclear",
        tubosLanzatorpedos=6
    )

    print("✓ Fragata creada")
    print("✓ Corbeta creada")
    print("✓ Submarino creado\n")

    # ========== 2. CREAR CAPITÁN Y ASIGNARLO ==========
    print("[2] CREAR CAPITÁN Y ASIGNARLO A LA FRAGATA")
    print("-" * 70)

    capitan = Capitan(
        nombre="Luis García López",
        rango="Capitán de Fragata",
        aniosExperiencia=15
    )
    capitan.asumirMando(fragata)
    print()

    # ========== 3. CREAR FLOTA Y AGREGAR PLATAFORMAS ==========
    print("[3] CREAR FLOTA Y AGREGAR PLATAFORMAS")
    print("-" * 70)

    flota = Flota(nombre="Flota Atlántica", zonaOperacion="Atlántico Norte")
    flota.agregarPlataforma(fragata)
    flota.agregarPlataforma(corbeta)
    flota.agregarPlataforma(submarino)
    print()

    # ========== 4. MOSTRAR INFORMACIÓN INICIAL ==========
    print("[4] INFORMACIÓN INICIAL DE PLATAFORMAS")
    print("-" * 70)

    fragata.info()
    corbeta.info()
    submarino.info()

    # ========== 5. SIMULAR ACCIONES ==========
    print("\n[5] SIMULACIÓN DE ACCIONES")
    print("-" * 70)

    print("\n>>> FRAGATA: Disparar misil AA y despegar helicóptero")
    fragata.sistema_sensores.escanearSuperficie()
    fragata.dispararMisilAA()
    fragata.despegarHelicoptero()

    print("\n>>> CORBETA: Realizar patrulla costera")
    corbeta.realizarPatrulla(costera=True)

    print("\n>>> SUBMARINO: Sumergirse, escanear y lanzar torpedo")
    submarino.sumergirse(250)
    submarino.sistema_sensores.escanearSubmarino()
    submarino.lanzarTorpedo()

    # ========== 6. APLICAR DAÑO ==========
    print("\n[6] APLICACIÓN DE DAÑO")
    print("-" * 70)

    print("\n>>> Fragata recibe fuego enemigo...")
    fragata.recibirDanio(30)

    print("\n>>> Corbeta recibe fuego enemigo...")
    corbeta.recibirDanio(50)

    print("\n>>> Submarino recibe fuego enemigo...")
    submarino.recibirDanio(20)

    # ========== 7. CAMBIAR VALORES ==========
    print("\n[7] CAMBIO DE VALORES (REPARACIONES / RESUPPLY)")
    print("-" * 70)

    print("\nRepotenciando sistemas...")
    fragata.sistema_armas.numMisiles = 8
    corbeta.sistema_armas.numMisiles = 4
    submarino.sistema_armas.numTorpedos = 6
    print("✓ Misiles y torpedos repotenciados\n")

    # ========== 8. MOSTRAR INFORMACIÓN ACTUALIZADA ==========
    print("[8] INFORMACIÓN ACTUALIZADA DE PLATAFORMAS")
    print("-" * 70)

    fragata.info()
    corbeta.info()
    submarino.info()

    # ========== 9. INFORMACIÓN DE LA FLOTA ==========
    print("\n[9] INFORMACIÓN DE LA FLOTA")
    flota.mostrarInfoFlota()

    # ========== 10. ORDEN DE ATAQUE COORDINADA ==========
    print("[10] ORDEN DE ATAQUE COORDINADA")
    print("-" * 70)
    flota.ordenarAtaque()

    # ========== 11. ESTADO FINAL ==========
    print("\n[11] ESTADO FINAL DE OPERATIVIDAD")
    print("-" * 70)

    fragata.estaOperativa()
    corbeta.estaOperativa()
    submarino.estaOperativa()

    print("\n" + "="*70)
    print("FIN DE LA SIMULACIÓN")
    print("="*70 + "\n")


if __name__ == '__main__':
    main()
