import math

def tempo_para_segundos(tempo_str):
    """Converte 'hh:mm:ss' ou 'mm:ss' para segundos."""
    partes = list(map(int, tempo_str.split(':')))
    if len(partes) == 2:
        return partes[0] * 60 + partes[1]
    elif len(partes) == 3:
        return partes[0] * 3600 + partes[1] * 60 + partes[2]
    else:
        raise ValueError("Formato invalido. Use mm:ss ou hh:mm:ss")


def segundos_para_tempo(segundos):
    """Converte segundos para string mm:ss ou hh:mm:ss."""
    segundos = int(round(segundos))
    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    segs = segundos % 60
    if horas > 0:
        return f"{horas:02d}:{minutos:02d}:{segs:02d}"
    else:
        return f"{minutos:02d}:{segs:02d}"


def pace_para_segundos(pace_str):
    """Converte 'mm:ss' para segundos por km."""
    return tempo_para_segundos(pace_str)


def calcular_imc(peso, altura):
    """Calcula o IMC = peso / altura²."""
    if altura <= 0:
        raise ValueError("Altura precisa ser maior que zero.")
    return peso / (altura ** 2)


def classificar_imc(imc):
    """Retorna a classificação do IMC."""
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidade grau I"
    elif imc < 40:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III"


def main():
    print("\n🏃‍♂️ CALCULADORA DE PACE - CORRIDA 🏃‍♂️")
    print("1 - Calcular PACE (tempo / distância)")
    print("2 - Calcular TEMPO TOTAL (pace * distância)")
    print("3 - Calcular DISTÂNCIA (tempo / pace)")
    print("4 - Calcular IMC")
    opcao = input("\nEscolha (1/2/3/4): ").strip()

    try:
        if opcao == "1":
            tempo = input("Tempo total (mm:ss ou hh:mm:ss): ")
            dist = float(input("Distância percorrida (km): "))
            seg_total = tempo_para_segundos(tempo)
            pace_seg = seg_total / dist
            print(f"\n✅ Seu pace médio é: {segundos_para_tempo(pace_seg)} /km")

        elif opcao == "2":
            pace = input("Pace alvo (mm:ss por km): ")
            dist = float(input("Distância da prova (km): "))
            seg_por_km = pace_para_segundos(pace)
            seg_total = seg_por_km * dist
            print(f"\n✅ Tempo previsto: {segundos_para_tempo(seg_total)}")

        elif opcao == "3":
            tempo = input("Tempo total (mm:ss ou hh:mm:ss): ")
            pace = input("Pace médio (mm:ss por km): ")
            seg_total = tempo_para_segundos(tempo)
            seg_por_km = pace_para_segundos(pace)
            dist = seg_total / seg_por_km
            print(f"\n✅ Distância percorrida: {dist:.2f} km")

        elif opcao == "4":
            peso = float(input("Peso (kg): "))
            altura = float(input("Altura (m): "))
            imc = calcular_imc(peso, altura)
            print(f"\n✅ Seu IMC é: {imc:.2f}")
            print(f"Classificação: {classificar_imc(imc)}")

        else:
            print("Opção inválida.")

    except Exception as e:
        print(f"❌ Erro: {e}. Verifique os formatos (use números e ':' para tempos).")


if __name__ == "__main__":
    main()