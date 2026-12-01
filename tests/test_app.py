from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parents[1] / "app.py"


def calculate(app):
    next(b for b in app.button if b.label == "Calcular resultados").click().run()
    assert not app.exception


@pytest.mark.parametrize("selection", [
    "Sem limite de capacidade", "Com capacidade máxima (K)",
    "Com população finita (N)", "Atendimento variável (M/G/1)", "Com classes de prioridade",
])
def test_each_model_calculates(selection):
    app = AppTest.from_file(str(APP), default_timeout=20).run()
    next(r for r in app.radio if r.label == "Tipo de problema").set_value(selection).run()
    if selection == "Atendimento variável (M/G/1)":
        sigma = app.number_input(key="_input_M/G/1_sigma")
        assert sigma.value is None
        calculate(app)
        assert "Informe o desvio-padrão" in app.error[0].value
        app.number_input(key="_input_M/G/1_sigma").set_value(0.0).run()
    calculate(app)
    assert not app.error
    assert app.dataframe if selection == "Com classes de prioridade" else app.metric


def test_inputs_preserved_and_units_converted():
    app = AppTest.from_file(str(APP), default_timeout=20).run()
    app.number_input(key="_input_M/M/s_lambda").set_value(3.0).run()
    calculate(app)
    app.selectbox(key="global_unit").set_value("minuto").run()
    assert app.number_input(key="_input_M/M/s_lambda").value == pytest.approx(.05)
    assert app.warning
    for section in ["Guia manual", "Probabilidades Poisson", "Ferramentas de cálculo"]:
        app.radio(key="main_section").set_value(section).run()
        assert not app.exception
    app.radio(key="main_section").set_value("Calculadora de filas").run()
    assert app.number_input(key="_input_M/M/s_lambda").value == pytest.approx(.05)
    calculate(app)



def test_priority_comparison_keeps_both_configurations():
    app = AppTest.from_file(str(APP), default_timeout=20).run()
    next(r for r in app.radio if r.label == "Tipo de problema").set_value("Com classes de prioridade").run()
    calculate(app)
    app.text_input[0].set_value("Equipe A").run()
    next(b for b in app.button if b.label == "Salvar cenário atual").click().run()
    app.number_input(key="_input_Prioridades M/M/s_s").set_value(2).run()
    calculate(app)
    app.text_input[0].set_value("Equipe B").run()
    next(b for b in app.button if b.label == "Salvar cenário atual").click().run()
    comparison = app.dataframe[1].value
    assert set(zip(comparison["Cenário"], comparison["s"])) == {("Equipe A", 1), ("Equipe B", 2)}


def test_preemptive_priority_result_views():
    app = AppTest.from_file(str(APP), default_timeout=20).run()
    next(r for r in app.radio if r.label == "Tipo de problema").set_value("Com classes de prioridade").run()
    app.number_input(key="_input_Prioridades M/M/s_s").set_value(2).run()
    app.number_input(key="_input_Prioridades M/M/s_mu_rate").set_value(3.0).run()
    rates = [0.2, 0.6, 1.2]
    for i, rate in enumerate(rates):
        app.number_input(key=f"_input_Prioridades M/M/s_class_{i}").set_value(rate).run()
    app.radio(key="_rule_Prioridades M/M/s").set_value("Com interrupção").run()
    calculate(app)

    by_class = app.dataframe[0].value
    assert by_class["λ"].tolist() == rates
    for count, duration in [("L", "W"), ("Lq", "Wq")]:
        assert by_class[count].tolist() == pytest.approx((by_class["λ"] * by_class[duration]).tolist())

    for view in ["Acumulado correto", "Convenção dos slides do professor"]:
        app.radio(key="priority_result_view").set_value(view).run()
        assert not app.exception
        assert all("Você alterou os parâmetros" not in warning.value for warning in app.warning)
        displayed = app.dataframe[0].value
        for count, duration in [("L", "W"), ("Lq", "Wq")]:
            assert displayed[duration].equals(by_class[duration])
            if view == "Acumulado correto":
                expected = by_class[count].cumsum()
            else:
                expected = by_class["λ"].cumsum() * by_class[duration]
            assert displayed[count].tolist() == pytest.approx(expected.tolist())

    assert displayed["Lq"].iloc[-1] != pytest.approx(by_class["Lq"].sum())
