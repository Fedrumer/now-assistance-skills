# Setup: Sincronização Automática de Skills

## 1. Criar Token GitHub

Vá em **GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)**

**Permissions necessárias:**
- `repo` (acesso completo a repositórios privados)
- `workflow` (permissão para GitHub Actions)

Crie o token e **guarde em local seguro**.

---

## 2. Clonar Repositório Localmente

```bash
git clone https://github.com/Fedrumer/now-assistance-skills.git
cd now-assistance-skills
```

---

## 3. Configurar Ambiente Local

### Opção A: Sincronização Manual (via script Python)

```bash
# Instalar dependências (apenas git + python 3.7+)
# Não há dependências externas — script puro

# Executar sincronização
python sync-skills.py --push --message "Atualização de pricing-now"

# Ver status
python sync-skills.py --status
```

### Opção B: GitHub Actions (Automático)

Se preferir que sincronize **automaticamente toda noite (3am UTC)**:

1. **Copie o workflow para o seu repo:**
   ```bash
   mkdir -p .github/workflows
   cp .github-workflows-sync-skills.yml .github/workflows/sync-skills.yml
   git add .github/workflows/sync-skills.yml
   git commit -m "chore: add sync workflow"
   git push
   ```

2. **Ative o GitHub Actions:**
   - Vá em repo → Actions → Ativar workflows

3. **Rode manualmente (primeira vez):**
   - Actions → Sync Skills to GitHub → Run workflow → Run

---

## 4. Configuração de Segurança

### Se usar script local (opção A):

```bash
# Git vai pedir token na primeira push — copie o token pessoal
# Ou configure SSH key (mais seguro)

# Com SSH:
git remote set-url origin git@github.com:Fedrumer/now-assistance-skills.git
```

### Se usar GitHub Actions (opção B):

- GitHub automaticamente usa `GITHUB_TOKEN` (seguro)
- Nenhuma configuração extra necessária

---

## 5. Estrutura Esperada no Repo

```
now-assistance-skills/
├── skills/
│   ├── pricing/
│   │   ├── pricing-now/
│   │   ├── atuario-now/
│   │   └── cotacao-now/
│   ├── brand-and-content/
│   │   ├── brand-now/
│   │   ├── copywrite-now/
│   │   └── social-now/
│   ├── commercial/
│   │   ├── benchmark-now/
│   │   ├── contratos-now/
│   │   └── solicitar-cotacao-now/
│   └── operations/
│       └── sinistro-now/
├── .github/
│   └── workflows/
│       └── sync-skills.yml
├── sync-skills.py
├── .sync-log.json (gerado automaticamente)
└── README.md
```

---

## 6. Fluxo de Uso

### Fluxo Manual:
```bash
# 1. Edite skills em Claude normalmente
# 2. No seu terminal (na pasta do repo):
python sync-skills.py --push --message "Update brand-now copy guidelines"

# 3. Commit + push automático
```

### Fluxo Automático (GitHub Actions):
```bash
# 1. Edite skills em Claude normalmente
# 2. GitHub Actions roda todo dia às 3am UTC
# 3. Skills sincronizadas automaticamente
# 4. Você vê o histórico em Actions → Sync Skills to GitHub
```

---

## 7. Verificar Sincronização

```bash
# Ver último sync
python sync-skills.py --status

# Ver histórico no Git
git log --oneline | grep "sync\|chore"

# Ver no GitHub
# Repo → Commits → filtra por "sync"
```

---

## 8. Troubleshooting

### Erro: "fatal: could not read Username for 'github.com'"
```bash
# Configure token em cache:
git config credential.helper cache
git push
# Copie seu GitHub token quando pedir
```

### Erro: "Permission denied (publickey)"
```bash
# Gere SSH key se ainda não tem:
ssh-keygen -t ed25519 -C "seu-email@example.com"
cat ~/.ssh/id_ed25519.pub
# Adicione em GitHub → Settings → SSH Keys
```

### Script não encontra skills
```bash
# Verifique que /mnt/skills/user/ existe:
ls -la /mnt/skills/user/

# Se não existe, as skills ainda não foram criadas no seu workspace
```

---

## 9. Próximos Passos

- [ ] Criar token GitHub
- [ ] Clonar repo localmente
- [ ] Escolher fluxo (manual ou automático)
- [ ] Primeira sincronização
- [ ] Validar estrutura no repo
- [ ] Ativar GitHub Actions (se aplicável)
