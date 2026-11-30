# Checklist antes de upload

## 1. Arquivos que nao podem ser commitados

- [ ] `kv_extract.json` (chave do App ASUS)
- [ ] `daemon_config.json` (SN/CN real)
- [ ] `*.log` / `*.log.old`
- [ ] `activation_link_*.txt`
- [ ] `redeem_link.private.txt`
- [ ] `appsettings*`
- [ ] `member_token*`
- [ ] Tabela de dispositivos / `待办.md` / `新建 文本文档.txt`
- [ ] `tools/cecil/`, `tools/dnspy/`, `__pycache__/`, `*.pyc`

`kv_extract.example.json` e `KV_EXTRACT.md` podem ser commitados; confirme que template so tem placeholders, sem `kvbox_key` real, `*_secret`, chave publica RSA.

## 2. Buscar informacoes pessoais antes de commit

Na raiz do repo busque (substitua exemplos pelos seus valores):

```powershell
Get-ChildItem -Recurse -File | Select-String -Pattern `
  '<YOUR_SN>',`
  '<YOUR_CN>','<YOUR_EMAIL>','<YOUR_LINK_DOMAIN>'
```

Nao deve ter resultados.

## 3. Checagem de codigo

```powershell
python -m py_compile myasus_daemon.py auto_inject.py myasus_dashboard.py common_validate_probe.py watch_all_models.py
$src = Get-Content -Raw redeem_loop.ps1
[scriptblock]::Create($src) | Out-Null
```

## 4. Configuracoes GitHub

- [ ] Crie **private repo** primeiro pra testar;
- [ ] Nome/descricao do repo neutro, nao use logo/marca ASUS/Google no nome;
- [ ] Mantenha `DISCLAIMER.md`;
- [ ] Escolha licenca (MIT/Apache-2.0 etc);
- [ ] Confirme `.gitignore` funcionando;
- [ ] Entenda que reclamacoes ASUS/Google ou reports de abuse no GitHub podem desabilitar o repo.
