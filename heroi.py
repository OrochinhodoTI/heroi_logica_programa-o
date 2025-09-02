print("qual e o nome do heroi")
nomeusuario = input()


print("qual e o seu XP " + nomeusuario)
XP_do_heroi = int(input())


nivel = ""
if XP_do_heroi < 1000:
    nivel = "Ferro"
elif 1001 <= XP_do_heroi <= 2000:
    nivel = "Bronze"
elif 2001 <= XP_do_heroi <= 5000:
    nivel = "Prata"
elif 5001 <= XP_do_heroi <= 7000:
    nivel = "Ouro"
elif 7001 <= XP_do_heroi <= 8000:
    nivel = "Platina"
elif 8001 <= XP_do_heroi <= 9000:
    nivel = "Ascendente"
elif 9001 <= XP_do_heroi <= 10000:
    nivel = "Imortal"
else:
    nivel = "Radiante"


print(f"seu heroi/{nomeusuario}/ está no Ranque /{nivel}/ e coletou maximo de /{XP_do_heroi}/XP")