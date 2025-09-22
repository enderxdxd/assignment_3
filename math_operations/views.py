from django.shortcuts import render, redirect
from django.utils import timezone
from .forms import XYZForm

def math_form(request):
    # Exibe o formulário inicial
    form = XYZForm()
    return render(request, "math_operations/math_form.html", {"form": form})

def math_result(request):
    # Apenas POST; se GET, volta ao form
    if request.method != "POST":
        return redirect("math_operations:math_form")

    form = XYZForm(request.POST)
    if not form.is_valid():
        return render(request, "math_operations/math_form.html", {"form": form})

    # Valores validados como float
    x = form.cleaned_data["x"]
    y = form.cleaned_data["y"]
    z = form.cleaned_data["z"]

    # Guardar originais para o "final_result"
    orig_x, orig_y, orig_z = x, y, z
    steps = []

    # x += y
    x += y
    steps.append({"op": "x += y", "value": x})

    # x -= z
    x -= z
    steps.append({"op": "x -= z", "value": x})

    # x *= y
    x *= y
    steps.append({"op": "x *= y", "value": x})

    # x %= z (se z != 0)
    if z != 0:
        x %= z
        steps.append({"op": "x %= z", "value": x})
    else:
        steps.append({"op": "x %= z", "value": "undefined (z is 0)"})

    # x /= z (se z != 0)
    if z != 0:
        x /= z
        steps.append({"op": "x /= z", "value": x})
    else:
        steps.append({"op": "x /= z", "value": "skipped (z is 0)"})

    # Resultado final exigido: soma dos originais
    final_result = orig_x + orig_y + orig_z

    context = {
        "submitted": {"x": orig_x, "y": orig_y, "z": orig_z},
        "steps": steps,
        "final_result": final_result,
        "completed_at": timezone.localtime().strftime("%Y-%m-%d %H:%M:%S %Z"),
    }
    return render(request, "math_operations/math_result.html", context)
