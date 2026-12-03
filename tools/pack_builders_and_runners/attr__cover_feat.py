exec(open('attr.py').read().split("res = []")[0])
H = A['hunters_2024'] - {2}
C = {
 'circle_or_disc_shape':        {22,24,74,154},
 'two_halves_split':            {22,24,37,74},
 'two_colour_contrast':         {22,24,74,95,158},
 'energy_vs_money_theme':       {17,95,116,158},
 'energy_or_money_theme':       {17,37,95,116,151,154,158},
 'title_word_inside(énergie/monnaie/pierre)': {17,37,116},
 'cover_colours_yellow_or_blue':{22,24,41,95},
 'network_lines_from_nodes':    {41,165,244},
 'dots_pattern':                {17,22,24,41},
 'star_symbol':                 {5},
 'centred_object':              {74,154,244},
 'black_and_white_drawn_contrast(dark vs light)': {37,74,158,165},
 'any_duality(cover is dual)':  {17,22,24,37,50,74,95,116,154,158,165,244,291},
}
rows=[]
for k,s in C.items():
    for univ,U in (('all Everand',set(P)-{2}),('2024 set only',H)):
        sel=(s&U)|{2}
        inner,cov=trinity(sel)
        n=sum(len(w) for _,w in inner)
        rows.append((k,univ,sorted(sel-{2}),n,cov,[w for _,ws in inner for w in ws]))
for r in rows:
    flag='  <== 7 interior' if len(r[2])==7 else ''
    flag+= '  <== 12+2' if r[3]==12 and len(r[4])==2 else ''
    print(f"{r[0]:<48} {r[1]:<13} n_int={len(r[2])} pages={r[2]} words={r[3]}+{len(r[4])}{flag}")
import json; json.dump(rows,open('cover_feat.json','w'),ensure_ascii=False,indent=1)
