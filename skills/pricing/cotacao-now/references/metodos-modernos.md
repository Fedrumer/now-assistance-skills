# Métodos Modernos de Precificação e Conversão

Síntese da literatura e prática de mercado consolidadas até jan/2026. Nota de honestidade: este arquivo foi escrito sem acesso a busca web no momento da criação — as referências abaixo são obras e práticas estabelecidas; valide novidades pós-2025 com web search ou via benchmark.py antes de citar a terceiros.

## 1. Precificação técnica (o que o mercado eficiente faz)

**Frequência × Severidade com GLM** — padrão CAS/IFoA (Goldburd, Khare & Tevet, *Generalized Linear Models for Insurance Rating*, CAS Monograph 5). Modelar frequência (Poisson) e severidade (Gamma) separadamente por fator de risco (idade, destino, duração, antecedência de compra) em vez de tarifa única com agravos fixos. Para a Now: os agravos atuais (+15% EUA, +100% 76–85) são chutes herdados; um GLM mesmo simples sobre o histórico WMMS/Audax os substituiria por fatores estimados.

**Tweedie para prêmio puro direto** — quando a base de sinistros é pequena (caso Now), modelar o prêmio puro direto com distribuição Tweedie evita separar frequência/severidade com poucos dados. Já mapeado na skill atuario-now.

**GBM/árvores como challenger** — Gradient Boosting (XGBoost/LightGBM) supera GLM em poder preditivo e captura interações (idade×destino, duração×antecedência) sem especificação manual; usar como challenger do GLM e fonte de interações a incorporar (prática descrita em Wüthrich & Merz, *Statistical Foundations of Actuarial Learning*). No BR a tarifa filed limita aplicação direta — usar para subscrição/seleção, não para preço. No ARG, aplicável ao preço.

## 2. Otimização de preço com demanda (price optimization)

A fronteira não é o custo, é a disposição a pagar:
$$Pre\c{c}o^* = \arg\max_p\ (p - c) \times D(p)$$
onde $D(p)$ é a curva de conversão. Implementação mínima viável:
1. Registrar **toda cotação emitida** (não só vendida) com preço, produto, mix e desfecho — o funil quote→bind é o dado mais valioso e mais barato que a Now pode coletar.
2. Estimar conversão com regressão logística: $$P(bind) = \sigma(\beta_0 + \beta_1 \cdot pre\c{c}o + \beta_2 \cdot canal + ...)$$
3. A elasticidade local $\epsilon$ diz se desconto se paga: desconto de d% só aumenta receita se $|\epsilon| > 1/(1-d)$ aproximadamente; e só aumenta **lucro** se a margem comportar — com margem de 25%, um desconto de 10% exige ~67% mais volume para empatar lucro. Essa conta mata a maioria dos pedidos de desconto.

**Cuidado regulatório**: price optimization sobre disposição a pagar (cobrar mais de quem converte fácil) é vetada/contestada em vários mercados de seguro (EUA: NAIC; UK: FCA GIPP 2022 proibiu price walking). No BR, tarifa é homologada — otimização só dentro das condições filed (comissão, mix de oferta). No ARG, livre, mas reputação importa.

## 3. Experimentação (só ARG)

- **A/B clássico** para mudanças de tarifa/layout de oferta: uma variável por vez, amostra mínima calculada antes (com ~500 cotações/mês, detectar +3pp de conversão exige semanas — planejar horizonte).
- **Multi-armed bandits / Thompson Sampling** quando o custo de oportunidade de manter o braço perdedor importa: alocação dinâmica entre 2–3 pontos de preço converge mais rápido que A/B fixo em volume baixo. Adequado para testar Express/Standard em comparadores.
- **Nunca testar preço no BR**: regime SUSEP não comporta variação tarifária experimental; testar apenas apresentação, ordem de oferta e parcelamento.

## 4. Economia comportamental aplicada a cotação (alto ROI, custo zero)

- **Anchoring + decoy**: apresentar 3 planos com o alvo no meio; o plano superior existe para ancorar, não para vender (Ariely; prática padrão em insurtechs como Lemonade/SafetyWing).
- **Partitioned pricing**: "`US$ 2,11`/dia" converte melhor que "`US$ 23` pela viagem" para diárias baixas; inverter para anuais ("menos de `US$ 9`/mês").
- **Parcelamento como preço**: no BR, exibir "3x sem juros" tem custo conhecido (~22% da tabela de cobrança sobre a parcela) — comparar sempre o custo do parcelamento vs desconto equivalente; muitas vezes o parcelamento converte igual a 10% de desconto custando menos margem.
- **Default e fricção**: pré-selecionar o plano recomendado e reduzir campos do formulário tem efeito de conversão comparável a descontos de 5–10% (literatura de CRO; Fogg/BJ behavioral design). Alavanca antes do preço, sempre.
- **Urgência honesta**: vigência da cotação (72h) e variação cambial real (BR) são gatilhos legítimos; escassez fabricada destrói confiança em seguros.

## 5. Visão de carteira (o guardrail que liga conversão a sinistralidade)

- **LTV/CAC por canal**: comparadores com margem fina ou negativa só se justificam se houver recompra/anual mensurada. Calcular LTV = margem média × frequência de viagem × retenção; sem esse número, margem negativa é proibida (ver auditoria E5).
- **Monitoramento mensal**: sinistralidade por coorte de emissão (não por competência) detecta degradação de mix causada por campanha de conversão em ~60–90 dias. Conectar ao agente mensal de sinistralidade já planejado.
- **Limite de apetite**: definir ex-ante quanto de margem a empresa aceita trocar por share em cada canal por trimestre — transforma a negociação comercial de "caso a caso" em orçamento de aquisição.

## 6. Roadmap de sofisticação (ordem de implementação para a Now)

1. **Logar funil quote→bind** (pré-requisito de tudo; o sistema de cotação no Code deve gravar cotações não convertidas).
2. Trio de oferta com decoy + partitioned pricing (custo zero, ganho imediato).
3. Regressão logística de conversão sobre o log (1–2 meses de dados bastam para direção).
4. GLM de frequência/severidade sobre histórico WMMS para substituir agravos fixos.
5. Bandits de preço em comparadores ARG.
6. Otimização com restrição: maximizar conversão sujeita a margem ≥ piso e loss ratio projetado ≤ alvo.
