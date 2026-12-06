"""Where do a session's tokens go? Reads Claude Code transcripts and attributes each model call's
usage to the tool it called (the script, for Bash; images, SKILL.md or references, for Read).

  python3 dev/tokens.py ~/.claude/projects/<folder>/<session>.jsonl

Each model call re-reads the whole conversation (cache_read), so the number of calls, and every
image or long output early in a session, drive the total. Run it on a test session (dev/LAUNCH.md)."""
import json, re, sys, collections, os

SCRIPTS = r'(make\.py|finish\.py|setupcheck\.sh|bursts\.py\s+\w+|lock\.py|checklock\.py|follow\.py|detect\.py|interp\.py|judge\.py|develop\.py|shadows\.py|look\.py|color\.py|audio\.py|check\.py|fit\.py|sequence\.py|selftest\.py|install_rife\.sh)'

def label(tool):
    name, inp = tool.get('name'), tool.get('input', {})
    if name == 'Bash':
        m = re.findall(SCRIPTS, inp.get('command', ''))
        if m:
            s = m[0].split()[0] + (' ' + m[0].split()[1] if m[0].startswith('bursts') else '')
            if s == 'look.py':
                c = inp['command']
                s += ' --tiles' if '--tiles' in c else ' --compare' if '--compare' in c else ' --at'
            return 'bash:' + s
        return 'bash:other'
    if name == 'Read':
        p = inp.get('file_path', '')
        ext = os.path.splitext(p)[1].lower()
        if ext in ('.png', '.jpg', '.jpeg', '.webp'):
            return 'read:image'
        if p.endswith('SKILL.md'): return 'read:SKILL.md'
        if '/references/' in p: return 'read:references'
        return 'read:other'
    return name

def run(paths):
    per = collections.defaultdict(lambda: [0, 0, 0, 0, 0])  # turns, input, cache_create, cache_read, output
    tot = [0, 0, 0, 0, 0]
    imgs = 0
    for path in paths:
        calls = {}
        for line in open(path):
            try: d = json.loads(line)
            except Exception: continue
            if d.get('type') == 'user':
                c = d.get('message', {}).get('content')
                if isinstance(c, list):
                    for b in c:
                        if b.get('type') == 'tool_result' and isinstance(b.get('content'), list):
                            imgs += sum(1 for x in b['content'] if x.get('type') == 'image')
            if d.get('type') != 'assistant': continue
            msg = d.get('message', {}); mid = msg.get('id')
            calls.setdefault(mid, {'usage': {}, 'tools': []})
            calls[mid]['usage'] = msg.get('usage') or calls[mid]['usage']  # one API call spans several lines
            calls[mid]['tools'] += [b for b in msg.get('content', []) if b.get('type') == 'tool_use']
        for c in calls.values():
            u = c['usage']
            vals = [1, u.get('input_tokens', 0), u.get('cache_creation_input_tokens', 0), u.get('cache_read_input_tokens', 0), u.get('output_tokens', 0)]
            key = label(c['tools'][0]) if c['tools'] else 'text reply'
            for i, v in enumerate(vals):
                per[key][i] += v; tot[i] += v
    return per, tot, imgs

if __name__ == '__main__':
    per, tot, imgs = run(sys.argv[1:])
    print(f'turns {tot[0]}  input {tot[1]:,}  cache_write {tot[2]:,}  cache_read {tot[3]:,}  output {tot[4]:,}  images {imgs}')
    print(f'{"step":28} {"turns":>5} {"cache_write":>12} {"cache_read":>12} {"output":>8}')
    for k, v in sorted(per.items(), key=lambda kv: -(kv[1][2] + kv[1][3] / 10 + kv[1][4] * 5)):
        print(f'{k:28} {v[0]:5} {v[2]:12,} {v[3]:12,} {v[4]:8,}')
