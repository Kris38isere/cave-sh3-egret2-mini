import os, sys, zipfile
# CRC attendus par le coeur / CRCs the core expects. If a zip holds another
# known version, the name it should have is printed.
ATTENDU = {
    'mushisam': {'mushisam_u4': '15321b30', 'mushisam_u2': '4f0a842a', 'u23': '138e2050', 'u24': 'e3d05c9f'},
    'mushisama': {'mushisama_u4': '0b5b30b2', 'mushisam_u2': '4f0a842a', 'u23': '138e2050', 'u24': 'e3d05c9f'},
    'mushisamb': {'mushisamb_u4': '9f1c7f51', 'mushisam_u2': '4f0a842a', 'u23': '138e2050', 'u24': 'e3d05c9f'},
    'espgal2': {'espgal2_u4': '2cb37c03', 'u2': '222f58c7', 'u23': 'b9a10c22', 'u24': 'c76b1ec4'},
    'espgal2a': {'espgal2a_u4': '843608b8', 'u2': '222f58c7', 'u23': 'b9a10c22', 'u24': 'c76b1ec4'},
    'espgal2b': {'espgal2b_u4': '09c908bb', 'u2': '222f58c7', 'u23': 'b9a10c22', 'u24': 'c76b1ec4'},
    'mushitam': {'mushitam_u4': 'c49eb6b1', 'mushitam_u2': '8ba498ab', 'u23': '701a912a', 'u24': '6feeb9a1'},
    'mushitama': {'mushitama_u4': '4a23e6c8', 'mushitam_u2': '8ba498ab', 'u23': '701a912a', 'u24': '6feeb9a1'},
    'futari15': {'futari15_u4': 'e8c5f128', 'futari15_u2': 'b9eae1fc', 'u23': '39f1e1f4', 'u24': 'c631a766'},
    'futari15a': {'futari15a_u4': 'a609cf89', 'futari15_u2': 'b9eae1fc', 'u23': '39f1e1f4', 'u24': 'c631a766'},
    'futari10': {'futari10_u4': 'b127dca7', 'futari10_u2': '78ffcd0c', 'u23': '39f1e1f4', 'u24': 'c631a766'},
    'futaribl': {'futaribli_u4': '1971dd16', 'futariblk_u2': '08c6fd62', 'u23': '39f1e1f4', 'u24': 'c631a766'},
    'futariblj': {'futariblk_u4': 'b9467b6d', 'futariblk_u2': '08c6fd62', 'u23': '39f1e1f4', 'u24': 'c631a766'},
    'ibara': {'ibara_u4': 'd5fb6657', 'u2': '55840976', 'u23': 'ee5e585d', 'u24': 'f0aa3cb6'},
    'ibarao': {'ibarao_u4': '8e6c155d', 'u2': '55840976', 'u23': 'ee5e585d', 'u24': 'f0aa3cb6'},
    'ibarablk': {'ibarablk_u4': 'ee1f1f77', 'ibarablk_u2': '5e46be44', 'u23': 'a436bb22', 'u24': 'd11ab6b6'},
    'ibarablka': {'ibarablka_u4': 'a9d43839', 'ibarablka_u2': '33400d96', 'u23': 'a436bb22', 'u24': 'd11ab6b6'},
    'deathsml': {'u4': '1a7b98bf', 'u2': '59ef5d78', 'u23': 'aab718c8', 'u24': '83881d84'},
    'mmpork': {'u4': 'd06cfa42', 'u2': '1ee961b8', 'u23': '4a4b36df', 'u24': 'ce83d07b'},
    'pinkswts': {'pinkswts_u4': '5d812c9e', 'pinkswts_u2': 'a2fa5363', 'u23': '4b82d250', 'u24': 'e93f0627'},
    'pinkswtsa': {'pnkswtsa_u4': 'ee3339b2', 'pnkswtsa_u2': '829a862e', 'u23': '4b82d250', 'u24': 'e93f0627'},
    'pinkswtsb': {'pnkswtsb_u4': '68bcc009', 'pnkswtsx_u2': '91e4deb2', 'u23': '4b82d250', 'u24': 'e93f0627'},
    'pinkswtsx': {'pnkswtsx_u4': '8fe05bf0', 'pnkswtsx_u2': '91e4deb2', 'u23': '4b82d250', 'u24': 'e93f0627'},
    'pinkswtssc': {'suicideclub.u4': '5e03662f', 'suicideclub.u2': '32324608', 'u23': '4b82d250', 'u24': 'e93f0627'},
    'ddpdfk': {'ddpdfk_u4': '9976d699', 'ddpdfk_u2': '84a51a4f', 'u23': '27032cde', 'u24': 'a6178c2c'},
    'ddpdfk10': {'ddpdfk10_u4': 'a3d650b2', 'ddpdfk10_u2': 'd349cb2a', 'u23': '27032cde', 'u24': 'a6178c2c'},
    'dsmbl': {'u4': '77fc5ad1', 'u2': 'd6b85b7a', 'u23': 'a9536a6a', 'u24': '3b673326'},
    'dfkbl': {'u4': '8092ca9d', 'u2': '29f9d73a', 'u23': '36d4093b', 'u24': '31f9eb0a'},
    'akatana': {'u4': '613fd380', 'u2': '89a2e1a5', 'u23': '34a67e24', 'u24': '10760fed'},
    'ddpsdoj': {'u4': 'e2a4411c', 'u2': '668e4cd6', 'u23': 'ac94801c', 'u24': 'f593045b'},
}
for jeu, att in sorted(ATTENDU.items()):
    p = os.path.join(sys.argv[1], jeu + ".zip")
    if not os.path.exists(p):
        continue
    try:
        infos = zipfile.ZipFile(p).infolist()
        crc = set("%08x" % i.CRC for i in infos)
        if set(att.values()) <= crc:
            print(jeu, ": OK")
            continue
        autre = [n for n, a in ATTENDU.items() if set(a.values()) <= crc]
        if autre:
            print(jeu, ": A RENOMMER / RENAME TO", autre[0] + ".zip")
        else:
            print(jeu, ": PROBLEME / WRONG SET, manque / missing",
                  ", ".join(n + " " + c for n, c in att.items() if c not in crc))
    except Exception as e:
        print(jeu, ": illisible / unreadable :", e)
