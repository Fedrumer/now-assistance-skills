# Motores de Cálculo — BR e ARG

Fonte: planilhas `Sistema_Pricing.xlsx` (ARG), `Cotação_Produtos_Brasil_Sabemi_v2.xlsx` (BR) e `Modelo_de_cotação_Dez25.xlsx` (versão de trabalho), reconciliadas em jun/2026. O motor ARG foi validado ao centavo contra a aba Produtos (Now VIP 500: resultado `US$ 2,0414`, margem 24,86% s/ Bruto).

## Motor ARG (assistência — voucher USD)

$$Faturamento\ Bruto = Tarifa_{base} \times Dias \times Pax \times F_{idade} \times F_{EUA}$$

- $F_{idade}$: 1,0 até 75 anos; 2,0 (=+100%) para 76–85 na maioria dos produtos diários (conferir produto a produto — Multi anual não vende 76+).
- $F_{EUA}$: 1,15 quando destino inclui EUA/Canadá (só produtos Inter).
- Produtos anuais (Multi): Dias = 1 (tarifa é anual).

Cascata de custos:
$$Net = Bruto \times (1 - Comiss\tilde{a}o)$$
$$Resultado = Net - Net \times (Imp + Agenc + Bonif + Admin) - Bruto \times C_{cobran\c{c}a} - TPA \times Dias \times Pax$$

Defaults ARG: Impostos 3,5% · Agenciamento 5% · Bonificações 5% · Admin 10% · Comissão livre (0% default; tabela de distribuição observada: Standard 60%, Classic 25%, Total 12%, Premium 2%, Infinity 0,8%, VIP 0,2%).

Custo de cobrança (tabela "Atual", já com IVA 21%, incide sobre o Bruto):
| Forma | Custo |
|---|---|
| Faturado/Transferência | 0% |
| 1x | 5,31% |
| 2x | 17,77% |
| 3x | 22,01% |
| 6x | 32,17% |
| 9x | 42,46% |
| 12x | 50,32% |

TPA (WMC, USD/dia, principais): Master 1MM 8,73 · VIP 500 4,24 · Infinity 300 2,82 · Premium 200 2,18 · Total 100 1,44 · Classic 60 0,96 · Standard 40 0,72 · Deportes = base + upgrade (0,16–0,64) · Bus = base + 0,14 · Nacional 0,10–0,35 · Multi anuais 38–236.

Tarifas base (USD/dia, faturado): Master 16,95 · VIP 8,211 · Infinity 5,712 · Premium 4,819 · Total 3,142 · Classic 2,106 · Standard 1,588 · Express 40 1,461 · Express 10 0,730. Anuais: Multi 1MM 417,70 · Multi 300 104,40 · Multi Plus 300 243,20 · Multi Max 300 320,35 (e variantes 150/60).

## Motor BR (seguro SUSEP/Sabemi — prêmio BRL)

$$Faturamento\ Bruto_{BRL} = Tarifa_{USD/dia}[destino][faixa] \times Dias \times Pax \times C\hat{a}mbio_{D-1}$$

Faixas: até 75 · 76–85 · 86–90 (agravos já embutidos na tabela: +25% e +50% sobre a base na lógica do folheto).

Cascata:
$$Net = Bruto \times (1 - Comiss\tilde{a}o);\quad Comiss\tilde{a}o \le Teto_{produto}$$
$$Resultado = Net - Net \times (Imp + Admin) - Bruto \times C_{cobran\c{c}a} - Custo\ de\ Risco$$

**Custo de Risco tem duas bases possíveis — declare sempre qual usou:**
1. **TPA WMMS** (custo operacional contratado): visão caixa.
2. **Repasse Seguradora + IOF 0,38%** (prêmio técnico filed): visão regulatória. O IOF incide sobre o prêmio da seguradora, não sobre a tarifa comercial.

A diferença entre as duas bases é o "spread WMMS" e deve ser monitorada — quando TPA > prêmio+IOF, a operadora está pagando mais que o risco técnico.

Tabela de produtos (Folheto Inter, USD/dia, até 75 anos):
| Produto | Mundo | EUA/Can | Teto comissão | TPA M | TPA E | Prêmio Seg. M | Prêmio Seg. E |
|---|---|---|---|---|---|---|---|
| Infinity 300 | 16,00 | 24,00 | 50% | 5,07 | 7,98 | 4,711 | 8,418 |
| Premium 200 | 10,00 | 16,00 | 50% | 3,12 | 5,37 | 3,409 | 6,083 |
| Total 100 | 6,00 | 9,30 | 45% | 1,87 | 3,18 | 1,950 | 3,433 |
| Classic 60 | 3,79 | 7,50 | 45% | 1,54 | 2,74 | 1,317 | 2,300 |
| Standard 40 | 3,70 | 6,18 | 45% | 1,10 | 2,05 | 0,992 | 1,737 |
| EURO 30 | 1,40 | — | 0% | 1,06 | — | 0,919 | — |

Faixas 76–85 e 86–90: multiplicar a coluna por 1,25 e 1,50 respectivamente (padrão do folheto).

Defaults BR: Impostos 3,65% (PIS/COFINS sobre receita — IOF é à parte, sobre o prêmio) · Admin 10% · Agenciamento/Bonificações 0 (estrutura BR não usa).

Canais BR com economics distintos (aba Comparadores): comissão 0%, tarifas comprimidas, margens 4–13% e **negativas em EUA/Canadá em alguns planos** — ver auditoria-erros.md.

## Convenções de saída

- Margem reportada **s/ Bruto** (primária) e s/ Net (secundária, rotulada).
- ARG em `US$`; BR em `R$` com câmbio declarado.
- Cotação por viagem = unitário/dia × dias × pax, exceto anuais.
- Sempre exibir a composição (waterfall textual): Bruto → Comissão → Impostos → Comerciais → Cobrança → Risco → Resultado.
