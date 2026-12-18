# -*- coding: utf-8 -*-
import io
entry = io.open(r'D:\ObsidianVault\机器人精英圈\china-robotic-pause\_build\log-entry-2026-12-18.md', encoding='utf-8').read()
p = r'D:\ObsidianVault\机器人精英圈\robotichina-directory\PROJECT-LOG.md'
with io.open(p, 'a', encoding='utf-8') as f:
    f.write('\n' + entry.strip() + '\n')
print('appended', len(entry))