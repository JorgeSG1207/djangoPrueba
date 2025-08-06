from django.shortcuts import render
from .models import Alumnos
from .forms import ComentarioContactoForm
from .models import ComentarioContacto
from django.shortcuts import get_object_or_404
import datetime
from .models import Archivos
from .forms import FormArchivos
from django.contrib import messages


# Create your views here.
def registros(request):
    alumnos=Alumnos.objects.all()

#all recupera todos los objetos del modelo (registros de la tabla alumnos)
    return render(request,"registros/principal.html",{'alumnos':alumnos})


from django.shortcuts import render, redirect
from .forms import ComentarioContactoForm

def registrar(request):
    if request.method == 'POST':
        form = ComentarioContactoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('consultarComentario')  
    else:
        form = ComentarioContactoForm()
    return render(request, 'registros/contacto.html', {'form': form})



def contacto(request):

    return render(request,"registros/contacto.html")



def consultarComentario(request):
        comentarios = ComentarioContacto.objects.all()
        return render(request,"registros/consultarComentario.html", {'comentarios': comentarios})



def eliminarComentarioContacto(request, id,
confirmacion='registros/confirmarEliminacion.html'):
    comentario = get_object_or_404(ComentarioContacto, id=id)
    if request.method=='POST':
        comentario.delete()
        comentarios=ComentarioContacto.objects.all()
        return render(request,"registros/consultarComentario.html",

{'comentarios':comentarios})

    return render(request, confirmacion, {'object':comentario})

def consultar1(request):
    alumnos=Alumnos.objects.filter(carrera="TI")
    return render(request,"registros/principal.html",{'alumnos':alumnos})

def consultar2(request):
    alumnos=Alumnos.objects.filter(carrera="TI").filter(turno="Matutino")
    return render(request,"registros/principal.html",{'alumnos':alumnos})

def consultar3(request):
    alumnos=Alumnos.objects.all().only("matricula", "nombre", "carrera", "turno", "imagen")
    return render(request,"registros/principal.html",{'alumnos':alumnos})

def consultar4(request):
    alumnos=Alumnos.objects.filter(turno__contains='Vesp')
    return render(request,"registros/principal.html",{'alumnos':alumnos})

def consultar5(request):
    alumnos=Alumnos.objects.filter(nombre__in=["Juan","Ana"])
    return render(request,"registros/principal.html",{'alumnos':alumnos})

def consultar6(request):
    fechaIncio = datetime.date(2025, 6, 20)
    fechaFin = datetime.date(2025, 6, 26)
    alumnos=Alumnos.objects.filter(created__range=(fechaIncio,fechaFin))
    return render(request,"registros/principal.html",{'alumnos':alumnos})

def consultar7(request):
    alumnos=Alumnos.objects.filter(comentario__coment__contains='Todos son')
    return render(request,"registros/principal.html",{'alumnos':alumnos})



def consultar8(request):
    fechaIncio = datetime.date(2025, 7, 8)
    fechaFin = datetime.date(2025, 7, 9)
    alumnos=Alumnos.objects.filter(comentario__created__range=(fechaIncio,fechaFin))
    return render(request,"registros/principal.html",{'alumnos':alumnos})

def consultar9(request):
    comentarios=ComentarioContacto.objects.filter(mensaje__contains='hola')
    return render(request,"registros/consultarComentario.html",{'comentarios':comentarios})

def consultar10(request):
    comentarios=ComentarioContacto.objects.filter(usuario__exact='yo')
    return render(request,"registros/consultarComentario.html",{'comentarios':comentarios})

def consultar11(request):
    comentarios=ComentarioContacto.objects.all().only("mensaje")
    return render(request,"registros/consultarComentario.html",{'comentarios':comentarios})

def consultar12(request):
    comentarios=ComentarioContacto.objects.filter(mensaje__startswith='s')
    return render(request,"registros/consultarComentario.html",{'comentarios':comentarios})

def archivos(request):
    if request.method == 'POST':
        form = FormArchivos(request.POST, request.FILES)
        if form.is_valid():
            titulo = request.POST['titulo']
            descripcion = request.POST['descripcion']
            archivo = request.FILES['archivo']
            insert = Archivos(titulo=titulo, descripcion=descripcion,
            archivo=archivo)
            insert.save()
            return render(request,"registros/archivos.html")
        else:
            messages.error(request, "Error al procesar el formulario")
    else:
        return render(request,"registros/archivos.html",{'archivo':Archivos})

def consultasSQL(request):
    alumnos=Alumnos.objects.raw('SELECT id, matricula, nombre,carrera, turno, imagen FROM registros_alumnos WHERE carrera="TI" ORDER BY turno DESC')
    return render(request,"registros/consultas.html",{'alumnos':alumnos})