# Now Assistance Skills Repository

Repositório centralizado de **skills da Now Assistance** — um conjunto de especialistas em Claude que cobrem pricing, brand, conteúdo, conformidade, sinistros e inteligência competitiva.

## 📚 Estrutura

```
skills/
├── pricing/           # Precificação, atuária, cotações
├── brand-and-content/ # Brand, copy, redes sociais
├── commercial/        # Contratos, benchmark, RFPs
└── operations/        # Sinistros, atendimento
```

## 🎯 Domínios & Skills

### Pricing
- **`pricing-now`** — Estratégia de preço, tabelas, composição de prêmio
- **`atuario-now`** — Sinistralidade, IBNR, modelagem preditiva
- **`cotacao-now`** — Motor de cotação individual + conversão

### Brand & Content
- **`brand-now`** — Identidade visual, padrão de cor, tipografia, tom de voz
- **`copywrite-now`** — Copy comercial, anúncios, CTAs, landing pages
- **`social-now`** — Posts Instagram/LinkedIn, campanhas, calendário

### Commercial
- **`benchmark-now`** — Inteligência competitiva, preços dos concorrentes
- **`contratos-now`** — Análise jurídica, modelos de distribuição
- **`solicitar-cotacao-now`** — Intake comercial de oportunidades de parceria

### Operations
- **`sinistro-now`** — Análise de casos de atendimento, sinistros

---

## 🚀 Uso

### Como Claude Usa Estas Skills

Cada skill é ativada **automaticamente** quando você menciona seu contexto:

```
Você: "Preciso de um post Instagram para a campanha de grupos"
→ Claude ativa: brand-now + social-now + copywrite-now

Você: "Analisa esse contrato com a agência X"
→ Claude ativa: contratos-now (+ pricing-now se necessário)

Você: "Quanto cobrar de comissão para esse canal?"
→ Claude ativa: pricing-now + cotacao-now
```

### Como Contribuir

1. **Edite skills em Claude.ai** — Claude lê/modifica skills automaticamente
2. **Sincronize com GitHub:**
   ```bash
   python sync-skills.py --push --message "sua descrição"
   ```
3. **Ou configure automático:** GitHub Actions sincroniza toda noite

---

## 📋 Setup Inicial

Veja [SETUP.md](./SETUP.md) para:
- ✅ Criar GitHub token
- ✅ Configurar sincronização local ou automática
- ✅ Validar estrutura de diretórios
- ✅ Troubleshooting

---

## 📊 Versioning & History

Cada skill tem um histórico em `.sync-log.json`:

```bash
# Ver status
python sync-skills.py --status

# Ver commits
git log --oneline
```

**Último sync:** Ver em [`.sync-log.json`](./.sync-log.json)

---

## 🔄 Fluxo Recomendado

### Dia-a-dia
1. **Edite skills** em Claude normalmente
2. **Escreva ou responda em Claude** — use skills conforme necessário
3. **Nenhuma ação manual** — as mudanças ficam em Claude

### Sincronização com GitHub (escolha uma):

**Opção A — Manual** (controle total)
```bash
python sync-skills.py --push --message "Update pricing guidance for groups"
```

**Opção B — Automático** (GitHub Actions)
- Sincroniza **toda noite às 3am UTC**
- Ative em `.github/workflows/sync-skills.yml`

---

## 🛠️ Desenvolvimento

### Estrutura de uma Skill

```
skill-name/
├── SKILL.md        # Documentação (trigger, escopo, uso)
├── manifest.json   # Metadata (versão, tags, autor)
└── [arquivos auxiliares]
```

### Guidelines

- **Nome em português:** `pricing-now`, `brand-now`, etc
- **Descrição:** em português, clara e orientada ao trigger
- **Escopo:** uma responsabilidade bem definida
- **Integração:** coordena com outras skills via nome

---

## 🔐 Segurança

- ✅ Skills contêm **lógica e templates** — nenhum dado sensível
- ✅ Senhas, tokens, APIs: **nunca em skills** (use `.env` local)
- ✅ Repositório: **privado** (configure em GitHub Settings)
- ✅ Git: SSH key ou token pessoal (não commit credenciais)

---

## 📞 Suporte

Para dúvidas sobre:
- **Skills específicas** → Veja pasta correspondente + SKILL.md
- **Sincronização** → Veja [SETUP.md](./SETUP.md)
- **Estrutura do repo** → Veja seção Estrutura acima

---

## 📝 License

Uso interno Now Assistance. Todos os direitos reservados.

---

**Última atualização:** Verificar em [`.sync-log.json`](./.sync-log.json)
