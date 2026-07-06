
# BIBLIOTECAS

# Linha : Importa o NumPy, usado nos cálculos numéricos, vetores e funções matemáticas.
import numpy as np
# Linha 6: Importa o Matplotlib, usado para gerar os gráficos dos perfis calculados.
import matplotlib.pyplot as plt


# 1) DADOS DO PROBLEMA


# Reservatório
# Linha : Define a pressão inicial do reservatório em bar.
P_res_bar = 250.0              # bar
# Linha : Define a temperatura inicial do reservatório em °C.
T_res_C = 65.0                 # °C

# Superfície / tanque
# Linha : Define a pressão atmosférica alvo em bar.
P_atm_bar = 1.01325            # bar
# Linha : Define a temperatura de superfície em °C.
T_superficie_C = 12.0          # °C

# Condição de referência do separador para correlação de Vasquez & Beggs
# Linha : Define a pressão de separador usada nas correlações de PVT.
P_sep_bar = P_atm_bar
# Linha: Define a temperatura de separador usada nas correlações de PVT.
T_sep_C = T_superficie_C

# Leito marinho
# Define a temperatura do leito marinho.
T_leito_C = 1.0                # °C

# Produção
# : Define a vazão padrão de óleo por dia.
q_o_sc_dia = 4000.0            # sm3/dia de petróleo/óleo
# Linha 31: Define a fração volumétrica de água no líquido produzido.
BSW = 0.15                     # fração de água no líquido
# Define a razão gás-líquido em condição padrão.
# %%
RGL = 40.0                    # sm3 gás / sm3 líquido
# %%

# Propriedades do fluido
#  Define o grau API do óleo.
API = 20.0
# Define a gravidade específica do gás.
gamma_g = 0.75                 # gravidade específica do gás
# Define a salinidade usada no PVT da água.
salinidade = 15.0              # para PVT da água

# Define a tensão interfacial óleo-gás.
sigma_og = 0.00841             # N/m
# Define a tensão interfacial água-gás.
sigma_wg = 0.03000             # N/m

# Geometria
# Define a profundidade do reservatório.
prof_res = 2000.0              # m
# Define a profundidade da árvore de natal molhada.
prof_ANM = 1850.0              # m
# Define a profundidade do manifold.
prof_manifold = 1500.0         # m
# Define a profundidade da superfície.
prof_superficie = 0.0          # m

# Define o ângulo do trecho do poço.
theta_poco = 65.0              # graus

# ANM -> manifold: 500 m na horizontal e 350 m na vertical
# efine a distância horizontal entre ANM e manifold.
dist_horizontal_ANM_manifold = 500.0     # m

# Tubulação
# Converte e define o diâmetro interno da tubulação em metros.
D = 5* 0.0254               # m
# Converte e define a rugosidade absoluta da tubulação em metros.
rugosidade = 0.005 * 0.0254    # m

# Transferência de calor
#Define o coeficiente térmico efetivo do trecho do poço.
TEC_poco = 2.0                 # W/m.K
# Define o coeficiente térmico efetivo dos trechos submarinos/marítimos.
TEC_mar = 1.0                  # W/m.K

# Calores específicos 
# Define o calor específico do óleo.
Cp_oleo = 2000.0               # J/kg.K
# Define o calor específico da água.
Cp_agua = 4180.0               # J/kg.K
# Define o calor específico do gás.
Cp_gas = 2200.0                # J/kg.K

# Malha
# Define o passo máximo de discretização ao longo do comprimento.
dL_max = 10.0                  # m



# 2) CONSTANTES E CONVERSÕES


# Define a aceleração da gravidade.
g = 9.80665
# Define a constante universal dos gases.
R = 8.314462618

# Define o fator de conversão de bar para Pascal.
Pa_por_bar = 100000.0
# Define o fator de conversão de bar para psi.
psi_por_bar = 14.5037738

# Define a pressão padrão em bar.
P_sc_bar = 1.01325
# Define a pressão padrão em Pascal.
P_sc_Pa = 101325.0
# Define a temperatura padrão em Kelvin.
T_sc_K = 288.706

# Define o fator de conversão entre SCF/STB e sm³/sm³.
SCF_STB = 5.61458
# Define o fator de conversão de lb/ft³ para kg/m³.
lbft3_para_kgm3 = 16.018463

# Calcula a área interna da seção transversal da tubulação.
Area = np.pi * (D / 2)**2

# 3) VAZÕES EM SUPERFÍCIE

# 4000 sm3/dia é de óleo, não de líquido total
# Converte a vazão de óleo de sm³/dia para sm³/s.
q_o_sc = q_o_sc_dia / 86400.0

# BSW = q_agua / q_liquido
# Calcula a vazão padrão de água a partir do BSW.
q_w_sc = q_o_sc * BSW / (1.0 - BSW)

# Soma óleo e água para obter a vazão padrão total de líquido.
q_liq_sc = q_o_sc + q_w_sc


RGO_para_Pb = RGL                    # sm3 gás / sm3 óleo, usado como Rs_b
q_g_sc_total = RGO_para_Pb * q_o_sc  # sm3/s de gás padrão total associado ao óleo
RGO_total = q_g_sc_total / q_o_sc    # fica igual a RGO_para_Pb


# 4) GEOMETRIA DOS TRECHOS

# Trecho 1: reservatório -> ANM
# Calcula o comprimento real do trecho do poço pelo desnível e ângulo.
L_poco = (prof_res - prof_ANM) / np.sin(np.deg2rad(theta_poco))

# Trecho 2: ANM -> manifold, seguindo a imagem
# Linha: Calcula o desnível vertical entre ANM e manifold.
delta_z_ANM_manifold = prof_ANM - prof_manifold

# Linha: Inicia uma chamada de função ou expressão quebrada em múltiplas linhas.
L_ANM_manifold = np.sqrt(
    # Linha 121: Executa esta linha como parte do cálculo numérico do modelo.
    dist_horizontal_ANM_manifold**2 + delta_z_ANM_manifold**2
# Linha: Fecha a chamada, lista ou dicionário iniciado nas linhas anteriores.
)

# Linha: Inicia uma chamada de função ou expressão quebrada em múltiplas linhas.
theta_ANM_manifold = np.rad2deg(
    # Linha 125: Executa esta linha como parte do cálculo numérico do modelo.
    np.arctan2(delta_z_ANM_manifold, dist_horizontal_ANM_manifold)
# Linha 126: Fecha a chamada, lista ou dicionário iniciado nas linhas anteriores.
)

# Trecho 3: manifold -> superfície
# Linha: Calcula o comprimento vertical do riser.
L_riser = prof_manifold - prof_superficie
# Linha : Define o ângulo do riser como vertical.
theta_riser = 90.0

# Linha : Soma os comprimentos dos três trechos.
L_total_geom = L_poco + L_ANM_manifold + L_riser

trechos = [
    # Linha 136: Inicia um dicionário com parâmetros ou resultados.
    {
        # Linha 137: Define uma chave ou texto dentro da estrutura de dados atual.
        "nome": "Trecho 1 - Reservatorio ate ANM",
        # Linha 138: Define uma chave ou texto dentro da estrutura de dados atual.
        "L": L_poco,
        # Linha 139: Define uma chave ou texto dentro da estrutura de dados atual.
        "theta": theta_poco,
        # Linha 140: Define uma chave ou texto dentro da estrutura de dados atual.
        "z_i": prof_res,
        # Linha 141: Define uma chave ou texto dentro da estrutura de dados atual.
        "z_f": prof_ANM,
        # Linha 142: Define uma chave ou texto dentro da estrutura de dados atual.
        "TEC": TEC_poco
    # Linha 143: Fecha a estrutura de dados aberta anteriormente.
    },
    # Linha 144: Inicia um dicionário com parâmetros ou resultados.
    {
        # Linha 145: Define uma chave ou texto dentro da estrutura de dados atual.
        "nome": "Trecho 2 - ANM ate manifold",
        # Linha 146: Define uma chave ou texto dentro da estrutura de dados atual.
        "L": L_ANM_manifold,
        # Linha 147: Define uma chave ou texto dentro da estrutura de dados atual.
        "theta": theta_ANM_manifold,
        # Linha 148: Define uma chave ou texto dentro da estrutura de dados atual.
        "z_i": prof_ANM,
        # Linha 149: Define uma chave ou texto dentro da estrutura de dados atual.
        "z_f": prof_manifold,
        # Linha 150: Define uma chave ou texto dentro da estrutura de dados atual.
        "TEC": TEC_mar
    # Fecha a estrutura de dados aberta anteriormente.
    },
    # Inicia um dicionário com parâmetros ou resultados.
    {
        # Linha: Define uma chave ou texto dentro da estrutura de dados atual.
        "nome": "Trecho 3 - Riser ate superficie",
        # Linha: Define uma chave ou texto dentro da estrutura de dados atual.
        "L": L_riser,
        # Linha: Define uma chave ou texto dentro da estrutura de dados atual.
        "theta": theta_riser,
        # Linha: Define uma chave ou texto dentro da estrutura de dados atual.
        "z_i": prof_manifold,
        # Linha: Define uma chave ou texto dentro da estrutura de dados atual.
        "z_f": prof_superficie,
        # Linha: Define uma chave ou texto dentro da estrutura de dados atual.
        "TEC": TEC_mar
    # Linha  Fecha a estrutura de dados aberta anteriormente.
    }
# Linha: Fecha a estrutura de dados aberta anteriormente.
]


# 5) FUNÇÕES AUXILIARES

# Linha: Define a função que converte pressão de bar para psi.
def bar_to_psi(P_bar):
    # Linha : Retorna o resultado calculado pela função.
    return P_bar * psi_por_bar

# °C - °F
# Linha  Define a função que converte temperatura de °C para °F.
def c_to_f(T_C):
    # Linha 172: Retorna o resultado calculado pela função.
    return T_C * 9.0 / 5.0 + 32.0

# °F - °R
# Linha : Define a função que converte temperatura de °F para °R.
def f_to_r(T_F):
    # Linha : Retorna o resultado calculado pela função.
    return T_F + 459.67

#do
# Linha: Define a função que calcula a gravidade específica do óleo a partir do API.
def sg_oleo(API):
    # Linha : Retorna o resultado calculado pela função.
    return 141.5 / (API + 131.5)

# Temperaturas
# Linha : Define a função que calcula a temperatura externa em função da profundidade.
def temperatura_externa(z):
    # z é profundidade positiva para baixo.

    # Linha : Avalia uma condição para decidir qual bloco de cálculo será executado.
    if z >= prof_ANM:
        # Reservatório até ANM: 65 °C até 1 °C
        # Linha: Calcula a temperatura externa no ponto atual.
        T_ext = T_leito_C + (z - prof_ANM) * (T_res_C - T_leito_C) / (prof_res - prof_ANM)

    # Linha: Testa uma condição alternativa dentro da mesma decisão.
    elif z >= prof_manifold:
        # ANM até manifold: leito marinho constante
        # Linha: Calcula a temperatura externa no ponto atual.
        T_ext = T_leito_C

    # Linha : Executa este bloco quando as condições anteriores não forem atendidas.
    else:
        # Riser: 1 °C no manifold até 12 °C na superfície
        # Linha: Calcula a temperatura externa no ponto atual.
        T_ext = T_superficie_C - z * (T_superficie_C - T_leito_C) / prof_manifold

    # Linha: Retorna o resultado calculado pela função.
    return T_ext


# 6) PVT DO GÁS


# Linha: Define a função que calcula o fator de compressibilidade Z do gás.
def fator_z(Ppr, Tpr):
    Tpr = max(Tpr, 0.93)
    Ppr = max(Ppr, 1.0e-8)

    # Calcula o coeficiente A da correlação usada.
    A = 1.39 * np.sqrt(Tpr - 0.92) - 0.36 * Tpr - 0.101

    # Calcula o coeficiente B da correlação usada.
    B = ((0.62 - 0.23 * Tpr) * Ppr
         + ((0.066 / (Tpr - 0.86)) - 0.037) * Ppr**2
         + (0.32 * Ppr**6) / (10**(9 * (Tpr - 1.0))))

    # Calcula o coeficiente C da correlação usada.
    C = 0.132 - 0.32 * np.log10(Tpr)

    #  Calcula o expoente D da correlação do fator Z.
    D_z = 10**(0.3106 - 0.49 * Tpr + 0.1824 * Tpr**2)

    B = np.clip(B, -50, 50)

    # Calcula ou ajusta o fator de compressibilidade do gás.
    Z = A + (1.0 - A) / np.exp(B) + C * Ppr**D_z

    Z = np.clip(Z, 0.2, 2.0)

    return Z


# Linha: Define a função que calcula propriedades PVT do gás para uma pressão e temperatura.
def pvt_gas(P_bar, T_C):
    # Linha 229: Impõe pressão mínima para evitar divisão por zero ou extrapolação extrema.
    P_bar = max(P_bar, 0.05)

    # Linha Converte a pressão de bar para psi.
    P_psi = bar_to_psi(P_bar)
    # Linha: Converte a temperatura de °C para Kelvin.
    T_K = T_C + 273.15
    # Linha  Converte a temperatura para Rankine.
    T_R = f_to_r(c_to_f(T_C))

    # Propriedades pseudocríticas por gravidade específica do gás.
    # Documento: gás seco se dg < 0,75; gás úmido se dg >= 0,75.
    # Linha: Avalia uma condição para decidir qual bloco de cálculo será executado.
    if gamma_g < 0.75:
        # Linha: Calcula a pressão pseudocrítica do gás.
        P_pc = 677.0 + 15.0 * gamma_g - 37.5 * gamma_g**2       # psia
        # Linha: Calcula a temperatura pseudocrítica do gás.
        T_pc = 168.0 + 325.0 * gamma_g - 12.5 * gamma_g**2       # °R
    # Linha: Executa este bloco quando as condições anteriores não forem atendidas.
    else:
        # Linha 241: Calcula a pressão pseudocrítica do gás.
        P_pc = 706.0 - 51.7 * gamma_g - 11.1 * gamma_g**2        # psia
        # Linha 242: Calcula a temperatura pseudocrítica do gás.
        T_pc = 187.0 + 330.0 * gamma_g - 71.5 * gamma_g**2       # °R

    # Linha: Calcula a pressão pseudorreduzida.
    P_pr = P_psi / P_pc
    # Linha 245: Calcula a temperatura pseudorreduzida.
    T_pr = T_R / T_pc

    # Fator Z pela correlação de Brill e Beggs (1974), como no documento.
    # Linha: Calcula ou ajusta o fator de compressibilidade do gás.
    Z = fator_z(P_pr, T_pr)

    # Bg em m3/sm3: Bg = (Psc/Tsc) * (Z*T/P)
    # Linha: Calcula o fator volume-formação do gás em m³/sm³.
    Bg = Z * (T_K / T_sc_K) * (P_sc_Pa / (P_bar * Pa_por_bar))

    # Densidade do gás via equação de gás real.
    # Linha: Calcula a massa molar aparente do gás.
    M_g = gamma_g * 28.966e-3      # kg/mol
    # Linha: Calcula a densidade do gás real.
    rho_g = (P_bar * Pa_por_bar * M_g) / (Z * R * T_K)

    # Viscosidade do gás por Lee et al. (1966), conforme documento:
    # mu_g = 1e-4*K*exp[X*(rho_g/62.4)^Y], com rho_g em lb/ft3 e T em °R.
    # Linha: Calcula a massa molecular do gás na unidade usada por Lee et al.
    M_g_lb_lbmol = gamma_g * 28.966
    # Linha: Converte a densidade do gás para lb/ft³.
    rho_g_lbft3 = rho_g / lbft3_para_kgm3

    # Linha: Calcula o coeficiente K da viscosidade do gás.
    K = ((9.379 + 0.0160 * M_g_lb_lbmol) * T_R**1.5) / \
        (209.2 + 19.26 * M_g_lb_lbmol + T_R)

    # Linha: Calcula o coeficiente X da viscosidade do gás.
    X = 3.448 + 986.4 / T_R + 0.01009 * M_g_lb_lbmol
    # Linha: Calcula o expoente Y da viscosidade do gás.
    Y = 2.4 - 0.2 * X

    # Linha: Calcula a viscosidade do gás em cP.
    mu_g_cP = 1.0e-4 * K * np.exp(X * (rho_g_lbft3 / 62.4)**Y)
    # Linha: Converte a viscosidade do gás de cP para Pa.s.
    mu_g = mu_g_cP / 1000.0

    # Linha 271: Retorna o resultado calculado pela função.
    return Z, Bg, rho_g, mu_g


# 7) PVT DA ÁGUA COM SALINIDADE


# Linha: Define a função que calcula propriedades PVT da água com salinidade.
def pvt_agua(P_bar, T_C):
    # Linha : Impõe pressão mínima para evitar divisão por zero ou extrapolação extrema.
    P_bar = max(P_bar, 0.05)

    # Linha : Converte ou armazena a pressão na unidade exigida pela correlação.
    P = bar_to_psi(P_bar)
    # Linha : Converte ou armazena a temperatura na unidade exigida pela correlação.
    T = c_to_f(T_C)
    # Linha : Armazena a salinidade usada no cálculo da água.
    S = salinidade

    # Solubilidade do gás na água
    # Linha: Calcula o coeficiente A da correlação usada.
    A = 8.15839 - 0.0612265*T + 0.000191663*T**2 - 2.1654e-7*T**3

    # Linha: Calcula o coeficiente B da correlação usada.
    B = 0.0101021 - 7.44241e-5*T + 3.05553e-7*T**2 - 2.94883e-10*T**3

    # Linha: Calcula o coeficiente C da correlação usada.
    C = (-9.02505
         # Linha 290: Executa esta linha como parte do cálculo numérico do modelo.
         + 0.130237*T
         # Linha 291: Executa esta linha como parte do cálculo numérico do modelo.
         - 8.53425e-4*T**2
         # Linha 292: Executa esta linha como parte do cálculo numérico do modelo.
         + 2.34122e-6*T**3
         # Linha 293: Executa esta linha como parte do cálculo numérico do modelo.
         - 2.37049e-9*T**4) * 1.0e-7

    # Linha: Calcula a solubilidade do gás na água em SCF/STB.
    Rsw_scf_stb = (A + B*P + C*P**2)

    # Linha: Calcula a solubilidade do gás na água em SCF/STB.
    Rsw_scf_stb = Rsw_scf_stb * 10**(-0.0840655 * S * T**(-0.285854))

    # Linha: Converte a solubilidade do gás na água para sm³/sm³.
    Rsw = max(Rsw_scf_stb / SCF_STB, 0.0)

    # Fator volume-formação da água
    # Linha: Calcula a contribuição térmica para o fator volume-formação da água.
    dVt = (-0.010001
           # Linha 303: Executa esta linha como parte do cálculo numérico do modelo.
           + 1.33391e-4*T
           # Linha 304: Executa esta linha como parte do cálculo numérico do modelo.
           + 5.50654e-7*T**2)

    # Linha Calcula a contribuição da pressão para o fator volume-formação da água.
    dVp = (-1.95301e-9*P*T
           # Linha: Executa esta linha como parte do cálculo numérico do modelo.
           - 1.72834e-13*P**2*T
           # Linha: Executa esta linha como parte do cálculo numérico do modelo.
           - 3.58922e-7*P
           # Linha : Executa esta linha como parte do cálculo numérico do modelo.
           - 2.25341e-10*P**2)

    # Linha 311: Calcula o fator volume-formação da água.
    Bw = (1.0 + dVt) * (1.0 + dVp)

    # Densidade da água
    # Linha: Calcula a densidade da água em condição padrão na unidade da correlação.
    rho_sc = 62.368 + 0.438603*S + 0.00160074*S**2

    # Linha: Calcula a densidade da água em kg/m³.
    rho_w = (rho_sc / Bw) * lbft3_para_kgm3

    # Viscosidade da água
    # Linha: Calcula o coeficiente A da viscosidade da água.
    AA = 109.527 - 8.40564*S + 0.313314*S**2 + 0.00872213*S**3

    # Linha : Calcula o coeficiente B da viscosidade da água.
    BB = (-1.12166
          # Linha : Executa esta linha como parte do cálculo numérico do modelo.
          + 0.0263951*S
          # Linha : Executa esta linha como parte do cálculo numérico do modelo.
          - 0.000679461*S**2
          # Linha : Executa esta linha como parte do cálculo numérico do modelo.
          - 5.47119e-5*S**3
          # Linha: Executa esta linha como parte do cálculo numérico do modelo.
          + 1.55586e-6*S**4)

    # Linha : Calcula a viscosidade da água em cP.
    mu_w_cP = AA * T**BB

    # Linha : Calcula a viscosidade da água em cP.
    mu_w_cP = mu_w_cP * (0.994 + 4.0295e-5*P + 3.1062e-9*P**2)

    # Linha : Converte a viscosidade da água de cP para Pa.s.
    mu_w = mu_w_cP / 1000.0

    # Linha : Retorna o resultado calculado pela função.
    return Rsw, Bw, rho_w, mu_w



# 8) PVT DO ÓLEO


# Linha: Define a função que normaliza a gravidade específica do gás para Vasquez & Beggs.
def gamma_g_normalizado_vb():
    # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
    """Gravidade específica do gás normalizada para Vasquez & Beggs."""
    # Linha : Converte a temperatura do separador para °F.
    T_sep_F = c_to_f(T_sep_C)
    # Linha : Converte a pressão do separador para psi.
    P_sep_psi = bar_to_psi(P_sep_bar)
    # Linha : Retorna o resultado calculado pela função.
    return gamma_g * (1.0 + 5.912e-5 * API * T_sep_F * np.log10(P_sep_psi / 114.7))


# Linha : Define a função que calcula propriedades PVT do óleo.
def pvt_oleo(P_bar, T_C):
    # Linha : Impõe pressão mínima para evitar divisão por zero ou extrapolação extrema.
    P_bar = max(P_bar, 0.05)

    # Linha : Converte a pressão de bar para psi.
    P = bar_to_psi(P_bar)        # psia
    # Linha : Converte a temperatura para °F.
    T_F = c_to_f(T_C)            # °F

    
    # PRESSÃO DE BOLHA - CORREÇÃO PRINCIPAL
    
    Rsb = RGO_para_Pb * SCF_STB  # SCF/STB

    expo_standing = 0.0125 * API - 0.00091 * T_F
    Pb = 18.2 * (
        (Rsb / gamma_g)**(1.0 / 1.2048) * 10.0**(-expo_standing) - 1.4
    )
    Pb = max(Pb, 0.05 * psi_por_bar)

    # Razão gás dissolvido-óleo.
    # Abaixo da pressão de bolha, Rs varia com P; acima de Pb, Rs fica em Rsb.
    if P <= Pb:
        Rs_scf_stb = gamma_g * (
            (P / 18.2 + 1.4) * 10.0**expo_standing
        )**1.2048
    else:
        Rs_scf_stb = Rsb

    Rs_scf_stb = np.clip(Rs_scf_stb, 0.0, Rsb)

    # -------------------------------------------------------------------------
    # FATOR VOLUME-FORMAÇÃO DO ÓLEO
    # -------------------------------------------------------------------------

    if API <= 30.0:
        C1_Bo = 4.677e-4
        C2_Bo = 1.751e-5
        C3_Bo = -1.811e-8
    else:
        C1_Bo = 4.670e-4
        C2_Bo = 1.100e-5
        C3_Bo = 1.337e-9

    dgn = gamma_g_normalizado_vb()

    Bob_local = 1.0 + C1_Bo * Rs_scf_stb + (T_F - 60.0) * (API / dgn) * (
        C2_Bo + C3_Bo * Rs_scf_stb
    )

    Bob_bolha = 1.0 + C1_Bo * Rsb + (T_F - 60.0) * (API / dgn) * (
        C2_Bo + C3_Bo * Rsb
    )

    if P <= Pb:
        Bo = Bob_local
        Co = None
    else:
        # Compressibilidade empírica.
        Co = (-2266.0 + 4.15 * Rsb + 17.5 * T_F - 380.0 * dgn + 14.14 * API)
        Co = Co / (100000.0 * P)  # 1/psi
        Bo = Bob_bolha * np.exp(-Co * (P - Pb))

    
    # DENSIDADE DO ÓLEO
    
    gamma_o = sg_oleo(API)

    if P <= Pb:
        rho_o_lbft3 = (62.4 * gamma_o + 0.0136 * Rs_scf_stb * gamma_g) / Bo
    else:
        rho_ob_lbft3 = (62.4 * gamma_o + 0.0136 * Rsb * gamma_g) / Bob_bolha
        rho_o_lbft3 = rho_ob_lbft3 * np.exp(Co * (P - Pb))

    rho_o = rho_o_lbft3 * lbft3_para_kgm3

    
    # VISCOSIDADE DO ÓLEO - Beggs & Robinson
    
    A_dead = 10.0**(3.0324 - 0.02023 * API)
    mu_dead_cP = 10.0**(A_dead * max(T_F, 1.0)**(-1.163)) - 1.0

    def mu_saturado_beggs_robinson(Rs_local):
        a_mu = 10.715 * (Rs_local + 100.0)**(-0.515)
        b_mu = 5.44 * (Rs_local + 150.0)**(-0.338)
        return a_mu * mu_dead_cP**b_mu

    if P <= Pb:
        mu_o_cP = mu_saturado_beggs_robinson(Rs_scf_stb)
    else:
        mu_ob_cP = mu_saturado_beggs_robinson(Rsb)
        m = 2.6 * P**1.187 * np.exp(-11.513 - 8.98e-5 * P)
        mu_o_cP = mu_ob_cP * (P / Pb)**m

    Pb_bar = Pb / psi_por_bar
    Rs = Rs_scf_stb / SCF_STB
    mu_o = mu_o_cP / 1000.0

    return Pb_bar, Rs, Bo, rho_o, mu_o


# 9) PVT TOTAL

# Linha : Define a função que junta PVT de óleo, água e gás e calcula vazões in situ.
def pvt_total(P_bar, T_C):
    # Linha : Impõe pressão mínima para evitar divisão por zero ou extrapolação extrema.
    P_bar = max(P_bar, 0.05)

    # Linha : Calcula ou atualiza a variável `Rsw, Bw, rho_w, mu_w` usada no modelo.
    Rsw, Bw, rho_w, mu_w = pvt_agua(P_bar, T_C)

    # Linha  Calcula ou atualiza a variável `Z, Bg, rho_g, mu_g` usada no modelo.
    Z, Bg, rho_g, mu_g = pvt_gas(P_bar, T_C)

    # Linha : Calcula ou atualiza a variável `Pb, Rs, Bo, rho_o, mu_o` usada no modelo.
    Pb, Rs, Bo, rho_o, mu_o = pvt_oleo(P_bar, T_C)

    
    q_g_livre_sc = q_o_sc * max(RGO_para_Pb - Rs, 0.0)

    # Vazões in situ
    # Linha : Calcula a vazão in situ de óleo.
    q_o = q_o_sc * Bo
    # Linha : Calcula a vazão in situ de água.
    q_w = q_w_sc * Bw
    # Linha : Calcula a vazão in situ de gás livre.
    q_g = q_g_livre_sc * Bg

    # Linha : Retorna o resultado calculado pela função.
    return {
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "Rsw": Rsw,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "Bw": Bw,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "rho_w": rho_w,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "mu_w": mu_w,

        # Linha: Define uma chave ou texto dentro da estrutura de dados atual.
        "Z": Z,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "Bg": Bg,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "rho_g": rho_g,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "mu_g": mu_g,

        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "Pb": Pb,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "Rs": Rs,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "Bo": Bo,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "rho_o": rho_o,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "mu_o": mu_o,

        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "q_o": q_o,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "q_w": q_w,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "q_g": q_g,
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "q_g_livre_sc": q_g_livre_sc
    # Linha 486: Fecha a estrutura de dados aberta anteriormente.
    }



# 10) BEGGS & BRILL - PADRÃO DE ESCOAMENTO


# Linha : Define a função que classifica o padrão de escoamento por Beggs & Brill.
def classificar_escoamento(lambda_l, Fr):
    # Linha 494: Calcula a fração líquida sem escorregamento.
    lambda_l = max(lambda_l, 1.0e-8)
    # Linha 495: Calcula o número de Froude da mistura.
    Fr = max(Fr, 1.0e-8)

    # Linha : Calcula o limite L1 do mapa de Beggs & Brill.
    L1 = 316.0 * lambda_l**0.302
    # Linha : Calcula o limite L2 do mapa de Beggs & Brill.
    L2 = 0.0009252 * lambda_l**(-2.4684)
    # Linha : Calcula o limite L3 do mapa de Beggs & Brill.
    L3 = 0.10 * lambda_l**(-1.4516)
    # Linha : Calcula o limite L4 do mapa de Beggs & Brill.
    L4 = 0.50 * lambda_l**(-6.738)

    # Linha : Avalia uma condição para decidir qual bloco de cálculo será executado.
    if ((lambda_l < 0.01 and Fr < L1) or
        # Linha 503: Calcula ou atualiza a variável `(lambda_l >` usada no modelo.
        (lambda_l >= 0.01 and Fr < L2)):

        # Linha : Define o padrão de escoamento classificado.
        padrao = "Segregado"

    # Linha : Testa uma condição alternativa dentro da mesma decisão.
    elif lambda_l >= 0.01 and L2 <= Fr <= L3:

        # Linha : Define o padrão de escoamento classificado.
        padrao = "Transicao"

    # Linha : Testa uma condição alternativa dentro da mesma decisão.
    elif ((0.01 <= lambda_l < 0.4 and L3 < Fr <= L1) or
          # Linha : Calcula ou atualiza a variável `(lambda_l >` usada no modelo.
          (lambda_l >= 0.4 and L3 < Fr <= L4)):

        # Linha : Define o padrão de escoamento classificado.
        padrao = "Intermitente"

    # Linha : Executa este bloco quando as condições anteriores não forem atendidas.
    else:

        # Linha : Define o padrão de escoamento classificado.
        padrao = "Distribuido"

    # Linha : Retorna o resultado calculado pela função.
    return padrao, L1, L2, L3, L4



# 11) BEGGS & BRILL - HOLD-UP

# Linha : Define a função que calcula o hold-up líquido horizontal.
def holdup_horizontal(lambda_l, Fr, padrao):
    # Linha : Calcula a fração líquida sem escorregamento.
    lambda_l = max(lambda_l, 1.0e-8)
    # Linha : Calcula o número de Froude da mistura.
    Fr = max(Fr, 1.0e-8)

    # Linha : Avalia uma condição para decidir qual bloco de cálculo será executado.
    if padrao == "Segregado":
        # Linha : Define constante a do hold-up horizontal.
        a = 0.98
        # Linha : Define constante b do hold-up horizontal.
        b = 0.4846
        # Linha : Define constante c do hold-up horizontal.
        c = 0.0868

    # Linha : Testa uma condição alternativa dentro da mesma decisão.
    elif padrao == "Intermitente":
        # Linha : Define constante a do hold-up horizontal.
        a = 0.845
        # Linha : Define constante b do hold-up horizontal.
        b = 0.5351
        # Linha : Define constante c do hold-up horizontal.
        c = 0.0173

    # Linha 541: Testa uma condição alternativa dentro da mesma decisão.
    elif padrao == "Distribuido":
        # Linha : Define constante a do hold-up horizontal.
        a = 1.065
        # Linha : Define constante b do hold-up horizontal.
        b = 0.5824
        # Linha : Define constante c do hold-up horizontal.
        c = 0.0609

    # Linha 546: Executa este bloco quando as condições anteriores não forem atendidas.
    else:
        # Linha: Calcula ou atualiza a variável `_, L1, L2, L3, L4` usada no modelo.
        _, L1, L2, L3, L4 = classificar_escoamento(lambda_l, Fr)

        # Linha : Calcula o peso de interpolação na região de transição.
        A_trans = (L3 - Fr) / (L3 - L2)

        # Linha : Calcula o hold-up do regime segregado para interpolação.
        H_seg = holdup_horizontal(lambda_l, Fr, "Segregado")
        # Linha 552: Calcula o hold-up do regime intermitente para interpolação.
        H_int = holdup_horizontal(lambda_l, Fr, "Intermitente")

        # Linha : Calcula o hold-up líquido horizontal sem correção angular.
        H_L0 = A_trans * H_seg + (1.0 - A_trans) * H_int

        # Linha : Retorna o resultado calculado pela função.
        return max(H_L0, lambda_l)

    # Linha : Calcula o hold-up líquido horizontal sem correção angular.
    H_L0 = a * lambda_l**b / Fr**c

    # Linha : Calcula o hold-up líquido horizontal sem correção angular.
    H_L0 = max(H_L0, lambda_l)

    # Linha : Retorna o resultado calculado pela função.
    return H_L0


# Linha : Define a função que corrige o hold-up pela inclinação do trecho.
def holdup_corrigido(lambda_l, Fr, Vel_l, rho_l, lambda_w, theta, padrao):
    # Linha 566: Calcula o hold-up líquido horizontal sem correção angular.
    H_L0 = holdup_horizontal(lambda_l, Fr, padrao)

    # Linha : Avalia uma condição para decidir qual bloco de cálculo será executado.
    if padrao == "Distribuido":
        # Linha : Calcula o coeficiente C da correlação usada.
        C = 0.0

    # Linha : Executa este bloco quando as condições anteriores não forem atendidas.
    else:
        # Linha : Calcula a tensão interfacial efetiva líquido-gás.
        sigma_lg = (1.0 - lambda_w) * sigma_og + lambda_w * sigma_wg
        # Linha : Calcula a tensão interfacial efetiva líquido-gás.
        sigma_lg = max(sigma_lg, 1.0e-12)

        # Linha : Calcula o número de velocidade líquida usado na correção angular.
        N_lv = Vel_l * (rho_l / (g * sigma_lg))**0.25

        # Tabela do documento para correção de inclinação:
        # Segregado/intermitente ascendente; todos descendente.
        # Linha : Avalia uma condição para decidir qual bloco de cálculo será executado.
        if theta < 0.0:
            # Linha : Define constante d da correção de inclinação.
            d = 4.70
            # Linha : Define expoente e da correção de inclinação.
            e_exp = -0.3692
            # Linha : Define expoente f da correção de inclinação.
            f_exp = 0.1244
            # Linha : Define expoente g da correção de inclinação.
            g_exp = -0.5056
        # Linha 584: Testa uma condição alternativa dentro da mesma decisão.
        elif padrao == "Segregado":
            # Linha : Define constante d da correção de inclinação.
            d = 0.011
            # Linha : Define expoente e da correção de inclinação.
            e_exp = -3.768
            # Linha : Define expoente f da correção de inclinação.
            f_exp = 3.539
            # Linha : Define expoente g da correção de inclinação.
            g_exp = -1.614
        # Linha : executa este bloco quando as condições anteriores não forem atendidas.
        else:
            # Linha : Define constante d da correção de inclinação.
            d = 2.96
            # Linha : Define expoente e da correção de inclinação.
            e_exp = 0.305
            # Linha : Define expoente f da correção de inclinação.
            f_exp = -0.4473
            # Linha : Define expoente g da correção de inclinação.
            g_exp = 0.0978

        # Linha : Monta o argumento do logaritmo da correção de inclinação.
        argumento = d * lambda_l**e_exp * N_lv**f_exp * Fr**g_exp
        # Linha : Calcula o coeficiente C da correlação usada.
        C = (1.0 - lambda_l) * np.log(max(argumento, 1.0e-12))
        # Linha : Calcula o coeficiente C da correlação usada.
        C = max(C, 0.0)

    # Linha : Converte o ângulo do trecho para radianos.
    theta_rad = np.deg2rad(theta)

    # Linha : Inicia uma chamada de função ou expressão quebrada em múltiplas linhas.
    psi = 1.0 + C * (
        # Linha : Executa esta linha como parte do cálculo numérico do modelo.
        np.sin(1.8 * theta_rad) -
        # Linha : Executa esta linha como parte do cálculo numérico do modelo.
        0.333 * np.sin(1.8 * theta_rad)**3
    # Linha : Fecha a chamada, lista ou dicionário iniciado nas linhas anteriores.
    )

    # Linha : Calcula ou ajusta o hold-up líquido corrigido.
    H_L = H_L0 * psi
    # Linha : Limita o valor calculado dentro de uma faixa física/numérica segura.
    H_L = np.clip(H_L, lambda_l, 1.0)

    # Linha : Retorna o resultado calculado pela função.
    return H_L, H_L0, psi


# 12) FATOR DE ATRITO BIFÁSICO


# Linha : Define a função que calcula o fator s usado na correção do atrito bifásico.
def calcular_s(y):
    # Linha : Avalia uma condição para decidir qual bloco de cálculo será executado.
    if 1.0 < y < 1.2:
        # Linha : Calcula a correção logarítmica do fator de atrito bifásico.
        s = np.log(2.2 * y - 1.2)

    # Linha 619: Executa este bloco quando as condições anteriores não forem atendidas.
    else:
        # Linha : Calcula o logaritmo natural do parâmetro y.
        ln_y = np.log(max(y, 1.0e-12))

        # Linha : Inicia uma chamada de função ou expressão quebrada em múltiplas linhas.
        den = (
            # Linha : Executa esta linha como parte do cálculo numérico do modelo.
            -0.0523 +
            # Linha : Executa esta linha como parte do cálculo numérico do modelo.
            3.182 * ln_y -
            # Linha : Executa esta linha como parte do cálculo numérico do modelo.
            0.8725 * ln_y**2 +
            # Linha : Executa esta linha como parte do cálculo numérico do modelo.
            0.01853 * ln_y**4
        # Linha : Fecha a chamada, lista ou dicionário iniciado nas linhas anteriores.
        )

        # Linha : Avalia uma condição para decidir qual bloco de cálculo será executado.
        if abs(den) < 1.0e-12:
            # Linha : Calcula a correção logarítmica do fator de atrito bifásico.
            s = 0.0
        # Linha 631: Executa este bloco quando as condições anteriores não forem atendidas.
        else:
            # Linha : Calcula a correção logarítmica do fator de atrito bifásico.
            s = ln_y / den

    # Linha 634: Retorna o resultado calculado pela função.
    return s



# 13) GRADIENTE DE PRESSÃO - BEGGS & BRILL


# Linha : Define a função principal do gradiente de pressão pelo método Beggs & Brill.
def beggs_brill(P_bar, T_C, theta):
    """Calcula o gradiente de pressão.

    Observação importante:
    Beggs & Brill é aplicado somente quando existe escoamento bifásico
    gás-líquido, isto é, 0 < lambda_l < 1. Quando não há gás livre
    no trecho, o escoamento é tratado como monofásico líquido e o
    hold-up líquido resulta naturalmente igual a 1.
    """
    # Linha : Impõe pressão mínima para o cálculo.
    P_calc = max(P_bar, 0.05)

    # Linha : Calcula todas as propriedades PVT no ponto atual.
    pvt = pvt_total(P_calc, T_C)

    # Linha : Calcula a vazão in situ de óleo.
    q_o = pvt["q_o"]
    # Linha : Calcula a vazão in situ de água.
    q_w = pvt["q_w"]
    # Linha : Calcula a vazão in situ de gás livre.
    q_g = pvt["q_g"]

    # Linha : Soma óleo e água para obter a vazão líquida local.
    q_l = q_o + q_w
    # Linha : Soma líquido e gás para obter a vazão total local.
    q_total = q_l + q_g

    # Linha : Calcula a velocidade superficial do líquido.
    Vel_l = q_l / Area
    # Linha : Calcula a velocidade superficial do gás.
    Vel_g = q_g / Area
    # Linha : Calcula a velocidade superficial da mistura.
    Vel_mist = Vel_l + Vel_g

    # Linha : Calcula a fração líquida sem escorregamento.
    lambda_l = q_l / max(q_total, 1.0e-30)
    # Linha : Calcula a fração de água dentro da fase líquida.
    lambda_w = q_w / max(q_l, 1.0e-30)

    # Linha : Calcula a densidade média da fase líquida.
    rho_l = pvt["rho_o"] * (1.0 - lambda_w) + pvt["rho_w"] * lambda_w
    # Linha : Calcula a viscosidade média da fase líquida.
    mu_l = pvt["mu_o"] * (1.0 - lambda_w) + pvt["mu_w"] * lambda_w

    def fator_atrito_normalizado(Re):
        """Fator de atrito usado tanto no caso monofásico quanto no bifásico."""
        Re = max(Re, 1.0)
        if Re < 2100.0:
            return 64.0 / Re
        return 0.0055 * (
            1.0 + (2.0e4 * (rugosidade / D) + 1.0e6 / Re)**(1.0 / 3.0)
        )


    # CASO MONOFÁSICO LÍQUIDO
    

    # Sem gás livre, lambda_l = 1
    if q_g <= 1.0e-18 or lambda_l >= 1.0 - 1.0e-12:
        lambda_l = 1.0
        Vel_g = 0.0
        Vel_mist = Vel_l

        rho_NS = rho_l
        mu_NS = mu_l
        rho_slip = rho_l

        Fr = Vel_mist**2 / (g * D)
        Re_NS = rho_l * Vel_l * D / max(mu_l, 1.0e-30)
        f_n = fator_atrito_normalizado(Re_NS)
        f_tp = f_n

        H_L = 1.0
        H_L0 = 1.0
        psi = 1.0
        padrao = "Monofasico liquido"

        dpdl_fric = f_n * rho_l * Vel_l**2 / (2.0 * D)
        dpdl_grav = rho_l * g * np.sin(np.deg2rad(theta))
        dpdl_acel = 0.0
        Ek = 0.0
        dpdl_total = dpdl_fric + dpdl_grav

    
    # CASO BIFÁSICO GÁS-LÍQUIDO: aplica Beggs & Brill
    
    else:
        # Linha : Calcula a densidade sem escorregamento da mistura.
        rho_NS = rho_l * lambda_l + pvt["rho_g"] * (1.0 - lambda_l)
        # Linha 664: Calcula a viscosidade sem escorregamento da mistura.
        mu_NS = mu_l * lambda_l + pvt["mu_g"] * (1.0 - lambda_l)

        # Linha : Calcula o número de Froude da mistura.
        Fr = Vel_mist**2 / (g * D)

        # Linha : Calcula o padrão de escoamento por Beggs & Brill.
        padrao, L1, L2, L3, L4 = classificar_escoamento(lambda_l, Fr)

        # Linha : Calcula o hold-up líquido corrigido pela inclinação.
        H_L, H_L0, psi = holdup_corrigido(
            lambda_l,
            Fr,
            Vel_l,
            rho_l,
            lambda_w,
            theta,
            padrao
        )

        # Linha : Calcula a densidade da mistura com escorregamento.
        rho_slip = rho_l * H_L + pvt["rho_g"] * (1.0 - H_L)

        # Linha : Calcula o número de Reynolds sem escorregamento.
        Re_NS = rho_NS * Vel_mist * D / max(mu_NS, 1.0e-30)
        f_n = fator_atrito_normalizado(Re_NS)

        # Linha : Calcula o parâmetro y usado na correção de atrito bifásico.
        y = lambda_l / max(H_L**2, 1.0e-30)

        # Linha : Calcula a correção logarítmica do fator de atrito bifásico.
        s = calcular_s(y)

        # Linha : Calcula o fator de atrito bifásico.
        f_tp = f_n * np.exp(s)

        # Linha : Calcula o gradiente de pressão por fricção.
        dpdl_fric = f_tp * rho_NS * Vel_mist**2 / (2.0 * D)

        # Linha : Calcula o gradiente de pressão gravitacional.
        dpdl_grav = rho_slip * g * np.sin(np.deg2rad(theta))

        # Linha : Calcula o termo cinético/aceleração do modelo.
        Ek = rho_slip * Vel_mist * Vel_g / (P_calc * Pa_por_bar)

        # Linha : Limita o termo cinético para evitar singularidade numérica.
        Ek_usado = min(Ek, 0.95)

        # Linha : Calcula o gradiente total de pressão.
        dpdl_total = (dpdl_fric + dpdl_grav) / (1.0 - Ek_usado)

        # Linha : Calcula a parcela de aceleração por diferença.
        dpdl_acel = dpdl_total - dpdl_fric - dpdl_grav

    # Linha : Retorna o resultado calculado pela função.
    return {
        "dpdl_total": dpdl_total,
        "dpdl_fric": dpdl_fric,
        "dpdl_grav": dpdl_grav,
        "dpdl_acel": dpdl_acel,
        "Ek": Ek,

        "Re_NS": Re_NS,
        "f_n": f_n,
        "f_tp": f_tp,
        "Fr": Fr,

        "H_L": H_L,
        "H_L0": H_L0,
        "psi": psi,
        "lambda_l": lambda_l,
        "lambda_w": lambda_w,
        "padrao": padrao,

        "Bo": pvt["Bo"],
        "Bw": pvt["Bw"],
        "Bg": pvt["Bg"],
        "Rs": pvt["Rs"],
        "Rsw": pvt["Rsw"],
        "Z": pvt["Z"],
        "Pb": pvt["Pb"],

        "rho_o": pvt["rho_o"],
        "rho_w": pvt["rho_w"],
        "rho_g": pvt["rho_g"],
        "rho_l": rho_l,
        "rho_NS": rho_NS,
        "rho_mist": rho_slip,

        "mu_o": pvt["mu_o"],
        "mu_w": pvt["mu_w"],
        "mu_g": pvt["mu_g"],
        "mu_l": mu_l,
        "mu_mist": mu_NS,

        "Vel_l": Vel_l,
        "Vel_g": Vel_g,
        "Vel_mist": Vel_mist,

        "q_o": q_o,
        "q_w": q_w,
        "q_g": q_g
    }


# 14) SIMULAÇÃO COM GANHO DE PRESSÃO INICIAL

# ARMAZENAMENTO DE DADOS
# Linha : Define a função que simula todo o escoamento ao longo dos trechos.
def simular(deltaP_bomba_bar):
    # Linha : Cria o dicionário que armazenará todos os perfis calculados.
    dados = {
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "L": [], "z": [], "trecho": [],
        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "P": [], "T": [], "T_ext": [],

        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "dpdl_total": [], "dpdl_fric": [], "dpdl_grav": [], "dpdl_acel": [], "Ek": [],

        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "Re_NS": [], "f_n": [], "f_tp": [], "Fr": [],

        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "H_L": [], "H_L0": [], "psi": [], "lambda_l": [], "lambda_w": [], "padrao": [],

        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "Bo": [], "Bw": [], "Bg": [], "Rs": [], "Rsw": [], "Z": [], "Pb": [],

        # Linha  Define uma chave ou texto dentro da estrutura de dados atual.
        "rho_o": [], "rho_w": [], "rho_g": [], "rho_l": [], "rho_NS": [], "rho_mist": [],

        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "mu_o": [], "mu_w": [], "mu_g": [], "mu_l": [], "mu_mist": [],

        # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
        "Vel_l": [], "Vel_g": [], "Vel_mist": []
    # Linha : Fecha a estrutura de dados aberta anteriormente.
    }

    # Linha: Cria o dicionário com índices dos pontos principais dos trechos.
    pontos_importantes = {}

    # Linha : Converte ou armazena a pressão na unidade exigida pela correlação.
    P = P_res_bar + deltaP_bomba_bar
    # Linha : Converte ou armazena a temperatura na unidade exigida pela correlação.
    T = T_res_C
    # Linha : Inicializa ou atualiza o comprimento acumulado.
    L_acum = 0.0

    # Linha : Define uma função interna para salvar as variáveis calculadas em cada ponto.
    def salvar_estado(numero_trecho, P, T, L, z, theta):
        # Linha : Executa o cálculo local de Beggs & Brill.
        calc = beggs_brill(P, T, theta)

        # Linha : Obtém o índice atual do ponto salvo.
        indice = len(dados["L"])

        # Linha : Adiciona o valor calculado à lista correspondente de resultados.
        dados["L"].append(L)
        # Linha : Adiciona o valor calculado à lista correspondente de resultados.
        dados["z"].append(z)
        # Linha : Adiciona o valor calculado à lista correspondente de resultados.
        dados["trecho"].append(numero_trecho)

        # Linha : Adiciona o valor calculado à lista correspondente de resultados.
        dados["P"].append(P)
        # Linha : Adiciona o valor calculado à lista correspondente de resultados.
        dados["T"].append(T)
        # Linha : Adiciona o valor calculado à lista correspondente de resultados.
        dados["T_ext"].append(temperatura_externa(z))

        # Linha : Inicia um laço para repetir o cálculo sobre os elementos definidos.
        for chave in [
            # Linha 804: Define uma chave ou texto dentro da estrutura de dados atual.
            "dpdl_total", "dpdl_fric", "dpdl_grav", "dpdl_acel", "Ek",
            # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
            "Re_NS", "f_n", "f_tp", "Fr",
            # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
            "H_L", "H_L0", "psi", "lambda_l", "lambda_w",
            # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
            "Bo", "Bw", "Bg", "Rs", "Rsw", "Z", "Pb",
            # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
            "rho_o", "rho_w", "rho_g", "rho_l", "rho_NS", "rho_mist",
            # Linha  Define uma chave ou texto dentro da estrutura de dados atual.
            "mu_o", "mu_w", "mu_g", "mu_l", "mu_mist",
            # Linha : Define uma chave ou texto dentro da estrutura de dados atual.
            "Vel_l", "Vel_g", "Vel_mist"
        # Linha : Fecha a chamada, lista ou dicionário iniciado nas linhas anteriores.
        ]:
            # Linha : Adiciona o valor calculado à lista correspondente de resultados.
            dados[chave].append(calc[chave])

        # Linha : Adiciona o valor calculado à lista correspondente de resultados.
        dados["padrao"].append(calc["padrao"])

        # Linha : Retorna o resultado calculado pela função.
        return indice

    # Linha : Inicia um laço para repetir o cálculo sobre os elementos definidos.
    for numero_trecho, trecho in enumerate(trechos, start=1):

        # Linha : Inicia uma chamada de função ou expressão quebrada em múltiplas linhas.
        pontos_importantes[f"inicio_trecho_{numero_trecho}"] = salvar_estado(
            # Linha 821: Executa esta linha como parte do cálculo numérico do modelo.
            numero_trecho, P, T, L_acum, trecho["z_i"], trecho["theta"]
        # Linha : Fecha a chamada, lista ou dicionário iniciado nas linhas anteriores.
        )

        # Linha : Define o número de passos de cálculo dentro do trecho.
        N = max(1, int(np.ceil(trecho["L"] / dL_max)))
        # Linha : Calcula o tamanho do passo de comprimento dentro do trecho.
        dL = trecho["L"] / N

        # Linha : Inicia um laço para repetir o cálculo sobre os elementos definidos.
        for i in range(N):

            # Linha : Calcula a fração percorrida dentro do trecho.
            frac = i / N

            # Linha : Calcula a profundidade no início do passo atual.
            z_atual = trecho["z_i"] + frac * (trecho["z_f"] - trecho["z_i"])

            # Linha : Calcula a temperatura externa no ponto atual.
            T_ext = temperatura_externa(z_atual)

            # Linha  Executa o cálculo local de Beggs & Brill.
            calc = beggs_brill(P, T, trecho["theta"])

            # Atualização da pressão
            # Linha : Converte o gradiente de pressão local em queda de pressão no passo.
            dP_bar = calc["dpdl_total"] * dL / Pa_por_bar
            # Linha : Converte ou armazena a pressão na unidade exigida pela correlação.
            P = P - dP_bar

            # Fração e profundidade no final do passo.
            frac_novo = (i + 1) / N
            z_novo = trecho["z_i"] + frac_novo * (trecho["z_f"] - trecho["z_i"])

            # Temperatura externa média no passo.
            T_ext_novo = temperatura_externa(z_novo)
            T_ext_medio = 0.5 * (T_ext + T_ext_novo)

            # Vazoes massicas locais.
            m_dot_o = calc["q_o"] * calc["rho_o"]
            m_dot_w = calc["q_w"] * calc["rho_w"]
            m_dot_g = calc["q_g"] * calc["rho_g"]

            # Vazao massica total e calor especifico medio ponderado por massa.
            m_dot_total = max(m_dot_o + m_dot_w + m_dot_g, 1.0e-12)
            Cp_mist = (
                m_dot_o * Cp_oleo +
                m_dot_w * Cp_agua +
                m_dot_g * Cp_gas
            ) / m_dot_total

            # TEC linear.
            TEC_linear = max(trecho["TEC"], 1.0e-12)

            theta_rad = np.deg2rad(trecho["theta"])
            K_temp = TEC_linear / (m_dot_total * Cp_mist)
            A_grav = m_dot_total * g * np.sin(theta_rad) / TEC_linear

            # Atualizacao analitica.
            T = T_ext_medio - A_grav + (T - T_ext_medio + A_grav) * np.exp(-K_temp * dL)

            # Atualiza comprimento acumulado.
            L_acum = L_acum + dL

            # Linha : Executa esta linha como parte do cálculo numérico do modelo.
            salvar_estado(numero_trecho, P, T, L_acum, z_novo, trecho["theta"])

        # Linha : Calcula ou atualiza a variável `pontos_importantes[f"fim_trecho_{numero_trecho}"]` usada no modelo.
        pontos_importantes[f"fim_trecho_{numero_trecho}"] = len(dados["L"]) - 1

    # Linha : Inicia um laço para repetir o cálculo sobre os elementos definidos.
    for chave in dados:
        # Linha : Avalia uma condição para decidir qual bloco de cálculo será executado.
        if chave == "padrao":
            # Linha : Converte a lista de resultados em array NumPy para facilitar pós-processamento e gráficos.
            dados[chave] = np.array(dados[chave], dtype=object)
        # Linha 871: Executa este bloco quando as condições anteriores não forem atendidas.
        else:
            # Linha : Converte a lista de resultados em array NumPy para facilitar pós-processamento e gráficos.
            dados[chave] = np.array(dados[chave], dtype=float)

    # Linha : Retorna o resultado calculado pela função.
    return dados, pontos_importantes


# =============================================================================
# 15) CÁLCULO DO DELTAP DA BOMBA E DA VÁLVULA DE CHOKE
# =============================================================================

# Linha: Define função auxiliar para obter a pressão final para um dado ganho de bomba.
def pressao_final(deltaP_bomba_bar):
    res_temp, pontos_temp = simular(deltaP_bomba_bar)
    return res_temp["P"][-1]


def calcular_bomba_e_choke():
    """Calcula o ganho de bomba e a queda necessária na válvula de choke.

    Lógica física usada:
    - Se a pressão natural no separador/superfície já for maior que a pressão-alvo,
      não há necessidade de bomba. O excesso de pressão deve ser dissipado na válvula
      de choke.
    - Se a pressão natural ficar abaixo da pressão-alvo, calcula-se o menor ganho de
      bomba que permite chegar ao final do trecho com a pressão-alvo.
    """
    P_sem_bomba = pressao_final(0.0)

    if P_sem_bomba >= P_atm_bar:
        deltaP_bomba_local = 0.0
        resultado_local, pontos_local = simular(deltaP_bomba_local)
        P_final_local = resultado_local["P"][-1]
        deltaP_choke_local = P_final_local - P_atm_bar
        return deltaP_bomba_local, deltaP_choke_local, P_sem_bomba, resultado_local, pontos_local

    baixo = 0.0
    alto = 100.0

    while pressao_final(alto) < P_atm_bar:
        alto = alto * 2.0

        if alto > 100000.0:
            raise RuntimeError("DeltaP da bomba muito alto. Verifique diametro, vazao ou modelo PVT.")

    for i in range(80):
        meio = 0.5 * (baixo + alto)

        if pressao_final(meio) >= P_atm_bar:
            alto = meio
        else:
            baixo = meio

    deltaP_bomba_local = alto
    resultado_local, pontos_local = simular(deltaP_bomba_local)
    P_final_local = resultado_local["P"][-1]

    # Se por arredondamento a pressão ficar levemente acima da atmosférica,
    # esse pequeno excesso também é atribuído ao choke.
    deltaP_choke_local = max(P_final_local - P_atm_bar, 0.0)

    return deltaP_bomba_local, deltaP_choke_local, P_sem_bomba, resultado_local, pontos_local


def localizar_cruzamento_pressao_bolha(resultado):
    """Localiza onde a pressão do escoamento cruza a pressão de bolha.

    Retorna um dicionário com o comprimento acumulado interpolado. O cruzamento
    é feito com P(L) - Pb(L), pois Pb pode variar levemente com a temperatura.
    """
    L = resultado["L"]
    P = resultado["P"]
    Pb = resultado["Pb"]
    diferenca = P - Pb

    for i in range(1, len(L)):
        d0 = diferenca[i - 1]
        d1 = diferenca[i]

        if d0 == 0.0:
            return {
                "existe": True,
                "indice": i - 1,
                "L": L[i - 1],
                "P": P[i - 1],
                "Pb": Pb[i - 1],
                "z": resultado["z"][i - 1],
                "trecho": resultado["trecho"][i - 1]
            }

        if d0 * d1 < 0.0:
            frac = abs(d0) / (abs(d0) + abs(d1))
            L_cruz = L[i - 1] + frac * (L[i] - L[i - 1])
            P_cruz = P[i - 1] + frac * (P[i] - P[i - 1])
            Pb_cruz = Pb[i - 1] + frac * (Pb[i] - Pb[i - 1])
            z_cruz = resultado["z"][i - 1] + frac * (resultado["z"][i] - resultado["z"][i - 1])
            trecho_cruz = resultado["trecho"][i]

            return {
                "existe": True,
                "indice": i,
                "L": L_cruz,
                "P": P_cruz,
                "Pb": Pb_cruz,
                "z": z_cruz,
                "trecho": trecho_cruz
            }

    return {
        "existe": False,
        "indice": None,
        "L": None,
        "P": None,
        "Pb": None,
        "z": None,
        "trecho": None
    }


# Executa o ajuste hidráulico principal.
deltaP_bomba, deltaP_choke, P_final_sem_ganho, resultado, pontos_importantes = calcular_bomba_e_choke()
info_bolha = localizar_cruzamento_pressao_bolha(resultado)


# 16) PRINTS PRINCIPAIS


# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("==================================================")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("RESULTADOS PRINCIPAIS")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("==================================================")

# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Vazao de oleo em superficie:", q_o_sc, "sm3/s")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Vazao de agua em superficie:", q_w_sc, "sm3/s")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Vazao liquida total em superficie:", q_liq_sc, "sm3/s")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Vazao de gas total em superficie:", q_g_sc_total, "sm3/s")

# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("BSW:", BSW)
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("RGL:", RGL, "sm3 gas / sm3 liquido")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("RGO equivalente:", RGO_total, "sm3 gas / sm3 oleo")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Salinidade:", salinidade)

# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("--------------------------------------------------")
# Linha  Imprime no terminal uma informação do cálculo ou um resultado importante.
print("GEOMETRIA")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("--------------------------------------------------")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Diametro interno:", D, "m")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Rugosidade:", rugosidade, "m")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Area interna:", Area, "m2")

# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Comprimento Trecho 1:", L_poco, "m")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Angulo Trecho 1:", theta_poco, "graus")

# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Comprimento Trecho 2:", L_ANM_manifold, "m")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Angulo Trecho 2:", theta_ANM_manifold, "graus")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Distancia horizontal Trecho 2:", dist_horizontal_ANM_manifold, "m")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Desnivel vertical Trecho 2:", delta_z_ANM_manifold, "m")

# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Comprimento Trecho 3:", L_riser, "m")
# Linha 951: Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Angulo Trecho 3:", theta_riser, "graus")

# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Comprimento geometrico total:", L_total_geom, "m")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("dL usado:", dL_max, "m")

# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("--------------------------------------------------")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("PRESSAO")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("--------------------------------------------------")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("Pressao do reservatorio:", P_res_bar, "bar")

# Linha : Avalia a necessidade de bomba ou choke.
if P_final_sem_ganho < P_atm_bar:
    print("Pressao final sem bomba: menor que 1 atm no fim do trajeto")
    print("Como a pressao natural ficou abaixo do alvo, foi calculado o ganho minimo de bomba.")
else:
    print("Pressao final sem bomba:", P_final_sem_ganho, "bar")
    print("Como a pressao final natural ficou acima do alvo, a bomba nao e necessaria.")
    print("O excesso de pressao deve ser dissipado na valvula de choke.")

print("DeltaP necessario da bomba:", deltaP_bomba, "bar")
print("DeltaP necessario na valvula de choke:", deltaP_choke, "bar")
print("Pressao inicial usada no calculo:", P_res_bar + deltaP_bomba, "bar")
print("Pressao final antes do choke:", resultado["P"][-1], "bar")
print("Pressao alvo apos o choke/separador:", P_atm_bar, "bar")

print("--------------------------------------------------")
print("PRESSAO DE BOLHA")
print("--------------------------------------------------")
print("RGO usada no calculo de Pb:", RGO_para_Pb, "sm3 gas / sm3 oleo")
print("Pb no reservatorio:", resultado["Pb"][0], "bar")

if info_bolha["existe"]:
    print("O perfil de pressao cruza a pressao de bolha em L =", info_bolha["L"], "m")
    print("Pressao no cruzamento:", info_bolha["P"], "bar")
    print("Profundidade no cruzamento:", info_bolha["z"], "m")
    print("Trecho do cruzamento:", info_bolha["trecho"])
else:
    if np.all(resultado["P"] > resultado["Pb"]):
        print("A pressao ficou acima da pressao de bolha em todo o trajeto.")
    else:
        print("A pressao ficou abaixo da pressao de bolha em todo o trajeto.")



# 17) PRINTS DOS PONTOS IMPORTANTES


# Linha 976: Define a função que imprime os resultados detalhados de um ponto específico.
def imprimir_ponto(nome, i):
    # Linha 977: Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("==================================================")
    # Linha 978: Imprime no terminal uma informação do cálculo ou um resultado importante.
    print(nome)
    # Linha 979: Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("==================================================")

    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Trecho:", resultado["trecho"][i])
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("L acumulado:", resultado["L"][i], "m")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Profundidade:", resultado["z"][i], "m")

    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("P:", resultado["P"][i], "bar")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("T fluido:", resultado["T"][i], "C")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("T externa:", resultado["T_ext"][i], "C")

    # Linha  Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("dp/dL total:", resultado["dpdl_total"][i], "Pa/m")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("dp/dL friccao:", resultado["dpdl_fric"][i], "Pa/m")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("dp/dL gravidade:", resultado["dpdl_grav"][i], "Pa/m")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("dp/dL aceleracao:", resultado["dpdl_acel"][i], "Pa/m")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Ek:", resultado["Ek"][i])

    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("H_L:", resultado["H_L"][i])
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("H_L0:", resultado["H_L0"][i])
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("psi:", resultado["psi"][i])
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("lambda_l:", resultado["lambda_l"][i])
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("lambda_w:", resultado["lambda_w"][i])
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Padrao:", resultado["padrao"][i])

    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Bo:", resultado["Bo"][i], "m3/sm3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Bw:", resultado["Bw"][i], "m3/sm3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Bg:", resultado["Bg"][i], "m3/sm3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Rs:", resultado["Rs"][i], "sm3/sm3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Rsw:", resultado["Rsw"][i], "sm3/sm3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Pb:", resultado["Pb"][i], "bar")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Z:", resultado["Z"][i])

    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("rho_o:", resultado["rho_o"][i], "kg/m3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("rho_w:", resultado["rho_w"][i], "kg/m3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("rho_g:", resultado["rho_g"][i], "kg/m3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("rho_l:", resultado["rho_l"][i], "kg/m3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("rho_NS:", resultado["rho_NS"][i], "kg/m3")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("rho_mist:", resultado["rho_mist"][i], "kg/m3")

    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("mu_o:", resultado["mu_o"][i] * 1000, "cP")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("mu_w:", resultado["mu_w"][i] * 1000, "cP")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("mu_g:", resultado["mu_g"][i] * 1000, "cP")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("mu_l:", resultado["mu_l"][i] * 1000, "cP")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("mu_mist:", resultado["mu_mist"][i] * 1000, "cP")

    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Vel_l:", resultado["Vel_l"][i], "m/s")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Vel_g:", resultado["Vel_g"][i], "m/s")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Vel_mist:", resultado["Vel_mist"][i], "m/s")
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("Re_NS:", resultado["Re_NS"][i])
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("f_n:", resultado["f_n"][i])
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print("f_tp:", resultado["f_tp"][i])


# Linha : Executa esta linha como parte do cálculo numérico do modelo.
imprimir_ponto("INICIO DO TRECHO 1 - RESERVATORIO", pontos_importantes["inicio_trecho_1"])
# Linha : Executa esta linha como parte do cálculo numérico do modelo.
imprimir_ponto("FIM DO TRECHO 1 - ANM", pontos_importantes["fim_trecho_1"])

# Linha : Executa esta linha como parte do cálculo numérico do modelo.
imprimir_ponto("INICIO DO TRECHO 2 - ANM", pontos_importantes["inicio_trecho_2"])
# Linha : Executa esta linha como parte do cálculo numérico do modelo.
imprimir_ponto("FIM DO TRECHO 2 - MANIFOLD", pontos_importantes["fim_trecho_2"])

# Linha : Executa esta linha como parte do cálculo numérico do modelo.
imprimir_ponto("INICIO DO TRECHO 3 - MANIFOLD", pontos_importantes["inicio_trecho_3"])
# Linha : Executa esta linha como parte do cálculo numérico do modelo.
imprimir_ponto("FIM DO TRECHO 3 - SUPERFICIE", pontos_importantes["fim_trecho_3"])



# 18) PADRÕES DE ESCOAMENTO


# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("==================================================")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("PADROES DE ESCOAMENTO")
# Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
print("==================================================")

# Linha : Inicia um laço para repetir o cálculo sobre os elementos definidos.
for p in np.unique(resultado["padrao"]):
    # Linha : Conta quantos pontos pertencem a um padrão de escoamento.
    qtd = np.sum(resultado["padrao"] == p)
    # Linha : Calcula a porcentagem de pontos em cada padrão de escoamento.
    porc = 100.0 * qtd / len(resultado["padrao"])
    # Linha : Imprime no terminal uma informação do cálculo ou um resultado importante.
    print(p, "-", qtd, "pontos -", porc, "%")

def imprimir_resumo_temperatura():
    """Mostra a temperatura no início, no fim e em cada trecho."""
    print("==================================================")
    print("RESUMO DE TEMPERATURA")
    print("==================================================")
    print(f"Temperatura inicial do fluido: {resultado['T'][0]:.2f} C")
    print(f"Temperatura final do fluido: {resultado['T'][-1]:.2f} C")
    print(f"Resfriamento total do fluido: {resultado['T'][0] - resultado['T'][-1]:.2f} C")
    print("--------------------------------------------------")
    print("Trecho | T inicio [C] | T fim [C] | DeltaT [C]")
    print("--------------------------------------------------")

    nomes_trechos = {
        1: "Reservatorio-ANM",
        2: "ANM-Manifold",
        3: "Manifold-Superficie"
    }

    for n in [1, 2, 3]:
        i0 = pontos_importantes[f"inicio_trecho_{n}"]
        i1 = pontos_importantes[f"fim_trecho_{n}"]
        T0 = resultado["T"][i0]
        T1 = resultado["T"][i1]
        print(f"{n} - {nomes_trechos[n]:18s} | {T0:12.2f} | {T1:9.2f} | {T0 - T1:9.2f}")


imprimir_resumo_temperatura()



# 19) GRAFICOS


# Vetor de comprimento acumulado usado nos graficos.
L = np.asarray(resultado["L"], dtype=float)

# Posicoes acumuladas onde cada trecho termina.
limites_trechos = np.cumsum([trecho["L"] for trecho in trechos])
divisoes_trechos = limites_trechos
nomes_divisoes = ["ANM", "Manifold", "Separador"]


def adicionar_linhas_trechos():
    """Adiciona linhas verticais das divisoes ANM, manifold e separador."""
    ax = plt.gca()

    L_max = float(np.nanmax(L))
    ax.set_xlim(0.0, L_max * 1.03)

    y_min, y_max = ax.get_ylim()

    for x, nome in zip(divisoes_trechos, nomes_divisoes):
        ax.axvline(
            x=x,
            linestyle="--",
            linewidth=1.2,
            alpha=0.8,
            color="gray"
        )

        ax.text(
            x,
            y_max,
            nome,
            rotation=90,
            verticalalignment="top",
            horizontalalignment="right",
            fontsize=8,
            color="black",
            clip_on=False
        )

    ax.set_ylim(y_min, y_max)


def marcar_ponto_bolha(vetor_y, texto="  P = Pb", label="P = Pb"):
    """Marca, em um grafico qualquer, o ponto correspondente ao cruzamento P = Pb."""
    if not info_bolha.get("existe", False):
        return

    x_bolha = float(info_bolha["L"])
    y_bolha = float(np.interp(x_bolha, L, np.asarray(vetor_y, dtype=float)))

    ax = plt.gca()

    ax.axvline(
        x=x_bolha,
        linestyle=":",
        linewidth=1.8,
        color="black",
        label=label
    )

    ax.scatter(
        [x_bolha],
        [y_bolha],
        color="black",
        zorder=5
    )

    ax.text(
        x_bolha,
        y_bolha,
        texto,
        fontsize=9,
        verticalalignment="bottom",
        color="black"
    )


def marcar_linha_bolha(label="P = Pb"):
    """Marca apenas a posicao do cruzamento P = Pb, sem ponto em curva especifica."""
    if not info_bolha.get("existe", False):
        return

    plt.axvline(
        x=float(info_bolha["L"]),
        linestyle=":",
        linewidth=1.8,
        color="black",
        label=label
    )



# Perfil de pressao

plt.figure(figsize=(8, 5))
plt.plot(L, resultado["P"], label="Pressao do escoamento")
plt.plot(L, resultado["Pb"], "--", label="Pressao de bolha")
adicionar_linhas_trechos()

if info_bolha.get("existe", False):
    plt.axvline(
        x=info_bolha["L"],
        linestyle=":",
        linewidth=1.8,
        color="black",
        label="P = Pb"
    )
    plt.scatter([info_bolha["L"]], [info_bolha["P"]], color="black", zorder=5)
    plt.text(
        info_bolha["L"],
        info_bolha["P"],
        "  P = Pb",
        fontsize=9,
        verticalalignment="bottom",
        color="black"
    )

plt.xlabel("Comprimento acumulado L [m]")
plt.ylabel("Pressao [bar]")
plt.title("Perfil de pressao por L com pressao de bolha")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()



# Perfil de temperatura

plt.figure(figsize=(8, 5))
plt.plot(L, resultado["T"], label="Fluido")
plt.plot(L, resultado["T_ext"], "--", label="Meio externo")
adicionar_linhas_trechos()

plt.xlabel("Comprimento acumulado L [m]")
plt.ylabel("Temperatura [C]")
plt.title("Perfil de temperatura por L")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

#
# Perfil de hold-up liquido com marcacao da pressao de bolha
plt.figure(figsize=(8, 5))
plt.plot(L, resultado["H_L"], label="H_L")
adicionar_linhas_trechos()
marcar_ponto_bolha(resultado["H_L"])

plt.xlabel("Comprimento acumulado L [m]")
plt.ylabel("Hold-up de liquido [-]")
plt.title("Perfil do hold-up de liquido por L com pressao de bolha")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()



# Perfil de B_o separado com marcacao da pressao de bolha

plt.figure(figsize=(8, 5))
plt.plot(L, resultado["Bo"], label="B_o")
adicionar_linhas_trechos()
marcar_ponto_bolha(resultado["Bo"])

plt.xlabel("Comprimento acumulado L [m]")
plt.ylabel("B_o [m3/sm3]")
plt.title("Perfil de B_o por L com pressao de bolha")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()



# Perfil de B_g separado com marcacao da pressao de bolha

plt.figure(figsize=(8, 5))
plt.plot(L, resultado["Bg"], label="B_g")
adicionar_linhas_trechos()
marcar_ponto_bolha(resultado["Bg"])

plt.xlabel("Comprimento acumulado L [m]")
plt.ylabel("B_g [m3/sm3]")
plt.title("Perfil de B_g por L com pressao de bolha")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()



# Perfis de densidade

plt.figure(figsize=(8, 5))
plt.plot(L, resultado["rho_o"], label="Oleo")
plt.plot(L, resultado["rho_g"], label="Gas")
plt.plot(L, resultado["rho_mist"], label="Mistura slip")
adicionar_linhas_trechos()
marcar_linha_bolha()

plt.xlabel("Comprimento acumulado L [m]")
plt.ylabel("Densidade [kg/m3]")
plt.title("Perfis de densidade por L")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()



# Perfis de viscosidade

plt.figure(figsize=(8, 5))
plt.plot(L, np.asarray(resultado["mu_o"]) * 1000.0, label="Oleo")
plt.plot(L, np.asarray(resultado["mu_g"]) * 1000.0, label="Gas")
plt.plot(L, np.asarray(resultado["mu_mist"]) * 1000.0, label="Mistura")
adicionar_linhas_trechos()
marcar_linha_bolha()

plt.xlabel("Comprimento acumulado L [m]")
plt.ylabel("Viscosidade [cP]")
plt.title("Perfis de viscosidade por L")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# Componentes do gradiente de pressao

plt.figure(figsize=(8, 5))
plt.plot(L, resultado["dpdl_total"], label="Total")
plt.plot(L, resultado["dpdl_fric"], label="Friccao")
plt.plot(L, resultado["dpdl_grav"], label="Gravidade")
plt.plot(L, resultado["dpdl_acel"], label="Aceleracao")
adicionar_linhas_trechos()
marcar_linha_bolha()

plt.xlabel("Comprimento acumulado L [m]")
plt.ylabel("Gradiente de pressao [Pa/m]")
plt.title("Componentes do gradiente de pressao por L")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()



# 20) COMPARACAO NO TRECHO 3: BEGGS & BRILL x DRIFT-FLUX

# O modelo Drift-Flux é aplicado apenas no trecho 3, usando como condição inicial
# os valores calculados no final do trecho 2.
# A comparação é feita comparando o mesmo trecho 3 com Beggs & Brill.


def drift_flux_bendiksen(P_bar, T_C, theta):
    """Modelo Drift-Flux com fechamento de Bendiksen (1984).

    A fração de vazio é calculada por:
        H_G = v_SG / (C0*v_m + v_d)
    e o hold-up líquido por:
        H_L = 1 - H_G

    O modelo é usado apenas quando há gás livre. Antes da pressão de bolha,
    o escoamento continua monofásico líquido, com H_L = 1.
    """
    P_calc = max(P_bar, 0.05)
    pvt = pvt_total(P_calc, T_C)

    q_o = pvt["q_o"]
    q_w = pvt["q_w"]
    q_g = pvt["q_g"]

    q_l = q_o + q_w
    q_total = q_l + q_g

    Vel_l = q_l / Area
    Vel_g = q_g / Area
    Vel_mist = Vel_l + Vel_g

    lambda_l = q_l / max(q_total, 1.0e-30)
    lambda_w = q_w / max(q_l, 1.0e-30)

    rho_l = pvt["rho_o"] * (1.0 - lambda_w) + pvt["rho_w"] * lambda_w
    mu_l = pvt["mu_o"] * (1.0 - lambda_w) + pvt["mu_w"] * lambda_w

    theta_rad = np.deg2rad(theta)
    Fr_df = abs(Vel_mist) / np.sqrt(g * D)

    def fator_atrito(Re):
        Re = max(Re, 1.0)
        if Re < 2100.0:
            return 64.0 / Re
        return 0.0055 * (1.0 + (2.0e4 * (rugosidade / D) + 1.0e6 / Re)**(1.0 / 3.0))

    # Sem gás livre: não há fração de vazio a corrigir.
    if q_g <= 1.0e-18 or Vel_g <= 1.0e-18:
        C0 = np.nan
        v_d = 0.0
        H_G = 0.0
        H_L = 1.0
        padrao = "Monofasico liquido"
    else:
        if Fr_df < 3.5:
            C0 = 1.05 + 0.15 * np.sin(theta_rad)
            v_d = np.sqrt(g * D) * (0.35 * np.sin(theta_rad) + 0.54 * np.cos(theta_rad))
            padrao = "Drift-Flux Bendiksen - Fr < 3,5"
        else:
            C0 = 1.20
            v_d = 0.35 * np.sqrt(g * D) * np.sin(theta_rad)
            padrao = "Drift-Flux Bendiksen - Fr >= 3,5"

        v_g_modelado = C0 * Vel_mist + v_d
        H_G = Vel_g / max(v_g_modelado, 1.0e-30)
        H_G = np.clip(H_G, 0.0, 0.98)
        H_L = 1.0 - H_G

    rho_mist = rho_l * H_L + pvt["rho_g"] * H_G
    mu_mist = mu_l * H_L + pvt["mu_g"] * H_G

    Re_m = rho_mist * Vel_mist * D / max(mu_mist, 1.0e-30)
    f_D = fator_atrito(Re_m)

    dpdl_fric = f_D * rho_mist * Vel_mist**2 / (2.0 * D)
    dpdl_grav = rho_mist * g * np.sin(theta_rad)

    return {
        "dpdl_fric": dpdl_fric,
        "dpdl_grav": dpdl_grav,
        "dpdl_acel": 0.0,
        "dpdl_total": dpdl_fric + dpdl_grav,
        "Ek": 0.0,
        "Re_NS": Re_m,
        "f_n": f_D,
        "f_tp": f_D,
        "Fr": Fr_df,
        "H_L": H_L,
        "H_G": H_G,
        "H_L0": H_L,
        "psi": 1.0,
        "lambda_l": lambda_l,
        "lambda_w": lambda_w,
        "C0": C0,
        "v_d": v_d,
        "padrao": padrao,
        "Bo": pvt["Bo"],
        "Bw": pvt["Bw"],
        "Bg": pvt["Bg"],
        "Rs": pvt["Rs"],
        "Rsw": pvt["Rsw"],
        "Z": pvt["Z"],
        "Pb": pvt["Pb"],
        "rho_o": pvt["rho_o"],
        "rho_w": pvt["rho_w"],
        "rho_g": pvt["rho_g"],
        "rho_l": rho_l,
        "rho_NS": rho_mist,
        "rho_mist": rho_mist,
        "mu_o": pvt["mu_o"],
        "mu_w": pvt["mu_w"],
        "mu_g": pvt["mu_g"],
        "mu_l": mu_l,
        "mu_mist": mu_mist,
        "Vel_l": Vel_l,
        "Vel_g": Vel_g,
        "Vel_mist": Vel_mist,
        "q_o": q_o,
        "q_w": q_w,
        "q_g": q_g
    }



def drift_flux_woldesemayat_ghajar(P_bar, T_C, theta):
    """Modelo Drift-Flux com fechamento de Woldesemayat e Ghajar (2007).

    O fechamento usa:
        H_G = v_SG / (C0*v_m + v_d)
        H_L = 1 - H_G

    com:
        C0 = (v_SG/v_m) * [1 + (v_SL/v_SG)*(rho_G/rho_L)^0.1]
        v_d = [3.583*(1 + sin(theta))*(P_atm/P)]*k7
        k7 = [g*D_h*sigma_L*(1 + cos(theta))*(rho_L-rho_G)/rho_L^2]^0.25
    """
    P_calc = max(P_bar, 0.05)
    pvt = pvt_total(P_calc, T_C)

    q_o = pvt["q_o"]
    q_w = pvt["q_w"]
    q_g = pvt["q_g"]

    q_l = q_o + q_w
    q_total = q_l + q_g

    Vel_l = q_l / Area       # v_SL
    Vel_g = q_g / Area       # v_SG
    Vel_mist = Vel_l + Vel_g # v_m

    lambda_l = q_l / max(q_total, 1.0e-30)
    lambda_w = q_w / max(q_l, 1.0e-30)

    rho_l = pvt["rho_o"] * (1.0 - lambda_w) + pvt["rho_w"] * lambda_w
    mu_l = pvt["mu_o"] * (1.0 - lambda_w) + pvt["mu_w"] * lambda_w

    theta_rad = np.deg2rad(theta)
    Fr_df = abs(Vel_mist) / np.sqrt(g * D)

    def fator_atrito(Re):
        Re = max(Re, 1.0)
        if Re < 2100.0:
            return 64.0 / Re
        return 0.0055 * (1.0 + (2.0e4 * (rugosidade / D) + 1.0e6 / Re)**(1.0 / 3.0))

    if q_g <= 1.0e-18 or Vel_g <= 1.0e-18:
        C0 = np.nan
        v_d = 0.0
        H_G = 0.0
        H_L = 1.0
        padrao = "Monofasico liquido"
    else:
        v_SG = max(Vel_g, 1.0e-12)
        v_SL = max(Vel_l, 1.0e-12)
        v_m = max(Vel_mist, 1.0e-12)
        rho_G = max(pvt["rho_g"], 1.0e-12)
        rho_L = max(rho_l, 1.0e-12)

        C0 = (v_SG / v_m) * (1.0 + (v_SL / v_SG) * (rho_G / rho_L)**0.1)
        C0 = np.clip(C0, 0.05, 10.0)

        sigma_lg = (1.0 - lambda_w) * sigma_og + lambda_w * sigma_wg
        sigma_lg = max(sigma_lg, 1.0e-12)

        k7_arg = g * D * sigma_lg * (1.0 + np.cos(theta_rad)) * max(rho_L - rho_G, 0.0) / (rho_L**2)
        k7 = max(k7_arg, 0.0)**0.25

        v_d = 3.583 * (1.0 + np.sin(theta_rad)) * (P_atm_bar / P_calc) * k7
        v_d = max(v_d, 0.0)

        v_g_modelado = C0 * v_m + v_d
        H_G = v_SG / max(v_g_modelado, 1.0e-30)
        H_G = np.clip(H_G, 0.0, 0.98)
        H_L = 1.0 - H_G
        padrao = "Drift-Flux Woldesemayat & Ghajar"

    rho_mist = rho_l * H_L + pvt["rho_g"] * H_G
    mu_mist = mu_l * H_L + pvt["mu_g"] * H_G

    Re_m = rho_mist * Vel_mist * D / max(mu_mist, 1.0e-30)
    f_D = fator_atrito(Re_m)

    dpdl_fric = f_D * rho_mist * Vel_mist**2 / (2.0 * D)
    dpdl_grav = rho_mist * g * np.sin(theta_rad)

    return {
        "dpdl_fric": dpdl_fric,
        "dpdl_grav": dpdl_grav,
        "dpdl_acel": 0.0,
        "dpdl_total": dpdl_fric + dpdl_grav,
        "Ek": 0.0,
        "Re_NS": Re_m,
        "f_n": f_D,
        "f_tp": f_D,
        "Fr": Fr_df,
        "H_L": H_L,
        "H_G": H_G,
        "H_L0": H_L,
        "psi": 1.0,
        "lambda_l": lambda_l,
        "lambda_w": lambda_w,
        "C0": C0,
        "v_d": v_d,
        "padrao": padrao,
        "Bo": pvt["Bo"],
        "Bw": pvt["Bw"],
        "Bg": pvt["Bg"],
        "Rs": pvt["Rs"],
        "Rsw": pvt["Rsw"],
        "Z": pvt["Z"],
        "Pb": pvt["Pb"],
        "rho_o": pvt["rho_o"],
        "rho_w": pvt["rho_w"],
        "rho_g": pvt["rho_g"],
        "rho_l": rho_l,
        "rho_NS": rho_mist,
        "rho_mist": rho_mist,
        "mu_o": pvt["mu_o"],
        "mu_w": pvt["mu_w"],
        "mu_g": pvt["mu_g"],
        "mu_l": mu_l,
        "mu_mist": mu_mist,
        "Vel_l": Vel_l,
        "Vel_g": Vel_g,
        "Vel_mist": Vel_mist,
        "q_o": q_o,
        "q_w": q_w,
        "q_g": q_g
    }


def montar_registro_trecho3(L_local, z, P, T, metodo, calc):
    """Monta um registro padronizado para as curvas do trecho 3."""
    return {
        "L_local": L_local,
        "z": z,
        "P": P,
        "T": T,
        "T_ext": temperatura_externa(z),
        "metodo": metodo,
        "dpdl_total": calc["dpdl_total"],
        "dpdl_fric": calc["dpdl_fric"],
        "dpdl_grav": calc["dpdl_grav"],
        "dpdl_acel": calc["dpdl_acel"],
        "H_L": calc["H_L"],
        "H_G": calc.get("H_G", 1.0 - calc["H_L"]),
        "lambda_l": calc["lambda_l"],
        "Fr": calc["Fr"],
        "C0": calc.get("C0", np.nan),
        "v_d": calc.get("v_d", np.nan),
        "rho_mist": calc["rho_mist"],
        "rho_l": calc["rho_l"],
        "rho_g": calc["rho_g"],
        "mu_mist": calc["mu_mist"],
        "Vel_l": calc["Vel_l"],
        "Vel_g": calc["Vel_g"],
        "Vel_mist": calc["Vel_mist"],
        "Bo": calc["Bo"],
        "Bg": calc["Bg"],
        "Rs": calc["Rs"],
        "Pb": calc["Pb"],
        "padrao": calc["padrao"]
    }


def atualizar_temperatura_trecho3(T, z_atual, z_novo, theta, TEC, calc, dL):
    """Atualiza a temperatura no trecho 3 com a mesma equação usada no modelo principal."""
    T_ext_atual = temperatura_externa(z_atual)
    T_ext_novo = temperatura_externa(z_novo)
    T_ext_medio = 0.5 * (T_ext_atual + T_ext_novo)

    m_dot_o = calc["q_o"] * calc["rho_o"]
    m_dot_w = calc["q_w"] * calc["rho_w"]
    m_dot_g = calc["q_g"] * calc["rho_g"]
    m_dot_total = max(m_dot_o + m_dot_w + m_dot_g, 1.0e-12)

    Cp_mist = (m_dot_o * Cp_oleo + m_dot_w * Cp_agua + m_dot_g * Cp_gas) / m_dot_total
    TEC_linear = max(TEC, 1.0e-12)

    K_temp = TEC_linear / (m_dot_total * Cp_mist)
    A_grav = m_dot_total * g * np.sin(np.deg2rad(theta)) / TEC_linear

    return T_ext_medio - A_grav + (T - T_ext_medio + A_grav) * np.exp(-K_temp * dL)


def simular_trecho3_com_modelo(nome_modelo, funcao_modelo, P0, T0):
    """Recalcula apenas o trecho 3 a partir do estado final do trecho 2."""
    trecho = trechos[2]
    L_trecho = trecho["L"]
    theta = trecho["theta"]
    TEC = trecho["TEC"]

    N = max(1, int(np.ceil(L_trecho / dL_max)))
    dL = L_trecho / N

    P = float(P0)
    T = float(T0)
    L_local = 0.0
    z_atual = trecho["z_i"]
    registros = []
    vm_anterior = None

    calc = funcao_modelo(P, T, theta)
    registros.append(montar_registro_trecho3(L_local, z_atual, P, T, nome_modelo, calc))
    vm_anterior = calc["Vel_mist"]

    for i in range(N):
        frac = i / N
        frac_novo = (i + 1) / N
        z_atual = trecho["z_i"] + frac * (trecho["z_f"] - trecho["z_i"])
        z_novo = trecho["z_i"] + frac_novo * (trecho["z_f"] - trecho["z_i"])

        calc = funcao_modelo(P, T, theta)

        # Termo de aceleração do Drift-Flux por diferença finita de velocidade da mistura.
        if nome_modelo.startswith("Drift-Flux") and vm_anterior is not None:
            dvm_dL = (calc["Vel_mist"] - vm_anterior) / max(dL, 1.0e-12)
            dpdl_acel = calc["rho_mist"] * calc["Vel_mist"] * dvm_dL
            calc["dpdl_acel"] = dpdl_acel
            calc["dpdl_total"] = calc["dpdl_fric"] + calc["dpdl_grav"] + dpdl_acel

        dP_bar = calc["dpdl_total"] * dL / Pa_por_bar
        P_novo = P - dP_bar
        T_novo = atualizar_temperatura_trecho3(T, z_atual, z_novo, theta, TEC, calc, dL)

        L_local = L_local + dL
        P = P_novo
        T = T_novo
        vm_anterior = calc["Vel_mist"]

        calc_novo = funcao_modelo(P, T, theta)
        registros.append(montar_registro_trecho3(L_local, z_novo, P, T, nome_modelo, calc_novo))

    saida = {}
    for chave in registros[0].keys():
        if chave in ["metodo", "padrao"]:
            saida[chave] = np.array([r[chave] for r in registros], dtype=object)
        else:
            saida[chave] = np.array([r[chave] for r in registros], dtype=float)
    return saida


def localizar_bolha_trecho3(res):
    """Localiza o cruzamento P = Pb dentro do trecho 3 local."""
    dif = res["P"] - res["Pb"]
    for i in range(1, len(dif)):
        if dif[i - 1] == 0.0:
            return {"existe": True, "L": res["L_local"][i - 1], "P": res["P"][i - 1]}
        if dif[i - 1] * dif[i] < 0.0:
            frac = abs(dif[i - 1]) / (abs(dif[i - 1]) + abs(dif[i]))
            L_cruz = res["L_local"][i - 1] + frac * (res["L_local"][i] - res["L_local"][i - 1])
            P_cruz = res["P"][i - 1] + frac * (res["P"][i] - res["P"][i - 1])
            return {"existe": True, "L": L_cruz, "P": P_cruz}
    return {"existe": False, "L": None, "P": None}


def imprimir_comparacao_trecho3(res_bb3, res_bend3, res_wg3):
    """Imprime um resumo direto da comparação entre os modelos no trecho 3."""
    modelos = [
        ("Beggs & Brill", res_bb3),
        ("Drift-Flux Bendiksen", res_bend3),
        ("Drift-Flux Woldesemayat & Ghajar", res_wg3),
    ]

    print("============================================================")
    print("COMPARACAO NO TRECHO 3 - BEGGS & BRILL x DRIFT-FLUX")
    print("============================================================")
    print("Condicao inicial usada: fim do trecho 2 / inicio do trecho 3")
    print(f"P inicial trecho 3: {res_bb3['P'][0]:.4f} bar")
    print(f"T inicial trecho 3: {res_bb3['T'][0]:.4f} C")
    print(f"Profundidade inicial trecho 3: {res_bb3['z'][0]:.2f} m")
    print("------------------------------------------------------------")
    print("Resultado no final do trecho 3")
    print("------------------------------------------------------------")

    for nome, res in modelos:
        print(
            f"{nome:<36} | "
            f"P final = {res['P'][-1]:8.4f} bar | "
            f"DeltaP = {res['P'][0] - res['P'][-1]:8.4f} bar | "
            f"T final = {res['T'][-1]:6.2f} C"
        )

    print("------------------------------------------------------------")
    print("Diferencas em relacao ao Beggs & Brill")
    print("------------------------------------------------------------")
    for nome, res in modelos[1:]:
        print(f"{nome:<36} | P_final - P_BB = {res['P'][-1] - res_bb3['P'][-1]: .4f} bar")

    print("------------------------------------------------------------")
    print("Medias e valores finais no trecho 3")
    print("------------------------------------------------------------")
    for nome, res in modelos:
        print(f"{nome}:")
        print(f"  H_L medio     = {np.nanmean(res['H_L']):.4f}")
        print(f"  H_G final     = {res['H_G'][-1]:.4f}")
        print(f"  rho_m medio   = {np.nanmean(res['rho_mist']):.2f} kg/m3")
        print(f"  dp/dL medio   = {np.nanmean(res['dpdl_total']):.2f} Pa/m")
        C0_validos = res['C0'][np.isfinite(res['C0'])]
        vd_validos = res['v_d'][np.isfinite(res['v_d'])]
        if len(C0_validos) > 0:
            print(f"  C0 medio      = {np.mean(C0_validos):.4f}")
            print(f"  v_d medio     = {np.mean(vd_validos):.4f} m/s")
        print("")

    print("------------------------------------------------------------")
    print("Fechamentos usados nos modelos Drift-Flux")
    print("------------------------------------------------------------")
    for nome, res in modelos[1:]:
        print(nome)
        for p in np.unique(res["padrao"]):
            qtd = np.sum(res["padrao"] == p)
            print(f"  {p}: {qtd} pontos")


# Condição inicial do trecho 3 retirada do final do trecho 2 calculado pelo modelo principal.
indice_fim_trecho2 = pontos_importantes["fim_trecho_2"]
P_ini_trecho3 = resultado["P"][indice_fim_trecho2]
T_ini_trecho3 = resultado["T"][indice_fim_trecho2]

resultado_bb_trecho3 = simular_trecho3_com_modelo("Beggs & Brill", beggs_brill, P_ini_trecho3, T_ini_trecho3)
resultado_bend_trecho3 = simular_trecho3_com_modelo("Drift-Flux Bendiksen", drift_flux_bendiksen, P_ini_trecho3, T_ini_trecho3)
resultado_wg_trecho3 = simular_trecho3_com_modelo("Drift-Flux Woldesemayat & Ghajar", drift_flux_woldesemayat_ghajar, P_ini_trecho3, T_ini_trecho3)

info_bolha_bb_trecho3 = localizar_bolha_trecho3(resultado_bb_trecho3)
info_bolha_bend_trecho3 = localizar_bolha_trecho3(resultado_bend_trecho3)
info_bolha_wg_trecho3 = localizar_bolha_trecho3(resultado_wg_trecho3)

imprimir_comparacao_trecho3(resultado_bb_trecho3, resultado_bend_trecho3, resultado_wg_trecho3)


def marcar_bolha_local(info, label):
    if info.get("existe", False):
        plt.axvline(info["L"], linestyle=":", linewidth=1.5, color="black", label=label)



# Graficos comparativos apenas do trecho 3

L3_bb = resultado_bb_trecho3["L_local"]
L3_bend = resultado_bend_trecho3["L_local"]
L3_wg = resultado_wg_trecho3["L_local"]

plt.figure(figsize=(8, 5))
plt.plot(L3_bb, resultado_bb_trecho3["P"], label="Beggs & Brill")
plt.plot(L3_bend, resultado_bend_trecho3["P"], label="Drift-Flux Bendiksen")
plt.plot(L3_wg, resultado_wg_trecho3["P"], label="Drift-Flux Woldesemayat & Ghajar")
plt.plot(L3_bb, resultado_bb_trecho3["Pb"], "--", label="Pressao de bolha")
marcar_bolha_local(info_bolha_bb_trecho3, "P = Pb")
plt.xlabel("Comprimento local no trecho 3 [m]")
plt.ylabel("Pressao [bar]")
plt.title("Trecho 3 - Comparacao do perfil de pressao")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(L3_bb, resultado_bb_trecho3["H_L"], label="H_L - Beggs & Brill")
plt.plot(L3_bend, resultado_bend_trecho3["H_L"], label="H_L - Bendiksen")
plt.plot(L3_wg, resultado_wg_trecho3["H_L"], label="H_L - Woldesemayat & Ghajar")
marcar_bolha_local(info_bolha_bb_trecho3, "P = Pb")
plt.xlabel("Comprimento local no trecho 3 [m]")
plt.ylabel("Hold-up de liquido [-]")
plt.title("Trecho 3 - Comparacao do hold-up liquido")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(L3_bb, resultado_bb_trecho3["H_G"], label="H_G - Beggs & Brill")
plt.plot(L3_bend, resultado_bend_trecho3["H_G"], label="H_G - Bendiksen")
plt.plot(L3_wg, resultado_wg_trecho3["H_G"], label="H_G - Woldesemayat & Ghajar")
marcar_bolha_local(info_bolha_bb_trecho3, "P = Pb")
plt.xlabel("Comprimento local no trecho 3 [m]")
plt.ylabel("Fracao de vazio / hold-up de gas [-]")
plt.title("Trecho 3 - Comparacao da fracao de gas")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(L3_bb, resultado_bb_trecho3["rho_mist"], label="Beggs & Brill")
plt.plot(L3_bend, resultado_bend_trecho3["rho_mist"], label="Drift-Flux Bendiksen")
plt.plot(L3_wg, resultado_wg_trecho3["rho_mist"], label="Drift-Flux Woldesemayat & Ghajar")
marcar_bolha_local(info_bolha_bb_trecho3, "P = Pb")
plt.xlabel("Comprimento local no trecho 3 [m]")
plt.ylabel("Densidade da mistura [kg/m3]")
plt.title("Trecho 3 - Comparacao da densidade da mistura")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(L3_bb, resultado_bb_trecho3["dpdl_total"], label="Total - Beggs & Brill")
plt.plot(L3_bend, resultado_bend_trecho3["dpdl_total"], label="Total - Bendiksen")
plt.plot(L3_wg, resultado_wg_trecho3["dpdl_total"], label="Total - Woldesemayat & Ghajar")
plt.plot(L3_bb, resultado_bb_trecho3["dpdl_grav"], "--", label="Gravidade - Beggs & Brill")
plt.plot(L3_bend, resultado_bend_trecho3["dpdl_grav"], "--", label="Gravidade - Bendiksen")
plt.plot(L3_wg, resultado_wg_trecho3["dpdl_grav"], "--", label="Gravidade - Woldesemayat & Ghajar")
marcar_bolha_local(info_bolha_bb_trecho3, "P = Pb")
plt.xlabel("Comprimento local no trecho 3 [m]")
plt.ylabel("Gradiente de pressao [Pa/m]")
plt.title("Trecho 3 - Comparacao dos gradientes de pressao")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(L3_bb, resultado_bb_trecho3["T"], label="Beggs & Brill")
plt.plot(L3_bend, resultado_bend_trecho3["T"], label="Drift-Flux Bendiksen")
plt.plot(L3_wg, resultado_wg_trecho3["T"], label="Drift-Flux Woldesemayat & Ghajar")
plt.plot(L3_bb, resultado_bb_trecho3["T_ext"], "--", label="Meio externo")
plt.xlabel("Comprimento local no trecho 3 [m]")
plt.ylabel("Temperatura [C]")
plt.title("Trecho 3 - Comparacao do perfil de temperatura")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(L3_bend, resultado_bend_trecho3["C0"], label="C0 - Bendiksen")
plt.plot(L3_wg, resultado_wg_trecho3["C0"], label="C0 - Woldesemayat & Ghajar")
plt.xlabel("Comprimento local no trecho 3 [m]")
plt.ylabel("Parametro de distribuicao C0 [-]")
plt.title("Trecho 3 - Comparacao do parametro C0")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
plt.plot(L3_bend, resultado_bend_trecho3["v_d"], label="v_d - Bendiksen")
plt.plot(L3_wg, resultado_wg_trecho3["v_d"], label="v_d - Woldesemayat & Ghajar")
plt.xlabel("Comprimento local no trecho 3 [m]")
plt.ylabel("Velocidade drift [m/s]")
plt.title("Trecho 3 - Comparacao da velocidade drift")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()