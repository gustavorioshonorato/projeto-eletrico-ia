"""Uma carga que o motor não conhecia. Herda da partida direta e troca só o que é diferente."""
from objetos import PartidaDireta


class SoftStarter(PartidaDireta):
    tipo = "soft_starter"                          # é o que se escreve em "tipo", no projeto.json
    passa = "SS"                                   # aparelho em série: SS1 recebe R S T e entrega U V W

    def corrente(s):
        super().corrente()                         # a conta da partida direta continua valendo
        s.d["ip"] = s.d["limite_partida"]          # muda isto: a soft-starter limita a corrente de partida

    def manobrar(s):
        super().manobrar()
        s.d["aparelho"] = s.estante.menor("soft_starter", "i", s.d["i"])
