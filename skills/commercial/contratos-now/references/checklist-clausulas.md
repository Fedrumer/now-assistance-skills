# Checklist de Cláusulas — Eixos, Red Flags e Redação Saudável

Avalie cada eixo perguntando sempre: **"isto é coerente com o modelo classificado (B2C/Var.1/Var.2/Var.3) e com o regime (BR/ARG)?"**. Para cada eixo: o que checar → red flags → como deveria estar.

---

## 1. Fluxo financeiro e repasse
**Checar:** sentido do dinheiro (consumidor→agência→Now? ou consumidor→Now→comissão→agência?); prazo de repasse/pagamento; quem assume inadimplência do consumidor; conciliação; moeda (BRL no BR; USD no ARG, com regra de câmbio e quem assume variação).
**Red flags:** 🔴 repasse sem prazo definido ou prazo longo (>15 dias) em Var.1/Var.2 — a Now financia a agência e carrega risco de crédito. 🔴 ausência de segregação dos valores em trânsito (Var.1). 🟡 silêncio sobre quem arca com a variação cambial (ARG). 🟡 ausência de cláusula de conciliação/auditoria.
**Saudável:** "A Agência repassará a Tarifa Net em até [5] dias úteis da cobrança, em conta indicada pela Now, mantendo os valores segregados e disponibilizando relatório de conciliação. O atraso superior a [X] dias suspende automaticamente novas emissões."

## 2. Emissão de NF e incidência tributária
**Checar:** primeiro separe os componentes do voucher — **prêmio** (venda direta da Seguradora, documentado por Bilhete em nome da Sabemi, IOF/tributos de seguro na esfera dela; ninguém na cadeia emite NF própria sobre o prêmio) vs **serviço/comissão** (única parcela sobre a qual a **Now emite NF**). Depois: quem emite a NF de serviço, para quem (consumidor na Var.1; agência na Var.2; intercompany Now↔agência na Var.3); código de serviço (ISS); base de cálculo. Coerência NF × modelo.
**Red flags:** 🔴 Now ou agência emitindo NF **sobre o valor do prêmio** (trata seguro como receita/revenda — descaracteriza a operação). 🔴 Var.2 com produto **seguro BR** (revenda de seguro). 🟡 na Var.1, a troca financeira e a NF da Now devem ficar **só no Net**; o markup da agência é responsabilidade dela (tratado como passivo devido à Now), com a Now apenas orientando — checar se o contrato obriga a agência a esse tratamento e dá auditoria à Now. 🟡 ausência de cláusula documentando a NF de serviço (destinatário, código, ISS) e o estorno dessa parcela em cancelamento. 🟡 código de serviço genérico/errado na NF de comissão (Var.3).
**Saudável:** cláusula que (i) reconhece o prêmio como venda direta da Seguradora apenas mediada, (ii) fixa que a NF da Now cobre só serviço/comissão, com destinatário e código de serviço, (iii) condiciona pagamento à NF correta, (iv) prevê estorno da parcela de serviço em arrependimento/cancelamento.

## 3. Obrigações das partes
**Checar:** simetria; obrigações claras e mensuráveis; back-to-back (a agência só promete ao consumidor o que a Now entrega); vedação de promessa indevida de cobertura.
**Red flags:** 🔴 obrigações unilaterais pesando sobre a Now. 🟡 obrigações vagas ("envidar melhores esforços") sem métrica. 🔴 agência autorizada a alterar coberturas/condições do produto.
**Saudável:** lista objetiva por parte; cláusula de "a Agência não pode oferecer cobertura, prazo ou condição além dos definidos pela Now/seguradora".

## 4. Tratamento e fornecimento de dados para o voucher
**Checar:** quais dados o canal deve enviar para emissão (nome, CPF, data de nascimento, contato, endereço, dados de viagem — base de elegibilidade e tarifação; passaporte quando aplicável); formato e prazo; responsabilidade por exatidão; papéis LGPD (BR) / Ley 25.326 (ARG); segurança, retenção, eliminação, notificação de incidente; transferência internacional (Now opera BR e ARG, e pode transmitir dados ao exterior para viabilizar atendimento).

**Papéis LGPD na Now (referência interna — Política de Privacidade Now Assistance):**
- **Controladora:** Now Assistance LTDA (CNPJ 48.113.701/0001-63), Rua dos Pinheiros 498, Pinheiros, SP.
- **DPO/contato:** dpo@nowassistance.com · prazo de resposta: 15 dias.
- **Operadores típicos:** seguradora parceira (Sabemi), centrais de assistência, rede de prestadores médicos, fornecedores de tecnologia e meios de pagamento.
- **Bases legais aplicadas pela Now:** execução de contrato (emissão do plano, atendimento, reembolso); proteção da vida/incolumidade física (emergências); obrigação legal/regulatória; legítimo interesse (segurança, antifraude); consentimento (marketing, cookies não essenciais).
- **Dados sensíveis:** saúde — coletados apenas quando estritamente necessários ao atendimento/sinistro.
- **Transferência internacional:** ocorre para atendimento no exterior e infraestrutura tecnológica; adota salvaguardas LGPD (cláusulas contratuais, medidas de segurança).
- **Retenção:** apenas pelo tempo necessário ao contrato, cumprimento legal/regulatório e exercício de direitos; depois, eliminação ou anonimização.
- **Crianças:** tratamento apenas quando necessário + consentimento do responsável legal.

**Como usar na análise de contrato:** quando o canal (agência, comparador, OTA) envia dados de segurados à Now, o **canal é operador** (processa em nome da Now/Sabemi) ou **controlador independente** (se coletou os dados com finalidade própria antes de repassar). A distinção importa: operador precisa de DPA (Data Processing Agreement) com as condições da Now; controlador independente precisa ter base legal própria para o repasse. Exigir que o contrato classifique explicitamente o papel e imponha obrigações simétricas às da Now com seus operadores.

**Red flags:** 🔴 ausência de cláusula de proteção de dados / definição de papéis. 🔴 canal envia dado errado (CPF, idade) e contrato não atribui responsabilidade pela emissão indevida do voucher. 🔴 dados de saúde coletados pelo canal sem base legal explícita. 🟡 retenção indefinida ou superior ao prazo da Now. 🟡 silêncio sobre incidente/breach (Now exige notificação em 48h — espelhar nos contratos de canal). 🟡 transferência internacional sem salvaguardas declaradas. 🟡 dados de menores sem menção a consentimento do responsável.
**Saudável:** anexo de dados (campos obrigatórios, formato, prazo), papel do canal (operador ou controlador) definido, responsabilidade pela exatidão dos dados que o canal origina, prazo de notificação de incidente ≤48h (alinhado à prática interna da Now), base legal de tratamento declarada, cláusula de retenção alinhada ao contrato principal, e exigência de medidas de segurança equivalentes às da Now (criptografia, controle de acesso).

## 5. Regras de divulgação e uso de marca
**Checar:** quem aprova peças; uso de marca Now (e Sabemi, no BR); disclaimers obrigatórios; vedação de afirmar "seguro" quando é assistência (ARG) e vice-versa.
**Red flags:** 🔴 **BR**: peça de divulgação sem número de processo SUSEP do produto. 🔴 canal divulgando assistência ARG como "seguro" ou seguro BR fora das condições homologadas. 🟡 uso livre de marca sem aprovação prévia.
**Saudável:** aprovação prévia por escrito das peças; obrigação de incluir número de processo SUSEP (BR); proibição de descaracterizar a natureza do produto; licença de marca limitada, revogável e não exclusiva.

## 6. SLAs e níveis de serviço
**Checar:** tempos mensuráveis (cotação→emissão, envio de dados, intake/encaminhamento de sinistro, suporte); responsável por cada SLA; consequência do descumprimento.
**Red flags:** 🟡 SLA sem métrica ou sem consequência (decorativo). 🔴 SLA que atribui à Now obrigação de atendimento que depende do operador/seguradora sem repasse da condição.
**Saudável:** tabela de SLA com indicador, meta, janela de medição e consequência (crédito/penalidade) proporcional.

## 7. Multas e penalidades
**Checar:** proporcionalidade, mutualidade, teto, vínculo com gravidade; multa de rescisão vs. multa por descumprimento; juros/correção.
**Red flags:** 🔴 multa unilateral só contra a Now. 🔴 multa desproporcional (ex.: penalidade que excede a margem da operação). 🟡 cumulação de multa + perdas e danos sem teto.
**Saudável:** penalidades simétricas, proporcionais ao dano, com teto agregado (ex.: limitado ao valor repassado nos últimos [3] meses), e gradação por gravidade.

## 8. Direito de desistência / arrependimento
**Checar:** **BR — direito de arrependimento de 7 dias (CDC art. 49)** em venda à distância/fora do estabelecimento; fluxo de reembolso; **quem reembolsa o consumidor em cada modelo** (interage com o fluxo de caixa!); estorno de comissão (Var.3) ou de Tarifa Net (Var.1/Var.2).
**Red flags:** 🔴 contrato silencia sobre arrependimento de 7 dias no BR. 🔴 modelo em que a agência detém o caixa (Var.1/Var.2) mas o contrato não diz quem devolve ao consumidor nem como a Now é acertada. 🟡 estorno de comissão não previsto (Var.3) — risco de comissão paga sobre venda desfeita.
**Saudável:** cláusula que reconhece o prazo legal, define o agente do reembolso conforme o modelo (quem cobrou devolve), e prevê estorno proporcional de comissão/Tarifa Net e prazo de acerto entre as partes.

## 9. Responsabilidade e riscos jurídicos
**Checar:** exclusividade; prazo e renovação; rescisão (motivada/imotivada, aviso prévio); cessão/subcontratação; limitação de responsabilidade e indenização; confidencialidade; não aliciamento; **foro e lei aplicável** (relevante por Now operar BR e ARG — definir foro por regime e moeda da obrigação); anticorrupção/compliance.
**Red flags:** 🔴 exclusividade ampla sem contrapartida de volume mínimo. 🔴 ausência de limitação de responsabilidade da Now. 🔴 foro/lei indefinidos em contrato cross-border. 🟡 renovação automática sem janela de saída; 🟡 cessão livre a terceiros.
**Saudável:** prazo determinado + renovação com janela de denúncia; rescisão por descumprimento com cura; limitação de responsabilidade ao valor da operação; foro definido por regime; confidencialidade e LGPD; cláusula anticorrupção.

---

## Heurística de priorização (como ordenar os achados)
1. **🔴 Crítico** — inviabiliza ou descaracteriza a operação, ou cria risco regulatório/fiscal direto: incoerência caixa×NF (Var.1), revenda de seguro BR (Var.2), comissão a canal não habilitado (Var.3), ausência de número SUSEP na divulgação BR, omissão de proteção de dados.
2. **🟡 Atenção** — onera ou expõe a Now mas é negociável: prazos de repasse longos, SLA decorativo, multa assimétrica, renovação automática.
3. **🟢 OK** — coerente; registrar para o usuário ter o quadro completo.
Sempre amarre cada achado a **impacto concreto** ("isto faz a Now reconhecer receita sem caixa") e a **redação sugerida**.
