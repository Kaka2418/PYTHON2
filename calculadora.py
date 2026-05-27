import math
from flask import render_template, request

def calcular():
    if request.method == "GET":
        return render_template("calculadora.html", etapas="", resultados="")
        
    # POST Method
    try:
        operacao = request.form.get("operacao")
        num1_val = request.form.get("num1")
        
        if not num1_val:
            return render_template("calculadora.html", etapas="Erro: Primeiro número é obrigatório", resultados="")
            
        num1 = float(num1_val)
        
        if operacao == "sqrt":
            if num1 < 0:
                resultado = "Erro: número negativo"
                etapas = f"Não existe raiz real de ({num1})."
            else:
                resultado = math.sqrt(num1)
                etapas = f"√({num1}) = {resultado}"
            return render_template("calculadora.html", etapas=etapas, resultados=resultado)
            
        # For other operations, num2 is required
        num2_val = request.form.get("num2", "").strip()
        if not num2_val:
            return render_template(
                "calculadora.html",
                etapas="Informe o segundo número para esta operação.",
                resultados=""
            )
            
        num2 = float(num2_val)
        
        if operacao == "+":
            resultado = num1 + num2
            etapas = f"{num1} + {num2} = {resultado}"
        elif operacao == "-":
            resultado = num1 - num2
            etapas = f"{num1} - {num2} = {resultado}"
        elif operacao == "*":
            resultado = num1 * num2
            etapas = f"{num1} × {num2} = {resultado}"
        elif operacao == "/":
            if num2 == 0:
                resultado = "Erro: divisão por zero"
                etapas = "Divisão por zero: mensagem de erro amigável"
            else:
                resultado = num1 / num2
                etapas = f"{num1} / {num2} = {resultado}"
        elif operacao == "**":
            resultado = num1 ** num2
            etapas = f"{num1} ^ {num2} = {resultado}"
        elif operacao == "log":
            if num1 <= 0 or num2 <= 0 or num2 == 1:
                resultado = "Erro: operação inválida"
                etapas = "Logaritmo requer base positiva diferente de 1 e logaritmando positivo."
            else:
                resultado = math.log(num1, num2)
                etapas = f"log_{num2}({num1}) = {resultado}"
        else:
            resultado = "Erro"
            etapas = "Operação inválida"
            
        return render_template("calculadora.html", etapas=etapas, resultados=resultado)
        
    except ValueError:
        return render_template("calculadora.html", etapas="Erro: Entrada numérica inválida", resultados="")
    except Exception as e:
        return render_template("calculadora.html", etapas=f"Erro: {str(e)}", resultados="")
