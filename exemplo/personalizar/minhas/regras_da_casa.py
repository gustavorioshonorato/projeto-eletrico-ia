"""O que a sua empresa não aceita vira uma classe. O projeto só sai APROVADO se passar por ela."""
from objetos import Regra


class DiretaAte10cv(Regra):
    nome = "Motor acima de 10 cv não parte direto"
    fonte = "Padrão da nossa engenharia"

    def conferir(s, obra):
        return [f"{c['tag']}: {c['cv']} cv em partida direta" for c in obra.circuitos if c["tipo"] == "direta" and c["cv"] > 10]
