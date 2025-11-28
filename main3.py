class Pessoa:
    def __init__(self, nome, idade, cidade):
        self.nome = nome
        self.idade = idade
        self.cidade = cidade
    def apresentar(self):
        print(f'Olá! Meu nome é {self.nome}')
        print(f'Eu tenho {self.idade} anos')
        print(f'Eu moro em {self.cidade}')

pessoa1 = Pessoa('Letícia', 20, 'São Paulo')
pessoa1.apresentar()
        
   