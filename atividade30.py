# Peça ao usuário que digite uma linguagem de programação (Python, Java ou C#). 
# Exiba uma breve descrição sobre o uso dessa linguagem, como 
# “Python é muito usado em IA e análise de dados.”

linguagem1= "python"
linguagem2="java"
linguagem3="c#"
escolha=input("escolha uma das tres linguagens python , java , c# ")
if escolha==linguagem1:
    print("Python é muito usado em IA e análise de dados")
elif escolha==linguagem2:
    print("java é amplamente utilizado em desenvolvimento de aplicativos empresariais," 
    " desenvolvimento Android e sistemas de grande escala.")
elif escolha==linguagem3:
    print("C# é a principal linguagem para o desenvolvimento de aplicações Windows, "
 "jogos (com Unity) e sistemas web (com .NET).")
else: 
    print("linguagem incorreta")


