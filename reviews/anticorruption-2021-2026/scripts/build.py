import json,re
U=json.load(open('data/unique.json'))
src=open('scripts/review_src.md').read()
OV={4:"Labik Amanquandor T. D.",80:"Pozsgai Alvarez J. [et al.]",166:"Freitas de Oliveira T. [et al.]",10:"Bravo Matamoros A. [et al.]",
16:"Gouvêa Maciel G. [et al.]",11:"Sarmiento-López J. C. [et al.]",3:"Villamil I. R. G. [et al.]",12:"Бережнова Ю.",172:"Дадабаев Т.",
183:"Fazilov F. M.",223:"Aliyev B.",233:"Rakhmonaliyev Z. I.",235:"Niyozova S. S.",254:"Otajonov A. A.",334:"Jafari Nia S. [et al.]",
338:"Куандыков Н. [и др.]",372:"Cazacu A.",179:"Khamitov Zh. M. [et al.]",191:"Mitskaya E. V.",139:"Munshi M. [et al.]",383:"Peters B. G. [et al.]",398:"Quah J. S. T."}
JOV={3:"Edward Elgar Publishing (глава в коллективной монографии; название издания уточнить)",417:"Edward Elgar Publishing (глава в коллективной монографии; название издания уточнить)",
111:"Brighton : Institute of Development Studies (OpenDocs)",189:"SSRN Electronic Journal (препринт)",10:"CrimRxiv (препринт)"}
FIX={
'SV':"Svensson M., Labik Amanquandor T., Mattsson A. Multi-Level Perspectives on Anti-Corruption: A Systematic Literature Review. — Visby : ICLD, 2022. — 24 p. — (ICLD Working Paper ; No. 18).",
'G1':"Mungiu-Pippidi A. Rethinking Corruption. — Cheltenham : Edward Elgar, 2023.",
'G2':"Urinboyev R., Svensson M. Law, Society and Corruption: Lessons from the Central Asian Context. — London : Routledge, 2024.",
'G3':"Baez Camargo C., Costa J. Understanding the enemy [полное название уточнить] / Basel Institute on Governance. — Basel, 2025. — (Working Paper ; No. 60).",
'G4':"Resimić M. Alternative strategies to improve public sector integrity in contexts characterised by systemic corruption / Transparency International. — 2025. — (Helpdesk Answer) [серию и место издания уточнить].",
'436':"Rothstein B. Controlling Corruption: The Social Contract Approach. — Oxford : Oxford University Press, 2021.",
'172':"Дадабаев Т. [Рецензия] // Central Asian Survey. — 2024. — Рец. на кн.: Urinboyev R., Svensson M. Law, Society and Corruption: Lessons from the Central Asian Context. London : Routledge, 2024.",
}
def cyr(s): return bool(re.search('[А-Яа-яЁё]',s))
def author(i):
    if i in OV: return OV[i]
    a=U[i]['authors']; etal=' et al.' in a; a=a.replace(' et al.','').strip()
    t=a.split(); sur=t[-1]; ini=' '.join(x[0]+'.' for x in t[:-1] if x[0].isalpha())
    s=f"{sur} {ini}".strip()
    if etal: s+=' [и др.]' if cyr(a) else ' [et al.]'
    return s
def title(t):
    t=t.strip().strip('"“”«»')
    if t.isupper(): t=t.capitalize()
    return t.rstrip('.')
def ref(k):
    if k in FIX: return FIX[k]
    i=int(k); r=U[i]
    j=JOV.get(i,r['journal'])
    return f"{author(i)} {title(r['title'])} // {j}. — {r['year']}."
keys=[];defs=[]
def sub(m):
    k=m.group(1)
    if k not in keys: keys.append(k)
    defs.append(ref(k))
    return f"[^{len(defs)}]"
body=re.sub(r'\s*\{\{(\w+)\}\}',sub,src)
# bibliography: Cyrillic first, then Latin, alphabetical
refs=sorted(set(ref(k) for k in keys),key=lambda s:(not cyr(s[:3]),s.lower()))
bib="\n\n# Список использованной литературы\n\n"+"\n".join(f"{n}. {r}" for n,r in enumerate(refs,1))
bib+="\n\n*Примечание.* Для журнальных статей том, номер, страницы и DOI подлежат сверке по первоисточнику; ссылки на записи базы Consensus приведены в файле `extraction_table.csv`.\n"
fn='\n\n'+'\n'.join(f'[^{n}]: {d}' for n,d in enumerate(defs,1))+'\n'
open('review.md','w').write(body+bib+fn)
print(len(keys),'sources cited;',len(refs),'in bibliography')
