# Peça ao usuário para digitar 3 notas e armazene em uma lista. Depois, calcule a média dessas notas.

n = [float(input('colocar sua nota ')), 
   float(input('colocar sua nota ')),
     float(input('colocar sua nota '))  ]
media = sum(n)/len(n)
print(f"""{n[0]}, 
{n[1]}, 
{n[2]}""")