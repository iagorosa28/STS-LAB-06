import unittest
from unittest.mock import MagicMock

from src.calculadora import Calculadora


class TestComStub(unittest.TestCase):
    def setUp(self):
        self.stub_repo = MagicMock()
        self.calc = Calculadora(self.stub_repo)

    def test_soma_stub_repositorio(self):
        # stub: salvar() nao faz nada de verdade
        resultado = self.calc.somar(10, 5)
        self.assertEqual(resultado, 15)

    def test_stub_repositorio_nao_precisa_estar_pronto(self):
        # A calculadora pode ser testada mesmo antes do repositorio existir
        self.stub_repo.total.return_value = 0
        resultado = self.calc.multiplicar(3, 7)
        self.assertEqual(resultado, 21)

    def test_stub_divisao_funciona_sem_repositorio_real(self):
        resultado = self.calc.dividir(20, 4)
        self.assertEqual(resultado, 5.0)

    def test_stub_potencia_funciona_sem_repositorio_real(self):
        resultado = self.calc.potencia(2, 4)
        self.assertEqual(resultado, 16)


class TestComMock(unittest.TestCase):
    def setUp(self):
        self.mock_repo = MagicMock()
        self.calc = Calculadora(self.mock_repo)

    def test_mock_salvar_chamado_apos_soma(self):
        self.calc.somar(4, 6)
        # Verifica que salvar() foi chamado exatamente uma vez
        self.mock_repo.salvar.assert_called_once()

    def test_mock_salvar_chamado_com_argumento_correto(self):
        self.calc.somar(4, 6)
        # Verifica o argumento exato passado ao repositorio
        self.mock_repo.salvar.assert_called_once_with("4 + 6 = 10")

    def test_mock_salvar_nao_chamado_em_excecao(self):
        with self.assertRaises(TypeError):
            self.calc.somar("x", 1)
        # Se houve excecao, o repositorio NAO deve ter sido acionado
        self.mock_repo.salvar.assert_not_called()

    def test_mock_subtracao_argumento_correto(self):
        self.calc.subtrair(9, 2)
        self.mock_repo.salvar.assert_called_once_with("9 - 2 = 7")

    def test_mock_multiplicacao_argumento_correto(self):
        self.calc.multiplicar(3, 5)
        self.mock_repo.salvar.assert_called_once_with("3 * 5 = 15")

    def test_mock_divisao_argumento_correto(self):
        self.calc.dividir(8, 2)
        self.mock_repo.salvar.assert_called_once_with("8 / 2 = 4.0")

    def test_mock_divisao_nao_chama_salvar_se_der_erro(self):
        with self.assertRaises(ValueError):
            self.calc.dividir(8, 0)
        self.mock_repo.salvar.assert_not_called()

    def test_mock_potencia_argumento_correto(self):
        self.calc.potencia(2, 3)
        self.mock_repo.salvar.assert_called_once_with("2 ^ 3 = 8")


if __name__ == "__main__":
    unittest.main()