# Auditoria de Erros de Raciocínio — Planilhas Históricas Now

Erros e fragilidades identificados na reconciliação das planilhas (jun/2026). Use como checklist: se a demanda recebida repetir um destes padrões, aponte antes de cotar.

## E1 — Denominador de margem inconsistente
Nas abas Geral/Folheto, "Resultado %" ora referencia o Net, ora o Bruto, na mesma planilha, sem rótulo. Uma margem de "30%" s/ Net equivale a ~18% s/ Bruto com comissão de 40%. Decisões comparando linhas com denominadores diferentes são inválidas.
**Regra:** todo % de margem carrega o denominador no rótulo. Padrão da casa: s/ Bruto.

## E2 — Linha "Sinistralidade" não é sinistralidade
Na aba Geral, a linha "Sinistralidade" mostra valores como 9,05, 10,93, 12,5 — sinistralidade é razão sinistro/prêmio e vive entre 0 e ~1,2. Esses números são outra métrica (aparenta ser razão limite/preço ou alavancagem de capital) com rótulo errado. Risco real: alguém ler "12,5" como 12,5% de loss ratio e concluir que há gordura tarifária.
**Regra:** $$Sinistralidade = \frac{Sinistros\ Incorridos}{Pr\hat{e}mio\ Ganho}$$ — qualquer valor fora de [0; 1,5] indica métrica errada ou rótulo errado.

## E3 — Agravo EUA sem agravo de custo (ARG)
O preço sobe +15% para destino EUA/Canadá, mas o TPA por dia permanece o do ROW. O custo médico real nos EUA é 3–5× o resto do mundo. Se o contrato de repasse WMC realmente não diferencia destino, o risco está sendo absorvido em outro lugar (resseguro do prestador ou cauda de sinistros futuros); se diferencia, a planilha está subestimando custo e superestimando margem em EUA.
**Regra:** nunca declarar "margem melhor em EUA" sem confirmar a base de custo do destino. Comparar: no BR o TPA EUA é ~1,6–1,8× o Mundo — a assimetria com o ARG é suspeita.

## E4 — Risco cambial não modelado (BR)
Tarifa em USD/dia, prêmio cobrado em BRL pelo câmbio D-1, custos WMMS em USD liquidados depois. Existe descasamento cambial entre emissão e liquidação do sinistro/repasse que nenhuma aba captura. Em desvalorização de 5% do BRL, a margem de um Standard 40 (já fina) pode zerar.
**Regra:** cotações de grupo/corporativo com vigência longa devem embutir buffer cambial ou cláusula de reajuste; reportar margem em cenário base e câmbio +5%.

## E5 — Margens negativas toleradas em comparadores (BR)
Aba Comparadores: comissão 0%, tarifas comprimidas, e células de resultado negativas em EUA/Canadá (ex.: −8,6% a −9,2% em alguns planos/faixas). Comparador com margem negativa só se justifica como CAC consciente (custo de aquisição com LTV mapeado) — e não há LTV na planilha.
**Regra:** canal com margem negativa exige justificativa explícita de LTV/recompra ou é eliminado. Não é "preço competitivo", é subsídio sem contrapartida medida.

## E6 — Mix etário hardcoded como verdade
A aba Geral pondera faixas com 92/6/2 ou 98/2 fixos. Esses pesos são premissa de carteira, não lei: um acordo com operadora de turismo sênior inverte o mix e a tarifa média ponderada deixa de cobrir o risco.
**Regra:** para cotação de grupo/canal, pedir ou estimar o mix específico; nunca aplicar o mix médio da carteira a um subgrupo selecionado (é o erro clássico que gera seleção adversa).

## E8 — Simulação ARG com apenas TPA (omissão de impostos + agenciamento + bonificações + admin)
Erro identificado em 17/06/2026 na cotação do grupo La Falda. O simulador foi construído com apenas o TPA como custo, ignorando os outros quatro componentes da cascata ARG. Resultado: margem reportada de 58% vs margem real de 23,3% — erro de +35 pontos percentuais.

Os custos omitidos (todos sobre Net): Impostos 3,5% · Agenciamento 5% · Bonificações 5% · Admin 10% · soma = 23,5% do Net. No Classic 60 por 4 dias, isso representa USD 1,818 por pax — quase o mesmo que o TPA (USD 3,84). Ignorar qualquer um desses blocos é inválido.

**Regra:** toda simulação ARG deve percorrer obrigatoriamente a cascata completa do motor:
$$Resultado = Net - Net \times (Imp + Agenc + Bonif + Admin) - Bruto \times C_{cobran\c{c}a} - TPA \times Dias \times Pax$$
Jamais usar apenas `Bruto - Comissão - TPA`. A omissão dos custos sobre Net transforma qualquer resultado em ficção.

## E7 — Custo de cobrança aplicado em base inconsistente
Em parte das abas o custo de cobrança incide sobre o Bruto, em outra sobre valores intermediários, e o BR herda a tabela argentina (com IVA 21% argentino) como proxy do custo CIELO. São estruturas diferentes (MDR + antecipação no BR).
**Regra:** parametrizar tabela de cobrança por país; nunca reutilizar a tabela ARG para BR sem ajuste.

## E8 — `#N/A` propagados na versão de trabalho
`Modelo_Dez25` aba Geral contém `#N/A` em Agenciamento/Bonificações de produtos Bus/Crucero (PROCV sem correspondência), o que silenciosamente zera ou quebra somas dependentes.
**Regra:** todo modelo entregue com zero erros de fórmula; `#N/A` em linha de custo = cotação inválida, não custo zero.

## E9 — Desconto sem releitura de risco
Campos de desconto (10%, 5%) aplicados sobre tarifa sem qualquer ajuste na expectativa de frequência/severidade do público que o desconto atrai. Desconto muda o mix de quem compra.
**Regra:** desconto > 10% exige nota sobre o público-alvo esperado e impacto no prêmio de risco.

## Checklist rápido pré-cotação
1. Denominador de margem declarado? (E1)
2. Métricas com nome correto e ordem de grandeza plausível? (E2)
3. Base de custo confere com o destino? (E3)
4. Exposição cambial relevante? Cenário +5%? (E4)
5. Margem negativa? Tem LTV que justifique? (E5)
6. Mix do grupo ≠ mix da carteira? (E6)
7. Tabela de cobrança do país certo? (E7)
8. Fórmulas sem erro? (E8)
9. Desconto altera o público? (E9)
