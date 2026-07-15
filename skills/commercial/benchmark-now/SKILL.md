---
name: benchmark-now
description: >
  Especialista em inteligência competitiva para a Now Assistance — realiza pesquisa de benchmark de concorrentes de seguro viagem e assistência ao viajante, tanto no mercado brasileiro quanto argentino. Use esta skill SEMPRE que o usuário mencionar: benchmark, concorrentes, pesquisa de mercado, comparar concorrentes, preços dos concorrentes, promoções dos concorrentes, o que a Affinity/Assist Card/Coris/GTA/ITA/My Travel/Hero/Welcome/Universal/Intermac cobra, o que os players argentinos cobram (AXA/Pax/GO/Cardinal/Interassist/Omint), inteligência competitiva, quanto custa o seguro viagem dos concorrentes, o que o mercado está praticando, diferencial competitivo, ou qualquer variação dessas ideias. Também ative quando o usuário pedir para "atualizar o benchmark", "rodar a pesquisa semanal" ou "verificar promoções ativas dos concorrentes". Produz análise estruturada com preços por destino, promoções ativas, coberturas, diferenciais e alertas de mudança vs. semana anterior — separado por país (BR e ARG).
---

# Benchmark de Concorrentes — Now Assistance

Skill de inteligência competitiva para o mercado de seguro viagem e assistência ao viajante.
Cobre Brasil (BR) e Argentina (ARG) de forma separada.
Foco principal: **preços praticados e promoções ativas**. Coberturas como contexto secundário.

---

## Perfil de referência fixo

Toda pesquisa usa este perfil para cotações comparáveis:
- **1 passageiro · 35 anos · 10 dias**
- Datas hipotéticas: 30 dias à frente da data atual
- BR: preços em `R$` · ARG: preços em `USD ou ARS` conforme praticado

---

## Concorrentes

### Brasil (10 players fixos)
| Nome | Site |
|---|---|
| Affinity | affinityseguroviagem.com.br |
| Assist Card | assistcard.com/br |
| Coris | seguroviagem.coris.com.br |
| GTA | gta.segur.com.br |
| Intermac | buscar via web_search "Intermac seguro viagem" (URL de produção — não usar homolog-intermac) |
| ITA | itaseguroviagem.com.br |
| My Travel | mytravelassist.com.br |
| Hero | hero.seguroviagem.com |
| Welcome | welcomeassist.com.br |
| Universal | universal-assistance.com/br-pt |

### Argentina (8 players fixos)
| Nome | Site |
|---|---|
| Assist Card ARG | assistcard.com/ar |
| Universal Assistance | universal-assistance.com/ar |
| AXA Assistance | axa-asistenciaviaje.com.ar |
| Pax Assistance | paxassistance.com/ar |
| GO! Assistance | goassistance.com/ar |
| Cardinal Assistance | cardinalassistance.com |
| Interassist | interassist.ar |
| Omint | omintassistance.com.ar |

---

## Fluxo de execução

### 1. Identificar escopo da solicitação

| Solicitação | Ação |
|---|---|
| "benchmark completo" / "rodar pesquisa" | Pesquisa BR + ARG, todos os concorrentes |
| "benchmark brasil" / "concorrentes BR" | Só Brasil (10 players) |
| "benchmark argentina" / "players ARG" | Só Argentina (8 players) |
| "pesquisar [nome]" | Só aquele concorrente (detectar país pelo nome) |
| "promoções ativas" | Pesquisa com foco em promoções, todos os players |
| "quanto custa [destino]" | Pesquisa com foco em preços para aquele destino |
| "o que mudou" / "comparar com semana passada" | Análise de diff do histórico existente |

Se o escopo não estiver claro, pergunte: **BR, ARG ou os dois?**

---

### 2. Para cada concorrente: pesquisar via web_search

**Foco da pesquisa:**
- Site oficial + cotador online
- Promoções ativas (site, Instagram, Google Ads)
- Redes sociais recentes (últimos 7 dias)

**Para BR:** preços em R$, destinos: Europa, EUA/Canadá, América Latina.

**Para ARG:** preços em USD ou ARS conforme praticado, destinos: Europa, EUA/Canadá, Brasil, América Latina.

---

### 3. Schema JSON de retorno por concorrente

```json
{
  "nome": "nome do concorrente",
  "pais": "BR ou ARG",

  "precos": {
    "europa":         {"basico": "R$ XX ou nao encontrado", "completo": "R$ XX ou nao encontrado", "premium": "R$ XX ou nao encontrado", "planos": "nomes dos planos", "fonte": "site oficial / comparador / google ads"},
    "eua_canada":     {"basico": "R$ XX ou nao encontrado", "completo": "R$ XX ou nao encontrado", "premium": "R$ XX ou nao encontrado", "planos": "nomes dos planos", "fonte": "site oficial / comparador / google ads"},
    "america_latina": {"basico": "R$ XX ou nao encontrado", "completo": "R$ XX ou nao encontrado", "premium": "R$ XX ou nao encontrado", "planos": "nomes dos planos", "fonte": "site oficial / comparador / google ads"},
    "brasil":         {"basico": "USD/ARS XX ou nao encontrado", "completo": "...", "premium": "...", "planos": "...", "fonte": "..."} // só para ARG
  },

  "promocoes": [
    {
      "descricao": "descrição da promoção",
      "desconto":  "ex: 20% OFF",
      "validade":  "data ou prazo",
      "destino":   "Europa / EUA / todos",
      "cupom":     "código ou nao informado",
      "fonte":     "site / instagram / google ads"
    }
  ],

  "cobertura_medica":     "USD XX.XXX ou nao informado",
  "cobertura_medica_eua": "USD XX.XXX se diferente ou nao informado",
  "franquia":             "USD XX / sem franquia / nao informado",
  "cancelamento_viagem":  "valor ou nao informado",
  "bagagem":              "valor ou nao informado",
  "preexistencia":        "sim / nao / opcional + detalhes",
  "covid":                "cobre / nao cobre / nao informado",
  "esportes_radicais":    "incluso / opcional / nao cobre",
  "telemedicina":         "sim / nao / nao informado",
  "sala_vip":             "sim / nao / opcional",
  "repatriacao":          "sim + valor / nao / nao informado",
  "bilhete_anual":        "sim / nao / nao informado",
  "diferenciais":         ["2 a 6 diferenciais notáveis"],
  "observacoes":          "exclusões críticas, faixas etárias, regulação, limitações"
}
```

**Regras de preenchimento:**
- Chaves SEM acento: `basico`, `completo`, `premium` (não `básico`)
- Preço real de cotação → use o valor encontrado
- Preço não encontrado → `"nao encontrado"` (nunca inventar)
- Sem promoções ativas → `"promocoes": []`
- Site fora do ar → coberturas com `"nao informado"`
- Campo `fonte` obrigatório em cada bloco de preço

---

### 4. Apresentação dos resultados no chat

#### 4a. Promoções Ativas (sempre mostrar primeiro)

```
## 🏷 Promoções Ativas — [BR/ARG] — Semana XX

| Concorrente | Promoção | Desconto | Validade | Cupom |
|---|---|---|---|---|
| Affinity | 20% OFF todos os planos | 20% | 30/06 | VIAJA20 |

⚠ Sem promoções ativas detectadas: Coris, GTA, My Travel...
```

#### 4b. Tabela de preços por destino

```
## 💰 Preços — 1 pax · 35a · 10 dias

### Europa
| Concorrente | Básico | Completo | Premium |
|---|---|---|---|
| Affinity | R$ 89,00 | R$ 142,00 | R$ 198,00 |
...
```

#### 4c. Tabela de coberturas

Mostrar apenas campos com variação relevante entre players. Destacar especialmente:
- **Franquia** — dado estratégico para a Now
- **Pré-existência** — critério decisivo de subscrição
- **COVID** — diferencial ARG

#### 4d. Diferenciais e alertas de mudança

```
### Affinity
→ Único com cobertura de esportes radicais inclusa no básico
⚠ MUDANÇA: Europa básico era R$ 95,00 → agora R$ 89,00
```

---

### 5. Análise estratégica para a Now

Ao final, gerar 4–6 bullets concisos:

```
## 🎯 Inteligência para a Now

**Oportunidade de preço:** [player X] aumentou Europa completo de R$ Y para R$ Z — janela para comunicar competitividade da Now.

**Promoção a monitorar:** [player X] com cupom XXXX válido até DD/MM — avaliar ação reativa.

**Diferencial confirmado:** Sem franquia médica (vs. Affinity USD 50, Coris USD 100).

**Gap identificado:** [player X] cobre preexistência no básico — Now só no premium.
```

---

## Outputs possíveis

| Output | Quando gerar |
|---|---|
| Análise completa no chat | Padrão para todos os pedidos |
| `relatorio.html` (dashboard visual interativo) | Quando pedir "gerar relatório", "gerar HTML" ou via tarefa agendada |
| `benchmark_BR_YYYY-MM-DD.xlsx` e `benchmark_ARG_YYYY-MM-DD.xlsx` | Quando pedir "salvar", "exportar", "gerar Excel" |
| Tabela comparativa isolada | Quando perguntar sobre destino ou cobertura específica |

### Para gerar HTML + Excel a partir de dados existentes:

Se já existe um `dados_benchmark.json` na pasta de outputs (gerado pela tarefa agendada `benchmark-semanal-now`):

```bash
python3 benchmark.py --from-json dados_benchmark.json
```

Isso gera `relatorio.html` na pasta de outputs com o dashboard visual completo (dark theme, tabs BR/ARG, promoções, preços, coberturas, intel estratégica).

Para também gerar os Excel:

```bash
python3 benchmark_excel.py dados_benchmark.json .
```

---

## Contexto de mercado (referência fixa)

**BR (Now BR/Sabemi):** produto regulado SUSEP, prêmio em `R$`, IOF+PIS+COFINS obrigatórios, tabelas aprovadas, sem flexibilidade tarifária livre. Elegível até 90 anos.

**ARG (Now ARG):** produto de assistência (não seguro), voucher em `USD`, tarifa dinâmica livre, A/B e bundles permitidos, sem carga tributária equivalente. Cobre COVID explicitamente.

**Implicação para benchmark:** preços BR não são comparáveis diretamente com ARG. Analisar cada mercado pela sua lógica própria de precificação.

---

## Limites e honestidade

- Preços de cotação online podem diferir de preços praticados em canais B2B
- Sites de concorrentes podem exibir preços desatualizados ou sem cotação pública
- Promoções em redes sociais podem ter expirado entre a pesquisa e a comunicação
- Sempre indicar a fonte e data da pesquisa
- Quando um dado não for encontrado: informar claramente, nunca estimar
