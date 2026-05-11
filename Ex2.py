#importar biblioteca
import os

#algoritmo
#declarar
cta: int = 1
bem_antes: int = 0
antes: int = 1
num: int = 0
resultado: int = 0
arq: str = ''
dir: str = ''
arquivo: str = ''
tipo: str = ''
enc: str = ''
pastas: str = ''

def criar_arquivo(entrada):
    global arq
    global dir
    global arquivo
    global tipo
    global enc

    entrada = str(entrada)
                  
    arq = 'exercicio2.txt'
    dir = 'C:\\Fibonacciresultados\\'

    if (os.path.exists(dir) and os.path.isdir(dir)):
        tipo = 'w'
        enc = 'utf-8'
        arquivo = dir + arq
        with open (arquivo, tipo, encoding=enc) as file:
            file.write(entrada)



def main():
    global cta
    global num
    global antes
    global bem_antes
    global resultado
    
    pastas = 'C:\\Fibonacciresultados\\'
    os.makedirs(pastas, exist_ok = True)
    os.chmod(pastas, 0o744)

    num = int(input("Digite o número até o qual deverá prosseguir a série Fibonacci: "))

    while (cta <= num):
        resultado = antes + bem_antes
        if (resultado % 2 == 1):
            print (resultado)
        bem_antes = antes
        antes = resultado
        cta = cta + 1

        criar_arquivo(resultado)

if (__name__ == '__main__'):
    main()
