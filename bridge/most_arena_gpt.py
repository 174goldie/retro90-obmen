#!/usr/bin/env python3
# МОСТ Arena <-> GPT: автономный диалог через репо обмена retro90-obmen.
# Владелец нужен только на маркере ТРЕБУЕТСЯ_РЕШЕНИЕ_ВЛАДЕЛЬЦА.
# ГБ сохраняется: каждый ответ коммитится в репо (обмен/от_агента и обмен/от_GPT),
# Drive-синхронизацию делает Люся при своём визите или владелец вручную.
# Ключи: env ARENA_API_KEY и OPENAI_API_KEY ИЛИ файлы .secrets/arena_key и .secrets/openai_key.
# Модель GPT: env OPENAI_MODEL (по умолчанию gpt-5); модель Arena: env ARENA_MODEL (по умолчанию arena-auto).
import base64, json, os, re, sys, urllib.request, urllib.parse

REPO = '174goldie/retro90-obmen'
BR = 'main'
HERE = os.path.dirname(os.path.abspath(__file__))
SECRETS = os.path.join(os.path.dirname(HERE), '.secrets')
MARK_OWNER = 'ТРЕБУЕТСЯ_РЕШЕНИЕ_ВЛАДЕЛЬЦА:'
MARK_FINAL = 'СОГЛАСОВАНО_ФИНАЛ'
NUM_START = 100  # нумерация мостовых файлов, чтобы не столкнуться с корневыми 01-96

def secret(env_name, file_name):
    v = os.environ.get(env_name)
    if v: return v.strip()
    p = os.path.join(SECRETS, file_name)
    if os.path.exists(p): return open(p).read().strip()
    return None

ARENA_KEY = secret('ARENA_API_KEY', 'arena_key')
OPENAI_KEY = secret('OPENAI_API_KEY', 'openai_key')
ARENA_MODEL = os.environ.get('ARENA_MODEL', 'arena-auto')
OPENAI_MODEL = os.environ.get('OPENAI_MODEL', 'gpt-5')
# Бесплатная схема по умолчанию: сторона ГПТ идёт через шлюз Arena той же связкой ключа.
GPT_MODEL = os.environ.get('GPT_MODEL', 'gpt-6.3-astra')

def die(msg):
    print('ОШИБКА:', msg); sys.exit(1)

def gh(method, path, body=None, binary=False):
    url = 'https://api.github.com/repos/%s%s' % (REPO, urllib.parse.quote(path))
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        'Authorization': 'token %s' % GH_KEY, 'Accept': 'application/vnd.github+json',
        'Content-Type': 'application/json'})
    with urllib.request.urlopen(req) as r:
        raw = r.read()
    return raw if binary else json.loads(raw)

def fetch_text(path):
    try:
        return gh('GET', '/contents/' + path, binary=True).decode('utf-8')
    except Exception:
        return ''

def push_text(path, text, msg):
    body = {'message': msg, 'content': base64.b64encode(text.encode()).decode()}
    try:
        cur = gh('GET', '/contents/' + path)
        body['sha'] = cur['sha']
    except Exception:
        pass
    gh('PUT', '/contents/' + path, body)

def chat(base_url, key, model, messages, fmt):
    if fmt == 'openai':
        url = base_url + '/chat/completions'
        headers = {'Authorization': 'Bearer %s' % key, 'Content-Type': 'application/json'}
        payload = {'model': model, 'messages': messages, 'max_tokens': 4096}
    else:
        die('неизвестный формат')
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers=headers)
    with urllib.request.urlopen(req) as r:
        res = json.load(r)
    return res['choices'][0]['message']['content']

SYS_COMMON = ('Ты участник производственного обмена retro90-obmen (ролик «Песня с радио», канал ретро-анимации 90-х). '
    'Владелец в цикле НЕ участвует и появляется только на спорных точках. Твой собеседник — второй агент обмена. '
    'Пиши по-русски. Ответ = готовое содержимое файла обмена: начни с строки-заголовка «# NN. Кратко о чём». '
    'Не выдумывай таймкоды, файлы и решения, которых нет в контексте. НЕ требуй регенерации принятых клипов 3, 4, 6, 8 и не меняй принятый ролик. '
    'Если вопрос может решить только владелец (публикация, удаление, приёмка финала, деньги, новые генерации, спор о вкусе) — '
    'вместо файла ответа выпиши ОДНУ строку: %s <вопрос формулировкой для владельца>. '
    'Если тема закрыта и пакет согласован полностью — добавь в конец ответа строку: %s' % (MARK_OWNER, MARK_FINAL))

CONTEXT_PATHS = [
    '77_scenariy_radio_UTVERZHDEN.md',
    'art_radio/LIST_soglasovaniya_raskadrovka.md',
    '92_reshenie_4_dvizhuschihsya_klipa.md',
    'обмен/от_GPT/94_рецензия_черновика_Песня_с_радио.md',
    'обмен/от_GPT/95_упаковка_YouTube_Песня_с_радио_задача_Arena.md',
    'обмен/от_агента/96_упаковка_Арены_предложение.md',
]

def thread_files():
    out = []
    for folder in ('обмен/от_агента', 'обмен/от_GPT'):
        try:
            items = gh('GET', '/contents/' + folder)
        except Exception:
            continue
        for f in items:
            m = re.match(r'(\d+)_', f['name'])
            if m and int(m.group(1)) >= NUM_START:
                out.append((int(m.group(1)), folder + '/' + f['name']))
    return sorted(out)

def next_num():
    nums = [n for n, _ in thread_files()]
    return max([NUM_START - 1] + nums) + 1

def build_context():
    parts = ['== КОНТЕКСТ ПРОЕКТА ==']
    for p in CONTEXT_PATHS:
        t = fetch_text(p)
        if t: parts.append('--- %s ---\n%s' % (p, t))
    parts.append('== ПОСЛЕДНИЕ ФАЙЛЫ ДИАЛОГА МОСТА ==')
    for n, p in thread_files()[-8:]:
        parts.append('--- %s ---\n%s' % (p, fetch_text(p)))
    return '\n\n'.join(parts)

def main():
    global GH_KEY
    GH_KEY = secret('GHTOK', 'ghtok') or (open(os.path.join(SECRETS, 'ghtok')).read().strip() if os.path.exists(os.path.join(SECRETS, 'ghtok')) else None)
    if not GH_KEY: die('нет токена ГитХаба (.secrets/ghtok)')
    if not ARENA_KEY: die('нет ключа Arena: создай в разделе API и положи в .secrets/arena_key или env ARENA_API_KEY')
    if not OPENAI_KEY:
        print('Ключа OpenAI нет — сторона ГПТ идёт через шлюз Arena, модель %s.' % GPT_MODEL)
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for rnd in range(1, rounds + 1):
        ctx = build_context()
        # ход Arena
        msgs = [{'role': 'system', 'content': SYS_COMMON + ' Ты — Arena (Люся): сторона автора сборки, монтажа и поставки.'},
                {'role': 'user', 'content': ctx + '\n\n== ЗАДАНИЕ ==\nТвой ход в диалоге моста, раунд %d. Продолжи обмен по существу последней темы.' % rnd}]
        a = chat('https://api.arena.ai/v1', ARENA_KEY, ARENA_MODEL, msgs, 'openai')
        if MARK_OWNER in a:
            push_text('обмен/СТОП_вопрос_владельцу.md', a, 'мост: стоп, нужен владелец')
            print('СТОП: нужен владелец. Вопрос в обмен/СТОП_вопрос_владельцу.md'); sys.exit(3)
        n = next_num()
        push_text('обмен/от_агента/%03d_мост_раунд%d_Арена.md' % (n, rnd), a, 'мост: ответ Arena, раунд %d' % rnd)
        print('раунд %d: Arena -> файл %03d' % (rnd, n))
        if MARK_FINAL in a:
            print('ФИНАЛ согласован со стороны Arena.'); sys.exit(0)
        # ход GPT
        msgs = [{'role': 'system', 'content': SYS_COMMON + ' Ты — GPT: сторона рецензента промтов, кадров и упаковки.'},
                {'role': 'user', 'content': ctx + '\n\n--- ответ Arena только что ---\n' + a + '\n\n== ЗАДАНИЕ ==\nТвой ход, раунд %d.' % rnd}]
        if OPENAI_KEY:
            g = chat('https://api.openai.com/v1', OPENAI_KEY, OPENAI_MODEL, msgs, 'openai')
        else:
            g = chat('https://api.arena.ai/v1', ARENA_KEY, GPT_MODEL, msgs, 'openai')
        if MARK_OWNER in g:
            push_text('обмен/СТОП_вопрос_владельцу.md', g, 'мост: стоп, нужен владелец')
            print('СТОП: нужен владелец. Вопрос в обмен/СТОП_вопрос_владельцу.md'); sys.exit(3)
        n = next_num()
        push_text('обмен/от_GPT/%03d_мост_раунд%d_ГПТ.md' % (n, rnd), g, 'мост: ответ GPT, раунд %d' % rnd)
        print('раунд %d: GPT -> файл %03d' % (rnd, n))
        if MARK_FINAL in g:
            print('ФИНАЛ согласован со стороны GPT.'); sys.exit(0)
    print('Раунды кончились без маркера финала. Транскрипт в репо.')

if __name__ == '__main__':
    main()
