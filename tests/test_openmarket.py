import math, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd, pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import openmarket


def ohlc(close, vol=1000.0, spread=1.0):
    idx = pd.bdate_range("2024-01-01", periods=len(close))
    c = pd.Series(close, index=idx, dtype=float)
    return pd.DataFrame({"Open": c, "High": c + spread, "Low": c - spread, "Close": c, "Volume": vol}, index=idx)


# 13 · RSI plano
def test_rsi_plano_es_50_y_calentamiento_sin_senal():
    r = openmarket.rsi(pd.Series([100.0] * 60))
    assert r.iloc[-1] == 50.0 and r.iloc[:42].isna().all()


def test_rsi_solo_subidas_es_100():
    assert openmarket.rsi(pd.Series(np.arange(1, 80, dtype=float))).iloc[-1] == 100.0


# 07 · perfil aproximado con volumen cero / poco dato
def test_perfil_volumen_cero_falla():
    with pytest.raises(ValueError):
        openmarket.perfil_aproximado_precio_tipico(ohlc(np.linspace(90, 110, 40), vol=0.0))


def test_perfil_devuelve_bordes_y_metodo():
    p = openmarket.perfil_aproximado_precio_tipico(ohlc(np.linspace(90, 110, 40)))
    assert p["metodo"].startswith("perfil aproximado") and p["val_borde_inferior"] < p["vah_borde_superior"]


# 38 · validación de datos
def test_serie_vacia_falla():
    with pytest.raises(ValueError):
        openmarket.validar_ohlcv(pd.DataFrame(columns=["Open", "High", "Low", "Close", "Volume"]))


def test_ohlc_imposible_se_elimina_y_se_informa():
    d = ohlc(np.linspace(100, 120, 300))
    d.iloc[5, d.columns.get_loc("High")] = 1.0  # High < Close: imposible
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        limpio, inf = openmarket.validar_ohlcv(d)
    assert inf["filas_ohlc_imposibles_eliminadas"] == 1 and len(limpio) == 299


def test_vwap_volumen_cero_es_nan():
    d = ohlc(np.linspace(100, 110, 30), vol=0.0)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        assert openmarket.vwap_anclado(d, d.index[0]).isna().all()


def test_vwap_ancla_fuera_falla():
    d = ohlc(np.linspace(100, 110, 30))
    with pytest.raises(ValueError):
        openmarket.vwap_anclado(d, "1990-01-01")


# 05 · tamaño con capital insuficiente
def test_tamano_limitado_por_exposicion():
    t = openmarket.tamano_posicion(10_000, 0.01, 100, 99.99)
    assert t.unidades == 100 and t.limitado_por == "exposicion" and t.nocional <= 10_000


def test_tamano_cero_avisa():
    t = openmarket.tamano_posicion(50, 0.01, 100, 90)
    assert t.unidades == 0 and t.aviso


# 11 · Fibonacci lineal vs log
def test_fib_100_400():
    assert math.isclose(openmarket.fib_retrocesos(100, 400, "lineal")[0.5], 250)
    assert math.isclose(openmarket.fib_retrocesos(100, 400, "log")[0.5], 200)


# 12 / 26 · swings causales y doble suelo
def test_swings_no_usan_barras_futuras():
    d = ohlc(np.arange(100, 200, dtype=float))  # máximos estrictamente crecientes
    sw = openmarket.swings_confirmados(d, 5)
    assert sw.empty or ((sw.fecha_extremo <= d.index[-6]).all() and (sw.tipo != "maximo").all())


def test_doble_suelo_sin_rebote_no_se_reporta():
    base = np.r_[np.linspace(120, 100, 20), np.full(30, 100.0) + np.sin(np.arange(30)) * 0.2, np.linspace(100, 101, 20)]
    assert openmarket.dobles_suelos(ohlc(base, spread=0.1)).empty


def test_doble_suelo_con_rebote_y_ruptura_confirma():
    seg = np.r_[np.linspace(130, 100, 20), np.linspace(100, 115, 15), np.linspace(115, 100.5, 15), np.linspace(100.5, 125, 25)]
    r = openmarket.dobles_suelos(ohlc(seg, spread=0.5), orden=5, rebote_min_atr=2)
    assert not r.empty and (r.estado == "confirmado").any()
    fila = r[r.estado == "confirmado"].iloc[0]
    assert fila.fecha_senal >= fila.confirmacion_t2


# 01 / 02 · R con signo y rangos de entrada (cifras del informe auditado)
def test_btc_entrada_52k_objetivo_bajo_entrada_es_negativo():
    assert round(openmarket.r_multiplo(52_000, 39_500, 51_600), 3) == -0.032


def test_dxy_y_tlt_rangos():
    assert round(openmarket.r_multiplo(104.6, 100.4, 112.64), 2) == 1.91
    assert math.isclose(openmarket.r_multiplo(80.5, 77.3, 85.7), 1.625)  # la auditoría lo redondea a 1,63
    assert round(openmarket.r_multiplo(80.5, 77.3, 87.4), 2) == 2.16


def test_r_ponderado():
    assert math.isclose(openmarket.r_ponderado(100, 90, [110, 130], [0.5, 0.5]), 2.0)


# 33 · stops cortos
def test_stop_atr_corto_por_encima():
    assert openmarket.stop_atr(100, 2, 2, "corto") == 104 and openmarket.stop_atr(100, 2, 2, "largo") == 96
    with pytest.raises(ValueError):
        openmarket.r_multiplo(100, 95, 80, "corto")


# 06 · riesgo bruto
def test_riesgo_bruto_no_descuenta_correlacion():
    assert openmarket.riesgo_abierto_bruto([0.01, 0.01]) == 0.02


# 34 · anualización
def test_sharpe_exige_periodos_y_cambia_con_calendario():
    r = pd.Series(np.random.default_rng(1).normal(0.001, 0.02, 500))
    assert math.isclose(openmarket.sharpe(r, 365) / openmarket.sharpe(r, 252), math.sqrt(365 / 252))


# 15 · VaR vs ES
def test_es_mayor_o_igual_que_var():
    r = pd.Series(np.random.default_rng(2).standard_t(3, 2000) / 100)
    assert openmarket.es_historico(r) >= openmarket.var_historico(r)


# 14 · ruina
def test_ruina_simetrica_y_payoff_distinto():
    assert math.isclose(openmarket.ruina_paseo_simetrico(0.55, 10), (0.45 / 0.55) ** 10)
    a = openmarket.ruina_montecarlo([1, -1], 0.1, 0.5, 200, n_sim=800, semilla=3)
    b = openmarket.ruina_montecarlo([3, -1, -1], 0.1, 0.5, 200, n_sim=800, semilla=3)
    assert a != b


# 28 · delta vs probabilidad
def test_delta_distinta_de_nd2():
    o = openmarket.black_scholes_call(100, 100, 1, 0.02, 0.3)
    assert o["delta"] > o["prob_neutral_riesgo_itm"]
