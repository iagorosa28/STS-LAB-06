import sys
import unittest
from unittest.mock import MagicMock

from src.calculadora import Calculadora


class TestEntradaSaida(unittest.TestCase):
    def setUp(self):
        self.repo = MagicMock()  # stub do repositorio
        self.calc = Calculadora(self.repo)

    def test_soma_retorna_valor_correto(self):
        resultado = self.calc.somar(5, 3)
        self.assertEqual(resultado, 8)

    def test_soma_atualiza_ultimo_resultado(self):
        self.calc.somar(5, 3)
        self.assertEqual(self.calc.obter_ultimo_resultado(), 8)

    def test_subtracao_retorna_valor_correto(self):
        resultado = self.calc.subtrair(10, 4)
        self.assertEqual(resultado, 6)

    def test_subtracao_atualiza_ultimo_resultado(self):
        self.calc.subtrair(10, 4)
        self.assertEqual(self.calc.obter_ultimo_resultado(), 6)

    def test_multiplicacao_retorna_valor_correto(self):
        resultado = self.calc.multiplicar(6, 7)
        self.assertEqual(resultado, 42)

    def test_multiplicacao_atualiza_ultimo_resultado(self):
        self.calc.multiplicar(6, 7)
        self.assertEqual(self.calc.obter_ultimo_resultado(), 42)

    def test_divisao_retorna_valor_correto(self):
        resultado = self.calc.dividir(10, 2)
        self.assertEqual(resultado, 5.0)

    def test_divisao_atualiza_ultimo_resultado(self):
        self.calc.dividir(10, 2)
        self.assertEqual(self.calc.obter_ultimo_resultado(), 5.0)

    def test_potencia_retorna_valor_correto(self):
        resultado = self.calc.potencia(2, 3)
        self.assertEqual(resultado, 8)

    def test_potencia_atualiza_ultimo_resultado(self):
        self.calc.potencia(2, 3)
        self.assertEqual(self.calc.obter_ultimo_resultado(), 8)


class TestTipagem(unittest.TestCase):
    def setUp(self):
        self.repo = MagicMock()
        self.calc = Calculadora(self.repo)

    def test_tipagem_string_rejeitada(self):
        with self.assertRaises(TypeError):
            self.calc.somar("5", 3)

    def test_tipagem_none_rejeitado(self):
        with self.assertRaises(TypeError):
            self.calc.dividir(10, None)

    def test_subtrair_rejeita_lista(self):
        with self.assertRaises(TypeError):
            self.calc.subtrair([], 1)

    def test_multiplicar_rejeita_dicionario(self):
        with self.assertRaises(TypeError):
            self.calc.multiplicar({}, 2)

    def test_potencia_rejeita_string_no_expoente(self):
        with self.assertRaises(TypeError):
            self.calc.potencia(2, "3")

    def test_bool_e_aceito_em_python(self):
        resultado = self.calc.somar(True, 2)
        self.assertEqual(resultado, 3)


class TestLimites(unittest.TestCase):
    def setUp(self):
        self.repo = MagicMock()
        self.calc = Calculadora(self.repo)

    def test_limite_zero(self):
        self.assertEqual(self.calc.somar(0, 5), 5)

    def test_limite_float_pequeno(self):
        self.assertAlmostEqual(self.calc.multiplicar(-1e-10, 2), -2e-10)

    def test_limite_float_grande(self):
        grande = sys.float_info.max / 2
        resultado = self.calc.somar(grande, grande)
        self.assertFalse(resultado == float("inf"))

    def test_divisor_muito_pequeno_proximo_de_zero(self):
        resultado = self.calc.dividir(1, 1e-10)
        self.assertAlmostEqual(resultado, 1e10)

    def test_potencia_com_expoente_negativo(self):
        resultado = self.calc.potencia(2, -2)
        self.assertEqual(resultado, 0.25)

    def test_potencia_com_expoente_fracionario(self):
        resultado = self.calc.potencia(9, 0.5)
        self.assertEqual(resultado, 3.0)


class TestValoresForaIntervalo(unittest.TestCase):
    def setUp(self):
        self.repo = MagicMock()
        self.calc = Calculadora(self.repo)

    def test_divisao_por_zero_levanta_excecao(self):
        with self.assertRaises(ValueError):
            self.calc.dividir(10, 0)


class TestMensagensErro(unittest.TestCase):
    def setUp(self):
        self.repo = MagicMock()
        self.calc = Calculadora(self.repo)

    def test_mensagem_divisao_por_zero(self):
        with self.assertRaisesRegex(ValueError, "Divisao por zero"):
            self.calc.dividir(5, 0)

    def test_mensagem_tipo_invalido(self):
        with self.assertRaisesRegex(TypeError, "Argumentos devem ser numeros"):
            self.calc.somar("x", 1)

    def test_mensagem_tipo_invalido_em_potencia(self):
        with self.assertRaisesRegex(TypeError, "Argumentos devem ser numeros"):
            self.calc.potencia("x", 2)


class TestFluxosControle(unittest.TestCase):
    def setUp(self):
        self.repo = MagicMock()
        self.calc = Calculadora(self.repo)

    def test_caminho_divisao_normal(self):
        self.assertEqual(self.calc.dividir(10, 2), 5.0)

    def test_caminho_divisao_erro(self):
        with self.assertRaises(ValueError):
            self.calc.dividir(10, 0)

    def test_caminho_soma_valida(self):
        self.assertEqual(self.calc.somar(1, 2), 3)

    def test_caminho_soma_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.somar("a", 2)

    def test_caminho_subtracao_valida(self):
        self.assertEqual(self.calc.subtrair(9, 4), 5)

    def test_caminho_subtracao_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.subtrair(9, "4")

    def test_caminho_multiplicacao_valida(self):
        self.assertEqual(self.calc.multiplicar(3, 5), 15)

    def test_caminho_multiplicacao_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.multiplicar(3, "x")

    def test_caminho_potencia_valida(self):
        self.assertEqual(self.calc.potencia(3, 2), 9)

    def test_caminho_potencia_tipo_invalido(self):
        with self.assertRaises(TypeError):
            self.calc.potencia(None, 2)


if __name__ == "__main__":
    unittest.main()