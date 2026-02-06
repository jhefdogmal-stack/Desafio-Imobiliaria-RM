import csv

# Criando a estrutura principal (Orientação a Objetos)
class OrcamentoRM:
    def __init__(self, tipo, quartos, garagem, criancas):
        self.tipo = tipo.lower()
        self.quartos = quartos
        self.garagem = garagem
        self.criancas = criancas
        self.valor_contrato = 2000.00
        self.mensalidade = 0.0

    def calcular(self, vagas_estudio=0):
        # Definição dos valores base
        if self.tipo == "apartamento":
            self.mensalidade = 700.0
            if self.quartos == 2: self.mensalidade += 200.0
            if self.garagem: self.mensalidade += 300.0
            if not self.criancas: self.mensalidade *= 0.95 # Desconto 5%
        elif self.tipo == "casa":
            self.mensalidade = 900.0
            if self.quartos == 2: self.mensalidade += 250.0
            if self.garagem: self.mensalidade += 300.0
        elif self.tipo == "estudio":
            self.mensalidade = 1200.0
            if self.garagem:
                # 250 pelas 2 primeiras vagas + 60 por vaga extra
                vagas_extras = max(0, vagas_estudio - 2)
                self.mensalidade += 250.0 + (vagas_extras * 60)
        return self.mensalidade

    def gerar_csv(self):
        v_parc = self.valor_contrato / 5
        with open('orcamento_12_meses.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Mes', 'Aluguel', 'Parcela_Contrato', 'Total_Mensal'])
            for mes in range(1, 13):
                p_c = v_parc if mes <= 5 else 0.0
                writer.writerow([mes, f"{self.mensalidade:.2f}", f"{p_c:.2f}", f"{self.mensalidade + p_c:.2f}"])
        print("\n✔ Arquivo 'orcamento_12_meses.csv' criado com sucesso!")

# --- Início do Programa ---
print("--- SISTEMA IMOBILIÁRIA R.M ---")
t = input("Tipo (Casa/Apartamento/Estudio): ")
q = int(input("Quartos (1 ou 2): "))
g = input("Deseja garagem? (S/N): ").upper() == 'S'
c = input("Possui crianças? (S/N): ").upper() == 'S'
v_est = int(input("Total de vagas (apenas para Estudio): ") or 0) if t.lower() == "estudio" else 0

orc = OrcamentoRM(t, q, g, c)
valor = orc.calcular(v_est)
print(f"\nResultado: O valor mensal será de R$ {valor:.2f}")
orc.gerar_csv()