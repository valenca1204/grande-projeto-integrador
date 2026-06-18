"""
Testes de integridade de dados para estatísticas da horta.

Cenário C1:
leituras fora da faixa física plausível não devem contaminar
média, máximo, mínimo e demais agregados.
"""

import asyncio
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"

if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

from routers import estatisticas


def test_resumo_descarta_temperatura_fisicamente_impossivel(monkeypatch):
    """
    Prova que uma leitura impossível, como 213 °C,
    não entra nos agregados do resumo.
    """
    historico_sintetico = [

    {"timestamp": "18/06/2026 10:00:00", "temperatura": 213, "umidade": 50},
    {"timestamp": "18/06/2026 10:01:00", "temperatura": 25, "umidade": 55},
    {"timestamp": "18/06/2026 10:02:00", "temperatura": 26, "umidade": 60},
    
    ]

    async def fake_get(path: str):
        assert path == "/historico/completo"
        return historico_sintetico

    monkeypatch.setattr(estatisticas.client, "get", fake_get)

    resultado = asyncio.run(estatisticas.resumo())

    assert resultado["temperatura"]["max"] != 213
    assert resultado["temperatura"]["max"] == 26
    assert resultado["temperatura"]["min"] == 25
    assert resultado["temperatura"]["media"] == 25.5
    assert resultado["temperatura"]["total"] == 2



def test_temperatura_de_borda_valida_continua_sendo_contada(monkeypatch):
    """
    Prova que uma leitura extrema, mas fisicamente plausível,
    continua sendo considerada nas estatísticas.
    """
    historico_sintetico = [
        {"timestamp": "18/06/2026", "temperatura": 25, "umidade": 50},
        {"timestamp": "18/06/2026", "temperatura": 59, "umidade": 55},
    ]

    async def fake_get(path: str):
        assert path == "/historico/completo"
        return historico_sintetico

    monkeypatch.setattr(estatisticas.client, "get", fake_get)

    resultado = asyncio.run(estatisticas.estatisticas_temperatura(ultimos=0))

    assert resultado["max"] == 59
    assert resultado["total"] == 2
    assert resultado["distribuicao"]["acima_maximo"] == 1

    