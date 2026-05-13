#!/usr/bin/env python3
import re

def limpar(cpf: str) -> str:
    return re.sub(r'\D', '', cpf)

def validar(cpf: str) -> bool:
    c = limpar(cpf)
    if len(c) != 11 or len(set(c)) == 1:
        return False
    for i in range(2):
        base = c[:9+i]
        soma = sum(int(d)*(10+i-j) for j,d in enumerate(base))
        dig  = (soma*10 % 11) % 10
        if dig != int(c[9+i]):
            return False
    return True

def formatar(cpf: str) -> str:
    c = limpar(cpf)
    return f"{c[:3]}.{c[3:6]}.{c[6:9]}-{c[9:]}" if len(c)==11 else cpf

def gerar_exemplos():
    import random
    def digito(nums):
        s = sum(n*p for n,p in zip(nums, range(len(nums)+1, 1, -1)))
        return (s*10%11)%10
    ns = [random.randint(0,9) for _ in range(9)]
    ns.append(digito(ns))
    ns.append(digito(ns))
    return "".join(map(str,ns))

def main():
    print("=== Validador de CPF ===")
    while True:
        print("\n[1] Validar  [2] Gerar CPF válido  [3] Sair")
        op = input("> ")
        if op=="1":
            cpf = input("CPF: ")
            ok = validar(cpf)
            print(f"  {'✓ Válido' if ok else '✗ Inválido'}  →  {formatar(limpar(cpf)) if ok else ''}")
        elif op=="2":
            cpf = gerar_exemplos()
            print(f"  CPF gerado: {formatar(cpf)}")
        elif op=="3": break

if __name__ == "__main__":
    main()
