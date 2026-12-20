from itertools import permutations

alph = 'АБВГДЖЗИК'

edges = {'АБ', 'АГ', 'БД', 'ВЖ', 'ВЕ', 'ДА', 'ДВ', 'ЕЖ', 'ЕЗ', 'ЕА', 'ЗК', 'ИК',
         'КД', 'КЕ', 'ДИ', 'ГЕ', 'ЖД'}

ans = 0
for L in range(1, len(alph)):
    for k in permutations(alph, L):
        if 'Е' not in k:
            prepath = ['Е'] + list(k) + ['Е']  # ('В','Д','Ж') -> ['Е','В','Д','Ж','Е']
            path = [prepath[i]+prepath[i+1] for i in range(len(prepath) - 1)]
            if all(e in edges for e in path):
                ans += 1
                print(path)
print(ans)