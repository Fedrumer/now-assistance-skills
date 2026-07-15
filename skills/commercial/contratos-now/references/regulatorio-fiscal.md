# Camada Regulatória e Fiscal — BR (SUSEP/Sabemi) vs ARG (Assistência)

A mesma cláusula pode ser saudável no ARG e irregular no BR. Sempre identifique o regime antes de aplicar esta camada.

---

## BR — Seguro viagem SUSEP via Sabemi

**Natureza:** seguro regulado pela SUSEP/CNSP, subscrito pela seguradora (Sabemi). A Now atua como **sub-representante** na cadeia de distribuição — não é a seguradora. Isso limita o que a Now pode delegar a um canal: a Now não pode conceder a terceiros poderes que ela própria não detém perante a Sabemi.

**Distribuição e remuneração:**
- A distribuição de seguro no BR exige **canal habilitado**: corretora de seguros registrada na SUSEP, ou a figura do **representante de seguros** (Res. CNSP 297/2013 e normas correlatas), com regras próprias de remuneração e responsabilidade.
- **Comissão/corretagem** só é devida a canal habilitado. Pagar "comissão de seguro" (Var.3) a quem não é corretora/representante habilitado é irregular → 🔴.
- A comissão não pode exceder o **teto homologado** do produto. Cruze com `pricing-now`/`cotacao-now` para o teto vigente.
- **Revenda de seguro como mercadoria não existe** (impacto direto na Var.2): se o objeto é seguro Sabemi, a agência não "compra e revende apólice". Var.2 em produto seguro BR descaracteriza a operação. Var.2 só costuma fechar quando o objeto é assistência.

**Tributação (seguro BR):** IOF (alíquota de seguro), PIS e COFINS incidem na operação de seguro; a perna de serviço/intermediação (comissão) sofre ISS. NF de comissão (Var.3) precisa do código de serviço correto. Não confundir a base do prêmio com a base do serviço.

**Divulgação:** toda peça de divulgação de seguro deve trazer o **número do processo SUSEP** do produto e não pode prometer cobertura além das **Condições Gerais homologadas**. Ausência do número SUSEP em peça do canal → 🔴.

**Direito de arrependimento:** venda à distância/fora do estabelecimento dá ao consumidor **7 dias** para desistir (CDC art. 49), com devolução dos valores. O contrato precisa endereçar **quem devolve** (depende do modelo — quem cobrou) e o **estorno** de comissão (Var.3) ou Tarifa Net (Var.1/Var.2).

**Sinistro / intake — pendência regulatória conhecida:** há um item em aberto na Now — verificar com **Sabemi/jurídico** se as **Condições Gerais** podem ser alteradas para incluir `reembolsonow@worldmedicalcare.com` como canal oficial de aviso/reembolso, e se a **SUSEP admite delegação do intake (aviso/regulação) de sinistro ao operador**. Em qualquer contrato de parceria que tente rotear aviso de sinistro ou reembolso por um canal/operador, **sinalize esta pendência como condição** — não afirme que "pode": a delegação de atos de regulação de sinistro em seguro é sensível e depende da seguradora e da norma. Trate como 🔴/condição suspensiva até confirmação.

---

## ARG — Assistência ao viajante (não seguro)

**Natureza:** **assistência**, não seguro. Regulação flexível. Voucher em **USD**. Por ser serviço (e não apólice), admite:
- **Tarifa livre** — pricing dinâmico, bundles, testes A/B, descontos (sem teto homologado).
- **Revenda** — Var.2 é viável: a agência pode contratar a assistência da Now e revender ao consumidor com NF própria, porque é serviço, não seguro.
- Ausência da carga tributária de seguro do BR (sem IOF de seguro); aplicar a tributação local de serviço de assistência.

**Cuidados ARG:**
- **Câmbio:** voucher em USD — definir no contrato a regra de câmbio do repasse e **quem assume a variação** entre venda e repasse.
- **Não vender assistência como "seguro":** divulgação não pode afirmar que é seguro nem prometer cobertura de apólice. A natureza de assistência muda exclusões e o regime de reembolso (prazo de reembolso pós-voucher).
- **Proteção de dados:** Ley 25.326 aplicável; mais a transferência internacional de dados, já que a operação cruza BR↔ARG. Definir papéis e base de tratamento.

---

## Quadro comparativo rápido

| Tema | BR (Sabemi/SUSEP) | ARG (Assistência) |
|---|---|---|
| Natureza | Seguro regulado | Serviço de assistência |
| Pricing | Tabela homologada, sem liberdade | Tarifa livre, bundles, A/B |
| Moeda | BRL | USD (definir câmbio do repasse) |
| Revenda (Var.2) | ❌ descaracteriza seguro | ✅ viável (é serviço) |
| Comissão (Var.3) | Só a canal habilitado, ≤ teto | Livre, negociável |
| Divulgação | Nº processo SUSEP obrigatório | Não afirmar "seguro" |
| Tributos | IOF + PIS + COFINS (+ISS no serviço) | Tributação local de serviço |
| Arrependimento | 7 dias (CDC art. 49) | Conforme termos/consumidor local |
| Proteção de dados | LGPD | Ley 25.326 + transferência internacional |
| Intake de sinistro | Delegação ao operador = pendência SUSEP/Sabemi | Operacional, sem regulação de seguro |

Quando o contrato misturar os dois regimes (parceria que vende BR **e** ARG), **separe a análise por regime** — cláusulas comuns (dados, marca, confidencialidade) podem ser unificadas, mas fluxo financeiro, fiscal, comissão e divulgação têm de ser tratados em trilhas distintas.

---

## Proteção de dados — padrão interno Now Assistance (LGPD)

Referência: Política de Privacidade Now Assistance (versão vigente 2025).

**Controladora:** Now Assistance LTDA · CNPJ 48.113.701/0001-63 · Rua dos Pinheiros 498, Pinheiros, SP.
**DPO:** dpo@nowassistance.com · prazo de resposta aos titulares: 15 dias.

**Dados coletados pela Now nos seus processos (referência para exigir equivalência nos canais):**
- Cadastro/compra: nome, CPF, nascimento, contato, endereço, dados de viagem, passaporte quando aplicável, dados de pagamento (processados por terceiros).
- Atendimento/sinistro: identificação, localização, dados de saúde estritamente necessários.
- Marketing: nome e e-mail (somente com consentimento).
- Navegação: IP, dispositivo, páginas, preferências (cookies).

**Bases legais usadas pela Now:** execução de contrato · proteção da vida/incolumidade física (emergências) · obrigação legal/regulatória · legítimo interesse (segurança, antifraude) · consentimento (marketing, cookies não essenciais).

**Transferência internacional:** ocorre para atendimento no exterior e infraestrutura tecnológica. Salvaguardas LGPD aplicadas (cláusulas contratuais, medidas de segurança).

**Retenção:** mínimo necessário ao contrato + cumprimento legal/regulatório + exercício de direitos → depois eliminação ou anonimização. Prazo mínimo de referência do setor: 10 anos (alinhado ao contrato WMM-Now, Cl. 11.2).

**Segurança mínima exigida internamente:** criptografia, controle de acesso, monitoramento, testes de segurança, backup e treinamento.

**Incidente (breach):** notificação interna da Now a parceiros/seguradora em 48h — espelhar essa exigência nos contratos de canal.

**Crianças e adolescentes:** tratamento apenas quando necessário + consentimento do responsável legal.

**Padrão para contratos de canal (o que exigir da contraparte):**
Todo contrato de parceria que implique envio de dados de titulares à Now deve incluir:
1. Identificação do papel da contraparte: **operador** (processa em nome da Now) ou **controlador independente** (coletou com finalidade própria). Operador exige DPA; controlador independente exige base legal própria para o repasse.
2. Obrigação de medidas de segurança equivalentes às da Now.
3. Notificação de incidente em ≤48h.
4. Retenção alinhada ao contrato principal; eliminação ou devolução no encerramento.
5. Proibição de uso dos dados para finalidade diversa do objeto do contrato.
6. Para dados de saúde: base legal específica declarada (normalmente execução de contrato/proteção da vida) — nunca tratar como dado comum.
7. Se houver menores: consentimento do responsável legal como condição de adesão.
