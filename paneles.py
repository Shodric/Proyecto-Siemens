import math

class Panel:
    
    """
    Clase para definir los diferente tipos de paneles solares
    """
    
    def __init__(self, eficiencia: int, potencia_pico: int, factor_perdida: float = 0.80,):
        self.eficiencia = eficiencia 
        """Porcentaje de eficiencia"""
        self.potencia_pico = potencia_pico
        """Potencia pico en W"""
        self.factor_perdida = factor_perdida
        """Rendimiento real (Se suele perder energia por calor y cables)"""

    def produccion_por_area(self, area_m2: float, dias: int, horas_sol_pico: float) -> float:
        """Estima los kWh del período a partir de la superficie de paneles."""
        eficiencia = self.eficiencia / 100
        return area_m2 * horas_sol_pico * eficiencia * self.factor_perdida * dias

    def produccion_por_unidad_instalada(self, cantidad: int, horas_sol_pico: float) -> float:
        """
        Calcula los kWh diarios generados por N paneles usando su factor de pérdida
        """
        potencia_total_kw = (self.potencia_pico * cantidad) / 1000
        return potencia_total_kw * horas_sol_pico * self.factor_perdida

    def paneles_necesarios(self, consumo_diario_kwh: float, horas_sol_pico: float) -> int:
        """
        Da la cantidad mínima de paneles para cubrir un consumo diario.
        """
        energia_por_panel = self.produccion_por_unidad_instalada(1, horas_sol_pico)
        return math.ceil(consumo_diario_kwh / energia_por_panel) # Usamos `math.ceil` para redondear a su techo superior

class PanelMonocristalino(Panel):
    """
    Estándar comercial para hogares e industria
    """
    def __init__(self, eficiencia = 20, potencia_pico = 200, factor_perdida = 0.8):
        super().__init__(eficiencia, potencia_pico, factor_perdida)

class PanelPolicristalino(Panel):
    """
    Comercial, aunque desplazado por el monocristalino
    """
    def __init__(self, eficiencia = 15, potencia_pico = 150, factor_perdida = 0.77):
        super().__init__(eficiencia, potencia_pico, factor_perdida)

class PanelCdTE(Panel):
    """
    Telururo de Cadmio - Comercial, usado sobre todo en grandes parques solares
    """
    def __init__(self, eficiencia = 18, potencia_pico = 180, factor_perdida = 0.84):
        super().__init__(eficiencia, potencia_pico, factor_perdida)

class PanelPerovskita(Panel):
    """
    Primeros módulos comerciales y fase precomercial
    """
    def __init__(self, eficiencia = 24, potencia_pico = 240, factor_perdida = 0.83):
        super().__init__(eficiencia, potencia_pico, factor_perdida)

class PanelOPV(Panel):
    """
    Células orgánicas - Comercialización de nicho (vidrios, fachadas, interiores)
    """
    def __init__(self, eficiencia = 8, potencia_pico = 80, factor_perdida = 0.82):
        super().__init__(eficiencia, potencia_pico, factor_perdida)

class Paneles:
    """Tipos de Paneles Solares"""
    MONOCRISTALINO = PanelMonocristalino()
    POLICRISTALINO = PanelPolicristalino()
    CDTE = PanelCdTE()
    PEROVSKITA = PanelPerovskita()
    OPV = PanelOPV()

    lista = [MONOCRISTALINO, POLICRISTALINO, CDTE, PEROVSKITA, OPV]
