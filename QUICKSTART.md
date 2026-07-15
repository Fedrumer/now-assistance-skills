# 🚀 Quick Start: Sincronização de Skills

## 1️⃣ Primeira Vez (Setup)

### No seu computador:

```bash
# Clone o repositório
git clone https://github.com/Fedrumer/now-assistance-skills.git
cd now-assistance-skills

# Configure o repositório
bash setup-repo.sh

# Escolha uma opção:
# - Digite 's' para fazer primeira sincronização agora
# - Ou deixe para depois
```

---

## 2️⃣ Uso Contínuo

### Você edita skills em Claude normalmente.
### De tempos em tempos, sincronize com GitHub:

```bash
# Sincronização manual (recomendado para controle)
python sync-skills.py --push --message "Update brand-now guidelines"

# Ou deixe automático (GitHub Actions toda noite)
```

---

## 3️⃣ Verificar Status

```bash
# Ver último sync
python sync-skills.py --status

# Ver histórico git
git log --oneline | head -20
```

---

## 🔐 Configurar Token GitHub (primeira vez)

Se o script pedir credenciais:

```bash
# Opção 1: Token (copie e cole)
# GitHub → Settings → Developer settings → Personal access tokens
# Cole o token quando git pedir "Username"
# Leave password blank, paste token when asked

# Opção 2: SSH (mais seguro para futuro)
git remote set-url origin git@github.com:Fedrumer/now-assistance-skills.git
# Precisa ter SSH key adicionada em GitHub Settings
```

---

## ✅ Checklist Setup

- [ ] Repository clonado em `/home/claude/now-assistance-skills`
- [ ] `bash setup-repo.sh` executado
- [ ] Diretórios criados: `skills/{pricing,brand-and-content,commercial,operations}`
- [ ] `.github/workflows/sync-skills.yml` instalado (GitHub Actions)
- [ ] Primeira sincronização concluída ou agendada
- [ ] Token GitHub adicionado (se usar manual) ou SSH configurado

---

## 💡 Exemplo de Uso

```bash
# Você editor skill "pricing-now" em Claude
# Faz uma melhoria na documentação

# Depois, no terminal:
cd now-assistance-skills
python sync-skills.py --push --message "Clarify group discount calculations"

# ✅ Feito! Mudança está no GitHub
# Histórico fica em .sync-log.json
```

---

## 📖 Documentação Completa

Veja `SETUP.md` para troubleshooting, configuração avançada e GitHub Actions manual.

---

## ❓ Dúvidas Rápidas

**P: E se eu esquecer de sincronizar?**
- Se usar GitHub Actions (automático), nenhum problema — sincroniza toda noite
- Se usar manual, basta executar quando lembrar — Git rastreia as mudanças

**P: Posso editar skills diretamente no GitHub?**
- Sim, mas não é recomendado — edite em Claude, sincronize para GitHub

**P: Preciso de internet pra sincronizar?**
- Sim, só pra fazer push. Edições em Claude funcionam offline

**P: Posso compartilhar este repositório com o time?**
- Repositório é privado por padrão. Configure em GitHub Settings se quiser adicionar membros

---

**Pronto!** Você está apto a sincronizar skills com GitHub 🎉
