#!/usr/bin/env python3
"""
Sync script: Sincroniza skills de /mnt/skills/user/ para GitHub
Uso: python sync-skills.py --push [--message "descrição da mudança"]
"""

import os
import sys
import json
import shutil
import subprocess
from pathlib import Path
from datetime import datetime
import argparse
import hashlib

# Configuração
SKILLS_SOURCE = Path("/mnt/skills/user")
REPO_ROOT = Path.cwd()
SKILLS_DEST = REPO_ROOT / "skills"
SYNC_LOG = REPO_ROOT / ".sync-log.json"
GITHUB_REPO = "https://github.com/Fedrumer/now-assistance-skills"

# Mapeamento de domínios das skills
SKILL_DOMAINS = {
    "pricing-now": "pricing",
    "atuario-now": "pricing",
    "cotacao-now": "pricing",
    "benchmark-now": "commercial",
    "contratos-now": "commercial",
    "solicitar-cotacao-now": "commercial",
    "brand-now": "brand-and-content",
    "copywrite-now": "brand-and-content",
    "social-now": "brand-and-content",
    "sinistro-now": "operations",
}


def get_skill_domain(skill_name):
    """Determina o domínio da skill"""
    return SKILL_DOMAINS.get(skill_name, "other")


def calculate_hash(path):
    """Calcula SHA256 de um arquivo ou diretório"""
    sha256_hash = hashlib.sha256()
    
    if path.is_file():
        with open(path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
    else:
        for file in sorted(path.rglob("*")):
            if file.is_file():
                with open(file, "rb") as f:
                    for byte_block in iter(lambda: f.read(4096), b""):
                        sha256_hash.update(byte_block)
    
    return sha256_hash.hexdigest()


def load_sync_log():
    """Carrega histórico de sincronização"""
    if SYNC_LOG.exists():
        with open(SYNC_LOG, "r") as f:
            return json.load(f)
    return {"last_sync": None, "skills": {}}


def save_sync_log(log_data):
    """Salva histórico de sincronização"""
    with open(SYNC_LOG, "w") as f:
        json.dump(log_data, f, indent=2)


def sync_skills_to_github(message=None):
    """Sincroniza skills para o repositório GitHub"""
    print("🔄 Iniciando sincronização de skills...")
    
    if not SKILLS_SOURCE.exists():
        print(f"❌ Erro: {SKILLS_SOURCE} não encontrado")
        return False
    
    # Criar estrutura de diretórios por domínio
    log_data = load_sync_log()
    changes = []
    
    for skill_path in sorted(SKILLS_SOURCE.iterdir()):
        if not skill_path.is_dir():
            continue
        
        skill_name = skill_path.name
        domain = get_skill_domain(skill_name)
        dest_path = SKILLS_DEST / domain / skill_name
        
        # Calcular hash
        current_hash = calculate_hash(skill_path)
        previous_hash = log_data["skills"].get(skill_name, {}).get("hash")
        
        # Se não mudou, pula
        if current_hash == previous_hash:
            print(f"⏭️  {skill_name} — sem mudanças")
            continue
        
        # Copiar skill
        if dest_path.exists():
            shutil.rmtree(dest_path)
        shutil.copytree(skill_path, dest_path)
        
        print(f"✅ {skill_name} → skills/{domain}/{skill_name}/")
        
        # Registrar mudança
        log_data["skills"][skill_name] = {
            "domain": domain,
            "hash": current_hash,
            "synced_at": datetime.now().isoformat(),
            "status": "updated" if previous_hash else "created"
        }
        changes.append(f"{skill_name} ({log_data['skills'][skill_name]['status']})")
    
    # Atualizar log
    log_data["last_sync"] = datetime.now().isoformat()
    save_sync_log(log_data)
    
    if not changes:
        print("✨ Tudo sincronizado — nenhuma mudança detectada")
        return True
    
    # Git commit e push
    print("\n📤 Fazendo push para GitHub...")
    try:
        os.chdir(REPO_ROOT)
        subprocess.run(["git", "add", "-A"], check=True, capture_output=True)
        
        if message is None:
            message = f"chore: sync skills ({len(changes)} atualizadas)"
        else:
            message = f"feat: {message}"
        
        subprocess.run(["git", "commit", "-m", message], check=True, capture_output=True)
        subprocess.run(["git", "push", "origin", "main"], check=True, capture_output=True)
        
        print(f"✅ Push concluído: {len(changes)} skills sincronizadas")
        print(f"   Mudanças: {', '.join(changes)}")
        return True
    
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro no git: {e.stderr.decode() if e.stderr else e}")
        return False


def status():
    """Mostra status da sincronização"""
    log_data = load_sync_log()
    
    if not log_data["last_sync"]:
        print("📭 Nenhuma sincronização realizada ainda")
        return
    
    print(f"📊 Última sincronização: {log_data['last_sync']}")
    print(f"📦 Skills sincronizadas: {len(log_data['skills'])}\n")
    
    for skill_name, info in sorted(log_data["skills"].items()):
        status_emoji = "🆕" if info["status"] == "created" else "📝"
        print(f"{status_emoji} {skill_name}")
        print(f"   Domain: {info['domain']} | Synced: {info['synced_at']}")


def main():
    parser = argparse.ArgumentParser(
        description="Sincroniza skills da Now Assistance com GitHub"
    )
    parser.add_argument(
        "--push",
        action="store_true",
        help="Faz push das mudanças para GitHub"
    )
    parser.add_argument(
        "--message",
        type=str,
        default=None,
        help="Mensagem do commit personalizada"
    )
    parser.add_argument(
        "--status",
        action="store_true",
        help="Mostra status da última sincronização"
    )
    
    args = parser.parse_args()
    
    if args.status:
        status()
        return
    
    if args.push:
        success = sync_skills_to_github(args.message)
        sys.exit(0 if success else 1)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
