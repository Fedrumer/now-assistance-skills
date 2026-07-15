#!/bin/bash
# setup-repo.sh — Inicializa repositório de skills da Now Assistance

set -e

echo "🚀 Inicializando repositório: now-assistance-skills"
echo ""

# Verificar se está no repositório
if [ ! -d ".git" ]; then
    echo "❌ Erro: Este script deve ser executado na raiz do repositório"
    exit 1
fi

# 1. Criar estrutura de diretórios
echo "📁 Criando estrutura de diretórios..."
mkdir -p skills/{pricing,brand-and-content,commercial,operations}
mkdir -p .github/workflows
echo "✅ Diretórios criados"

# 2. Copiar GitHub Actions workflow
echo "⚙️  Configurando GitHub Actions..."
if [ -f ".github-workflows-sync-skills.yml" ]; then
    cp .github-workflows-sync-skills.yml .github/workflows/sync-skills.yml
    echo "✅ Workflow instalado: .github/workflows/sync-skills.yml"
else
    echo "⚠️  .github-workflows-sync-skills.yml não encontrado — pule este passo se estiver criando"
fi

# 3. Tornar script executável
chmod +x sync-skills.py
echo "✅ sync-skills.py é executável"

# 4. Criar .sync-log.json inicial
if [ ! -f ".sync-log.json" ]; then
    cat > .sync-log.json << 'EOF'
{
  "last_sync": null,
  "skills": {}
}
EOF
    echo "✅ Arquivo de log criado: .sync-log.json"
fi

# 5. Primeira sincronização (opcional)
echo ""
echo "🔄 Deseja fazer a primeira sincronização de skills agora? (s/n)"
read -r response

if [ "$response" = "s" ] || [ "$response" = "S" ]; then
    echo "📤 Sincronizando skills..."
    python sync-skills.py --push --message "chore: initial skills sync"
    echo "✅ Primeira sincronização concluída"
else
    echo "⏭️  Pule este passo por enquanto"
    echo "   Quando quiser sincronizar, execute:"
    echo "   → python sync-skills.py --push"
fi

# 6. Resumo
echo ""
echo "═══════════════════════════════════════════════════════════"
echo "✨ Setup concluído!"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "📚 Próximos passos:"
echo "1. Ver documentação: cat SETUP.md"
echo "2. Sincronizar skills: python sync-skills.py --push"
echo "3. Ver status: python sync-skills.py --status"
echo ""
echo "🔗 Repositório: https://github.com/Fedrumer/now-assistance-skills"
echo ""
