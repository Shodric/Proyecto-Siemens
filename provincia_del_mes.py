from mes import Mes
from provincia import Provincia
from territorio import territorio_desde
from paneles import Panel, Paneles

DIAS_POR_MES = {
    Mes.ENERO: 31,
    Mes.FEBRERO: 28,
    Mes.MARZO: 31,
    Mes.ABRIL: 30,
    Mes.MAYO: 31,
    Mes.JUNIO: 30,
    Mes.JULIO: 31,
    Mes.AGOSTO: 31,
    Mes.SEPTIEMBRE: 30,
    Mes.OCTUBRE: 31,
    Mes.NOVIEMBRE: 30,
    Mes.DICIEMBRE: 31,
}

def provincia_del_mes(
    provincia: Provincia,
    mes: Mes,
    panel: Panel = Paneles.MONOCRISTALINO,
    cantidad_paneles: int = 1
) -> float:
    """
    Calcula los kWh totales generados en una provincia y mes específicos.
    """
    territorio = territorio_desde(provincia)
    horas_sol_pico = territorio.irradiacion_diaria(mes)
    kwh_diarios = panel.produccion_por_unidad_instalada(cantidad_paneles, horas_sol_pico)
    kwh_mensuales = kwh_diarios * DIAS_POR_MES[mes]
    return round(kwh_mensuales, 2)
