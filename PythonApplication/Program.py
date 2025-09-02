import requests
import datetime
import matplotlib.pyplot as plt
from collections import defaultdict

# =============================
# Configurações
# =============================
USUARIO = "VitorMartinsRS"  

# =============================
# Funções auxiliares
# =============================
def obter_repos(usuario):
    url = f"https://api.github.com/users/{usuario}/repos"
    r = requests.get(url)
    return [repo["name"] for repo in r.json()]

def obter_commits_por_dia(usuario, repo):
    url = f"https://api.github.com/repos/{usuario}/{repo}/commits"
    r = requests.get(url)
    commits = r.json()
    dias = []
    for c in commits:
        data = c['commit']['author']['date'][:10]
        dias.append(data)
    return dias

# =============================
# Coleta de dados
# =============================
repos = obter_repos(USUARIO)
dias_contribuicao = []

for repo in repos:
    dias_contribuicao += obter_commits_por_dia(USUARIO, repo)

# contar commits por dia
contador = defaultdict(int)
for d in dias_contribuicao:
    contador[d] += 1

# ordenar datas
datas_ordenadas = sorted(contador.keys())
datas_ordenadas = [datetime.datetime.strptime(d, "%Y-%m-%d").date() for d in datas_ordenadas]

# =============================
# Calcular streaks
# =============================
maior_streak = 0
streak_atual = 0
streak = 0
hoje = datetime.date.today()

for i in range(len(datas_ordenadas)):
    if i == 0:
        streak = 1
    else:
        delta = (datas_ordenadas[i] - datas_ordenadas[i-1]).days
        if delta == 1:
            streak += 1
        else:
            streak = 1
    if streak > maior_streak:
        maior_streak = streak

# calcular streak atual
if (hoje - datas_ordenadas[-1]).days <= 1:
    streak_atual = streak
else:
    streak_atual = 0

# =============================
# Plotar gráfico
# =============================
fig, ax = plt.subplots(figsize=(8, 4))

ax.bar(["Maior sequência", "Sequência atual"], [maior_streak, streak_atual], color=["#4caf50", "#2196f3"])
ax.set_title("Frequência de contribuições no GitHub", fontsize=16)
ax.set_ylabel("Dias consecutivos")
ax.set_ylim(0, max(maior_streak, streak_atual) + 5)

# Adicionar valores em cima das barras
for i, v in enumerate([maior_streak, streak_atual]):
    ax.text(i, v + 0.3, str(v), ha='center', fontsize=12)

plt.tight_layout()
plt.show()
