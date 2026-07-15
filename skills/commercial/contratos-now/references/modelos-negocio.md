# Modelos de Negócio Now — Mapa Operacional, Fiscal e de Risco

Toda parceria de distribuição se reduz a um destes quatro modelos. A classificação correta é o gabarito de toda a análise: define quem detém o caixa, quem gera o fato fiscal, qual o sentido do dinheiro e onde mora o risco.

## Tabela-mestra

| Modelo | Pgto do Consumidor | NF p/ Consumidor | Fluxo Financeiro | NF entre Now/Agência | Natureza |
|---|---|---|---|---|---|
| B2C | Now | Now | Direto | — | Venda direta |
| B2B Var.1 | Agência (trânsito) | Now (serviço) | Agência repassa net | — | Repasse / intermediário |
| B2B Var.2 | Agência | Agência | Agência repassa Tarifa Net | Now emite NF p/ Agência | Revenda / atacado |
| B2B Var.3 | Now | Now | Now paga Comissão | Agência emite NF p/ Now | Agenciamento / corretagem |

**Leitura-chave:** nos modelos onde **a NF ao consumidor é da Now** (B2C, Var.1), a Now é quem emite o documento fiscal de serviço perante o consumidor, e o canal é, no máximo, cobrador/intermediário. Onde **a NF ao consumidor é da Agência** (Var.2), a agência é a vendedora — ela revende o serviço. Essa distinção governa responsabilidade ao consumidor, divulgação e quem responde por arrependimento/reembolso.

## Princípio fiscal inegociável: o que a NF da Now cobre

O valor pago pelo consumidor (o "voucher") tem **dois componentes de naturezas fiscais distintas**:

$$Valor\ do\ Voucher = Pr\hat{e}mio\ de\ Seguro\ (ap\acute{o}lice) + Valor\ do\ Servi\c{c}o\ (\pm\ comiss\~ao)$$

- **Prêmio (apólice):** por regra regulatória, tem caráter de **venda direta da Seguradora (Sabemi)**. WMM e Now atuam apenas como **mediadores** desse valor — não é receita deles. É documentado pelo **Bilhete/Apólice em nome da Seguradora** (IOF e tributos de seguro incidem aqui, na esfera da Sabemi). **Ninguém na cadeia emite NF própria sobre o prêmio.**
- **Serviço (± comissão):** é a parcela comercial. **A NF emitida pela Now cobre exclusivamente este componente** — serviço e/ou comissão — nunca o prêmio.

Consequência para a análise: ao avaliar qualquer modelo, **não trate o prêmio como receita do canal nem da Now**. O "fluxo financeiro" e a margem se resolvem sobre a parcela de serviço. Um contrato que faça a Now (ou a agência) emitir NF sobre o valor do prêmio, ou que trate o prêmio como revenda, **descaracteriza a operação de seguro** → 🔴. Isto também explica por que a "lacuna fiscal" aparente (o contrato não detalhar NF do prêmio) costuma ser correta por desenho — o ponto a cobrar é apenas que o instrumento **documente a NF de serviço da Now** (destinatário, código de serviço, ISS) e o estorno dessa parcela em cancelamento.

---

## B2C — Venda direta
A Now cobra, emite NF e atende. Não há canal. Contratos de parceria raramente são B2C; se um contrato "de parceria" descreve fluxo B2C puro, provavelmente o canal é apenas gerador de lead/afiliado (remunerado por indicação), e o ponto a checar é se a remuneração é por indicação (sem manuseio de prêmio) e se não há promessa indevida ao consumidor.

**Risco característico:** baixo no fluxo; atenção apenas a divulgação feita pelo afiliado (uso de marca, número SUSEP no BR).

---

## B2B Var.1 — Agência cobra em trânsito, Now transaciona e emite NF só no Net
A agência **recebe o dinheiro do consumidor**, mas **a troca financeira com a Now e a NF da Now são ambas apenas sobre o valor Net** (o serviço da Now). A agência **não emite NF** e atua como **mero intermediário/conduto**. O footprint fiscal e financeiro da Now **para no Net** — o bruto e qualquer markup da agência **não entram na escrituração da Now**.

**Markup da agência é responsabilidade exclusiva dela:** se a agência decidir cobrar do consumidor acima do Net, é dela a responsabilidade de **criar o fluxo** e de tratar os valores recebidos como **passivo** ("valor recebido mas devido à Now") até o repasse, montando por conta própria a forma de extrair/documentar o seu markup. **A Now apenas orienta** como a movimentação deveria ocorrer — não executa nem se responsabiliza pela escrituração da agência.

**Por que existe — eficiência tributária da agência:** estruturar como **repasse** (a agência é conduto, não revendedora) evita que a agência seja tributada como se a receita do voucher fosse dela. O preço do arranjo é que **a Now assume conscientemente o risco de inadimplência** do repasse: assina-se contrato de responsabilidade da agência em repassar, mas o risco de não-repasse fica com a Now. **Isto é trade-off do modelo, não defeito.**

**Riscos e pontos de atenção:**
- 🟡 **Risco de crédito assumido pela Now:** Net reconhecido dependendo do repasse de terceiro. Mitigar com prazo curto, garantia e gatilho de suspensão — não eliminar (é da natureza do modelo).
- 🔴 **PLD-FT e segregação:** a agência detém recursos em trânsito (passivo devido à Now) → exigir conta/segregação e declaração de que cobra **em nome e por conta da Now**, jamais como vendedora.
- 🔴 **Orientação não basta — tem que ser obrigação + auditoria:** como a Now "só orienta" o tratamento do markup/passivo, mas pelo contrato upstream **continua responsável por toda a arrecadação perante a WMM/Sabemi**, escrituração errada da agência (markup como receita própria, comingling) pode respingar na Now. O contrato de Substabelecimento (Anexo 5) deve **obrigar** a agência ao tratamento correto (passivo, segregação) e dar à Now **direito de auditoria** — não apenas "orientar".
- 🟡 **Transparência ao consumidor (CDC):** se a agência adiciona markup, avaliar se isso precisa ser informado ao consumidor (o contrato upstream exige divulgação da remuneração — Cl. 2.1.28).

**Cláusulas que TÊM de existir no Substabelecimento da agência:** repasse do Net em prazo curto e fixo (≤5 dias úteis); tratamento dos valores recebidos como passivo devido à Now + segregação; declaração de que a agência é mero intermediário (não revendedora) e cobra em nome e por conta da Now; alocação do risco de inadimplência (a Now o assume → exigir garantia/caução); obrigação de escrituração correta do eventual markup como responsabilidade da agência; direito de auditoria da Now; formalização como Substabelecida (Anexo 5).

---

## B2B Var.2 — Agência cobra e emite NF ao consumidor; Now emite NF à agência
A agência **vende ao consumidor com NF própria** e repassa à Now a Tarifa Net. A **Now emite NF contra a agência** (a Now vendeu para a agência, a agência revende). É um modelo de **revenda/atacado**.

**Risco característico — "quem vende seguro?":**
- No **BR**, isto é o ponto crítico: seguro **não é revendido como mercadoria**. Se o produto é seguro SUSEP (Sabemi), a agência não pode "comprar e revender apólice"; a distribuição precisa se dar via canal habilitado (corretora/representante) e a remuneração via corretagem/comissão, não via revenda. Var.2 em produto **seguro BR** acende 🔴 — pode descaracterizar a operação. Var.2 tende a ser viável quando o objeto é **assistência (ARG)**, que é serviço e pode ser revendido.
- Dupla emissão de NF (Now→agência e agência→consumidor) gera **dupla incidência** se mal estruturada; verificar códigos de serviço, base e se há cumulatividade.
- Responsabilidade ao consumidor é da agência (ela emitiu a NF) — mas o produto/atendimento é Now. Definir quem responde por falha de cobertura, reembolso e arrependimento.

**Cláusulas que TÊM de existir:** definição do objeto (serviço de assistência, não "apólice"); responsabilidade da agência perante o consumidor; back-to-back de obrigações (a agência só pode prometer o que a Now entrega); cláusula fiscal com códigos de serviço de cada NF; tratamento de reembolso/arrependimento (a agência reembolsa o consumidor e a Now credita a agência?).

---

## B2B Var.3 — Now cobra e emite NF ao consumidor; Now paga comissão; agência emite NF à Now
A Now **cobra do consumidor e emite a NF ao consumidor**. A agência atua como **intermediária/agenciadora** e recebe **comissão**, emitindo **NF de serviço contra a Now**. É o modelo clássico de **agenciamento/corretagem**.

**Risco característico — habilitação e teto de comissão:**
- **BR/seguro:** comissão sobre seguro pressupõe **canal habilitado** (corretora registrada SUSEP, ou figura de representante de seguros nos termos da Res. CNSP). Pagar "comissão de seguro" a quem não é habilitado é irregular. A comissão também não pode exceder o **teto homologado** do produto. 🔴 se a contraparte não for habilitada.
- A NF da agência contra a Now precisa do **código de serviço correto** (corretagem/agenciamento) — erro aqui gera glosa e risco fiscal.
- Vantagem do modelo: caixa e NF ao consumidor ficam com a Now (sem trânsito de terceiros), o que **elimina o risco de Var.1**. É o modelo mais limpo no BR quando o canal é habilitado.

**Cláusulas que TÊM de existir:** comprovação de habilitação do canal (BR); percentual de comissão dentro do teto; fato gerador da comissão (emissão? pagamento do consumidor? sinistro?); estorno de comissão em caso de cancelamento/arrependimento; NF de serviço como condição de pagamento.

---

## Como escolher quando o contrato não diz claramente
Pergunte ao usuário **duas perguntas que resolvem 90% da classificação**:
1. **Quem recebe o dinheiro do consumidor** — Now ou agência?
2. **Quem emite a NF ao consumidor** — Now ou agência?

Combine: dinheiro Now + NF Now = B2C ou Var.3 (distinção: há comissão paga à agência? então Var.3). Dinheiro agência + NF Now = Var.1. Dinheiro agência + NF agência = Var.2. Se o usuário não souber responder, **a lacuna é do contrato** — registre como risco 🔴 (contrato que não define caixa e fato fiscal é inexecutável) e peça definição antes de concluir.
