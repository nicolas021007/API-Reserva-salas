from domain.usuario import Usuario
from domain.sala import Sala
from domain.reserva import Reserva
from repositories.memory import db


def criar_usuario(id: int ,nome: str, email: str):

    id: int
    nome:nome
    email: email

    novo_usuario = Usuario

def listar_usuarios(nome):

    if not novo_usuario:
        raise("Esse usúario não existe!")
    else:
        usuario_cadastrado = novo_usuario.memory()



def criar_sala(nome: str, capacidade: int, bloco: str):
    nome: nome
    capacidade: capacidade
    bloco: bloco

    nova_sala = Sala



def listar_salas():
    if not nova_sala:
        raise("Essa sala não existe")
    else:
        sala_cadastrada = nova_sala.memory()
    


def criar_reserva(usuario_id: int, sala_id: int, data: str, hora_inicio: str, hora_fim: str):
    usuario_id: usuario_id
    sala_id: sala_id
    data:data
    hora_inicio: hora_inicio
    hora_fim: hora_fim

    nova_reserva = Reserva


def listar_reservas():
    if not nova_reserva:
        raise("Essa reserva não existe!")
    else:
        reserva_cadastrada = nova_reserva.memory

    


def listar_reservas_usuario(usuario_id: int):
    pass


def buscar_reserva(reserva_id: int):
    pass


def cancelar_reserva(reserva_id: int):
    pass


def finalizar_reserva(reserva_id: int, hora_atual: str):
    pass