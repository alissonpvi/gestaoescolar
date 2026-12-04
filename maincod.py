class Aluno:
    def __init__(self, nome, media):
        self.nome = nome
        self.media = float(media)
        self.situacao = self.calcular_situacao()

    def calcular_situacao(self):
        # Define a situação automaticamente com base na média
        if self.media >= 7.0:
            return "Aprovado"
        elif self.media >= 5.0:
            return "Recuperação"
        else:
            return "Reprovado"

    def atualizar_dados(self, novo_nome, nova_media):
        self.nome = novo_nome
        self.media = float(nova_media)
        self.situacao = self.calcular_situacao()

    def __str__(self):
        return f"{self.nome} | {self.media} | {self.situacao}"


class Escola:
    def __init__(self):
        self.alunos = []

    def inscrever_aluno(self):
        nome = input("Informe o nome do aluno: ")
        media = input("Informe a média do aluno: ")
        
        novo_aluno = Aluno(nome, media)
        self.alunos.append(novo_aluno)
        print(f"Aluno {nome} cadastrado com sucesso!")

    def editar_aluno(self):
        nome_busca = input("Informe o nome atual do aluno que deseja atualizar: ")
        for aluno in self.alunos:
            if aluno.nome.lower() == nome_busca.lower():
                novo_nome = input("Informe o novo nome do aluno: ")
                nova_media = input("Informe a nova média do aluno: ")
                aluno.atualizar_dados(novo_nome, nova_media)
                print("Dados atualizados com sucesso!")
                return
        print("Aluno não encontrado.")

    def excluir_aluno(self):
        nome_busca = input("Informe o nome do aluno que deseja remover: ")
        for aluno in self.alunos:
            if aluno.nome.lower() == nome_busca.lower():
                confirmacao = input(f"Tem certeza que deseja remover {aluno.nome}? (s/n): ")
                if confirmacao.lower() == 's':
                    self.alunos.remove(aluno)
                    print("Aluno removido com sucesso!")
                else:
                    print("Ação cancelada.")
                return
        print("Aluno não encontrado.")

    def visualizar_alunos(self, lista_para_exibir=None):
        if lista_para_exibir is None:
            lista_para_exibir = self.alunos

        if not lista_para_exibir:
            print("\nNenhum aluno encontrado.")
            return

        print("\n--- LISTA DE ALUNOS ---")
        print("Nome | Média | Situação")
        print("-" * 25)
        for aluno in lista_para_exibir:
            print(aluno)
        print("-" * 25)

    def filtrar_alunos(self):
        print("\nSelecione o filtro:")
        print("1 - Mostrar todos os alunos")
        print("2 - Mostrar alunos aprovados")
        print("3 - Mostrar alunos de recuperação")
        print("4 - Mostrar alunos reprovados")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            self.visualizar_alunos()
        elif opcao == '2':
            aprovados = [a for a in self.alunos if a.situacao == "Aprovado"]
            self.visualizar_alunos(aprovados)
        elif opcao == '3':
            recuperacao = [a for a in self.alunos if a.situacao == "Recuperação"]
            self.visualizar_alunos(recuperacao)
        elif opcao == '4':
            reprovados = [a for a in self.alunos if a.situacao == "Reprovado"]
            self.visualizar_alunos(reprovados)
        else:
            print("Opção inválida.")

    def salvar_arquivo(self):
        nome_arquivo = input("Informe o nome do arquivo para salvar (ex: dados.txt): ")
        try:
            with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
                for aluno in self.alunos:
                    arquivo.write(f"{aluno.nome}, {aluno.media}, {aluno.situacao}\n")
            print("Dados salvos com sucesso!")
        except Exception as e:
            print(f"Erro ao salvar arquivo: {e}")

    def carregar_arquivo(self):
        nome_arquivo = input("Informe o nome do arquivo para carregar (ex: dados.txt): ")
        try:
            with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
                for linha in arquivo:
                    partes = linha.strip().split(',')
                    if len(partes) == 3:
                        nome = partes[0].strip()
                        media = partes[1].strip()
                        # Cria e adiciona o aluno resgatando os dados do arquivo
                        aluno = Aluno(nome, media)
                        self.alunos.append(aluno)
            print("Alunos carregados com sucesso!")
        except FileNotFoundError:
            print("Arquivo não encontrado.")
        except Exception as e:
            print(f"Erro ao carregar arquivo: {e}")


# --- MENU PRINCIPAL ---
def main():
    escola = Escola()

    while True:
        print("\n=== SISTEMA DE GERENCIAMENTO ESCOLAR ===")
        print("1. Inscrever novo aluno")
        print("2. Editar dados de um aluno")
        print("3. Excluir aluno")
        print("4. Visualizar todos os alunos")
        print("5. Filtrar alunos por situação")
        print("6. Salvar alunos em arquivo")
        print("7. Carregar alunos de arquivo")
        print("8. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            escola.inscrever_aluno()
        elif opcao == '2':
            escola.editar_aluno()
        elif opcao == '3':
            escola.excluir_aluno()
        elif opcao == '4':
            escola.visualizar_alunos()
        elif opcao == '5':
            escola.filtrar_alunos()
        elif opcao == '6':
            escola.salvar_arquivo()
        elif opcao == '7':
            escola.carregar_arquivo()
        elif opcao == '8':
            print("Saindo do sistema. Até mais!")
            break
        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    main()