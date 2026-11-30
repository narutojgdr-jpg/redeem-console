#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Traduz strings chinesas do dashboard para portugues."""

import re

# Mapeamento de traducoes
TRANSLATIONS = {
    # HTML UI
    '仅本机': 'Apenas local',
    '注入守护 + 连续兑换 worker': 'Daemon de injecao + worker de resgate',
    '守护器': 'Daemon',
    '注入引擎': 'Engine',
    '兑换 Worker': 'Worker',
    '当前目标：': 'Alvo atual:',
    '最近激活链接：': 'Link recente:',
    '暂无': 'Nenhum',
    '复制': 'Copiar',
    '券类型查询（Probe）': 'Consulta cupom (Probe)',
    '型号': 'Modelo',
    '查询券类型': 'Consultar tipo',
    '只读查询，不会兑换；Pro → Gemini_AI_Pro，Plus → Google_AI_Plus。': 'Somente leitura, nao resgata; Pro → Gemini_AI_Pro, Plus → Google_AI_Plus.',
    '间隔(秒)': 'Intervalo(s)',
    '次数(0=无限)': 'Tentativas(0=infinito)',
    '提交前停留(秒)': 'Delay submit(s)',
    '开始兑换': 'Iniciar resgate',
    '暂停兑换': 'Pausar resgate',
    '清空日志': 'Limpar log',
    '间隔是每次失败后的等待；实际每次约 1–2 秒（受 App UI 响应限制）。间隔过小会加速触发 ASUS 限流。': 'Intervalo e espera apos falha; cada tentativa ~1-2s (limitado pelo App). Intervalo curto acelera rate limit.',
    '切换目标': 'Trocar alvo',
    '启动守护': 'Iniciar daemon',
    '停止守护': 'Parar daemon',
    '切换目标会先暂停 worker；守护器约 2 秒内重启注入引擎。': 'Trocar alvo pausa worker; daemon reinicia engine em ~2s.',
    '实时日志': 'Log tempo real',
    # JS strings
    "'未运行'": "'Parado'",
    "'已暂停'": "'Pausado'",
    "'查询中...'": "'Consultando...'",
    "'失败: '": "'Falha: '",
    "'请求失败: '": "'Erro request: '",
    "'还没有激活链接'": "'Sem link de ativacao'",
    "'已复制'": "'Copiado'",
    "'复制失败'": "'Falha ao copiar'",
    "'连接失败：'": "'Conexao falhou: '",
    "'操作失败'": "'Operacao falhou'",
    "'请求失败：'": "'Request falhou: '",
    # Python error messages
    '"SN 不能为空"': '"SN nao pode ser vazio"',
    '"common_validate_probe.py 不存在"': '"common_validate_probe.py nao existe"',
    '"daemon_config.json 里没有 SN 或 CN"': '"daemon_config.json sem SN ou CN"',
    '"SN / MODEL / CN 不能为空"': '"SN / MODEL / CN nao pode ser vazio"',
    # lang attribute
    'lang="zh-CN"': 'lang="pt-BR"',
}

def translate_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    for cn, pt in TRANSLATIONS.items():
        content = content.replace(cn, pt)
    
    if content != original:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Traduzido: {path}')
        return True
    else:
        print(f'Sem alteracoes: {path}')
        return False

if __name__ == '__main__':
    translate_file('myasus_dashboard.py')
    print('Pronto!')
